"""Sauvegardes et restauration (§12.7).

Données : instantané JSON (sérialiseur Django) des tables du module, limité à la
société. Fichiers : archive zip des préfixes média du module. Restauration :
sauvegarde PRE_RESTORE, module en MAINTENANCE, puis l'état est ramené à celui de
l'archive (lignes mises à jour / recréées ; lignes plus récentes supprimées
logiquement), dans une transaction.
"""
import io
import os
import uuid
import zipfile
from datetime import timedelta
from pathlib import Path

from django.apps import apps as django_apps
from django.conf import settings
from apps.tenancy.storage import media_root, backup_root
from django.core import serializers
from django.core.exceptions import PermissionDenied
from apps.tenancy.context import current_scope, database_alias
from apps.tenancy import db as transaction
from apps.tenancy.db import connection
from django.db.models import FileField, ForeignKey
from django.utils import timezone

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.plateforme import manifests
from apps.plateforme.models import Backup, InstalledModule
from apps.plateforme.services import archive
from apps.plateforme.services.names import matches_module_name


def backup_dir(company):
    p = backup_root() / str(company.pk)
    p.mkdir(parents=True, exist_ok=True)
    return p


def artifact_path(backup):
    """Database path metadata cannot authorize access outside this company."""
    database_alias()
    path = Path(backup.file_path).resolve()
    scope = current_scope()
    if scope is not None:
        root = (backup_root()/str(backup.company_id)).resolve()
        if (getattr(backup._state, "db", None) not in (None, scope.database)
                or not path.is_relative_to(root)):
            raise PermissionDenied("Backup artifact is outside this company's directory")
    return path


# Module rollback is operational recovery, never authority recovery. Old
# archives are filtered too; excluding only newly created backups is insufficient.
LOCAL_AUTHORITY_MODELS = frozenset({
    "core.companyownership", "core.owneractivationreceipt", "core.ownershiptransferreceipt", "core.supportaccess",
    "iam.usersession", "iam.mfadevice", "iam.passwordhistory", "iam.passwordresettoken", "iam.loginattempt",
    "plateforme.platformoperatorgrant",
})


# ─── Périmètre des données d'un module ──────────────────────────────────────
def module_models(code):
    m = manifests.get(code) or {}
    excl = set(m.get("backup_exclude", [])) | LOCAL_AUTHORITY_MODELS
    out = []
    for label in m.get("backup_apps", []):
        try:
            cfg = django_apps.get_app_config(label)
        except LookupError:
            continue
        for model in cfg.get_models():
            if model._meta.label_lower not in excl:
                out.append(model)
    from apps.audit.models import AuditEvent
    if AuditEvent not in out:out.append(AuditEvent)
    return out


def scoped_queryset(model, company):
    mgr = getattr(model, "all_objects", None) or model._default_manager
    qs = mgr.all()
    names = {f.name for f in model._meta.concrete_fields}
    if model._meta.label_lower == "core.company":
        return qs.filter(pk=company.pk)
    if "company" in names:
        return qs.filter(company=company)
    for f in model._meta.concrete_fields:
        if isinstance(f, ForeignKey):
            rel_names = {x.name for x in f.related_model._meta.concrete_fields}
            if "company" in rel_names:
                return qs.filter(**{f"{f.name}__company": company})
            if f.related_model._meta.label_lower == "core.company":
                return qs.filter(**{f.name: company})
    return qs  # tables globales (catalogue)


def _dump_data(code, company):
    objs, rows = [], 0
    for model in module_models(code):
        qs=scoped_queryset(model, company)
        if model._meta.label_lower=="audit.auditevent" and code!="ADMIN":qs=qs.filter(module_code=code)
        items = list(qs)
        rows += len(items)
        objs.extend(items)
    return serializers.serialize("json", objs).encode(), rows


def _dump_files(code, company):
    prefixes = (manifests.get(code) or {}).get("files_prefixes", [])
    root = media_root()
    buf, n = io.BytesIO(), 0
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        names = set()
        for model in module_models(code):
            fields = [f for f in model._meta.concrete_fields if isinstance(f, FileField)]
            if not fields:
                continue
            for obj in scoped_queryset(model, company):
                names.update(getattr(obj, f.name).name for f in fields if getattr(obj, f.name))
        root = root.resolve()
        for name in sorted(names):
            p = (root / name).resolve()
            if (p.is_relative_to(root) and p.is_file()
                    and any(name == pre.rstrip("/") or name.startswith(pre.rstrip("/") + "/") for pre in prefixes)):
                z.write(p, name)
                n += 1
    return buf.getvalue(), n


def _module(company, code):
    m = InstalledModule.objects.filter(company=company, code=code).first()
    if m is None:
        raise BusinessError("PACKAGE_INVALID", detail=f"module {code} non installé")
    return m


def run_backup(company, code, kind=Backup.DATA, origin="MANUAL", user=None):
    """Exécute une sauvegarde (synchrone). Une seule en cours par module."""
    mod = _module(company, code)
    if Backup.objects.filter(company=company, module_code=code, status=Backup.RUNNING,
                             started_at__gte=timezone.now() - timedelta(hours=2)).exists():
        raise BusinessError("BACKUP_RUNNING")
    b = Backup.objects.create(company=company, module_code=code, kind=kind, module_version=mod.semver,
                              origin=origin, created_by=user if getattr(user, "pk", None) else None)
    try:
        payload, rows = _dump_data(code, company) if kind == Backup.DATA else _dump_files(code, company)
        man = {"company": company.code, "company_id": str(company.pk), "module": code, "version": mod.semver, "kind": kind,
               "created_at": b.started_at.isoformat(), "rows": rows}
        data = archive.pack(man, payload)
        quota = (mod.quota_max_mb or 0) * 1048576
        if quota and mod.storage_used_bytes + len(data) > quota:
            raise BusinessError("QUOTA_EXCEEDED")
        name = f"{code}-{kind.lower()}-{timezone.localtime(b.started_at):%Y%m%d-%H%M%S}-{b.pk.hex}.bsk"
        path = backup_dir(company) / name
        path.write_bytes(data)
        b.file_path, b.file_name = str(path), name
        b.size_bytes, b.rows = len(data), rows
        b.checksum_sha256 = archive.read_manifest(data)["checksum_sha256"]
        b.encryption_key_id = archive.key_id()
        b.status, b.finished_at = Backup.DONE, timezone.now()
        b.save()
        recompute_storage(company)
        emit("ADMIN", "sauvegardes", "create", obj=b, label=f"Sauvegarde {mod.display_name} · {b.get_kind_display()}",
             company=company, user=user)
    except Exception as e:
        b.status, b.finished_at = Backup.FAILED, timezone.now()
        b.error = getattr(e, "message", None) or str(e) or e.__class__.__name__
        b.save()
        emit("ADMIN", "sauvegardes", "create", obj=b, label=f"Sauvegarde {mod.display_name} échouée", status="ERROR",
             response={"error": b.error}, company=company, user=user)
        from apps.core.services.notifications import notify_admins
        notify_admins(company, "BACKUP_FAILED", f"Sauvegarde {mod.display_name} échouée", b.error,
                      link="/securite/sauvegardes/?filter=FAILED")
    return b


def import_backup(company, uploaded, user=None):
    data = uploaded.read()
    man, _payload = archive.unpack(data)
    if man.get("company") != company.code or man.get("company_id", str(company.pk)) != str(company.pk):
        raise BusinessError("BACKUP_CORRUPT", detail="l'archive appartient à une autre société")
    code = man.get("module")
    _module(company, code)
    name = f"{code}-{man.get('kind', 'DATA').lower()}-import-{timezone.localtime():%Y%m%d-%H%M%S}-{uuid.uuid4().hex}.bsk"
    path = backup_dir(company) / name
    path.write_bytes(data)
    b = Backup.objects.create(
        company=company, module_code=code, kind=man.get("kind", Backup.DATA), module_version=man.get("version", ""),
        size_bytes=len(data), origin="IMPORTED", status=Backup.DONE, file_path=str(path), file_name=name,
        checksum_sha256=man.get("checksum_sha256", ""), encryption_key_id=man.get("key_id", ""),
        rows=man.get("rows", 0), finished_at=timezone.now(), created_by=user)
    recompute_storage(company)
    emit("ADMIN", "sauvegardes", "create", obj=b, label=f"Sauvegarde importée · {code}", company=company)
    return b


def _restore_data(company, code, payload):
    objs = [d for d in serializers.deserialize("json", payload, ignorenonexistent=True)
            if d.object._meta.label_lower not in LOCAL_AUTHORITY_MODELS]
    allowed = set(module_models(code))
    lookup = {(d.object.__class__, d.object.pk): d.object for d in objs}

    def owner(obj, seen=None):
        seen = set() if seen is None else seen
        marker = (obj.__class__, obj.pk)
        if marker in seen:
            return None
        seen.add(marker)
        if obj._meta.label_lower == "core.company":
            return obj.pk
        if hasattr(obj, "company_id"):
            return obj.company_id
        for field in obj._meta.concrete_fields:
            if isinstance(field, ForeignKey):
                pk = getattr(obj, field.attname)
                if pk is None:
                    continue
                related = lookup.get((field.related_model, pk))
                if related is None:
                    related = field.related_model._base_manager.filter(pk=pk).first()
                if related is not None:
                    found = owner(related, seen)
                    if found is not None:
                        return found
        return None

    for d in objs:
        obj = d.object
        if obj.__class__ not in allowed or owner(obj) not in (None, company.pk):
            raise BusinessError("BACKUP_CORRUPT", detail="données hors du périmètre du module ou de la société")
        existing = obj.__class__._base_manager.filter(pk=obj.pk).first()
        if existing is not None and owner(existing) not in (None, company.pk):
            raise BusinessError("BACKUP_CORRUPT", detail="identifiant appartenant à une autre société")
    # Deserializers save raw and bypass model.save(): preflight evidence explicitly.
    # Existing work is append-only across module rollback; no credential/session rollback.
    retain_existing={"audit.auditevent","core.draft","treasury.mobilemoneyintent","treasury.mobilemoneyaccount", "iam.user"}
    unchanged=set()
    def same_fields(left,right):
        # Match the archive representation (Django emits millisecond datetimes).
        return serializers.serialize("json",[left])==serializers.serialize("json",[right])
    for d in objs:
        obj=d.object;label=obj._meta.label_lower
        if label == "iam.user":
            # An absent historical account is recovered locked. Existing users
            # keep current passwords, flags, profiles and account state.
            obj.set_unusable_password()
            obj.is_superuser = False
            obj.status = obj.INACTIVE
            obj.must_change_password = True
        existing=obj.__class__._base_manager.filter(pk=obj.pk).first()
        posted=label=="accounting.entry" and existing and existing.status=="VALIDATED"
        if label=="treasury.operation" and existing and existing.source=="MOBILE_MONEY" and existing.status=="VALIDATED":posted=True
        if label=="accounting.entryline":
            from apps.accounting.models import Entry
            parent=Entry.all_objects.filter(pk=obj.entry_id,status="VALIDATED").exists()
            old_parent=bool(existing and Entry.all_objects.filter(pk=existing.entry_id,status="VALIDATED").exists())
            posted=parent or old_parent
        if posted:
            if not existing or not same_fields(existing,obj):
                raise BusinessError("BACKUP_CORRUPT",detail="restauration incompatible avec des écritures validées ; utilisez un environnement isolé")
            unchanged.add((obj.__class__,obj.pk))
        if label in retain_existing and existing:
            if label=="audit.auditevent" and not same_fields(existing,obj):
                raise BusinessError("BACKUP_CORRUPT",detail="conflit d'identité dans le journal d'audit")
            unchanged.add((obj.__class__,obj.pk))
    keep = {}
    with transaction.atomic():
        with connection.constraint_checks_disabled():
            for d in objs:
                if (d.object.__class__,d.object.pk) not in unchanged:d.save()
                keep.setdefault(d.object.__class__, set()).add(d.object.pk)
        # Lignes créées après la sauvegarde : retirées (logiquement si possible)
        for model in module_models(code):
            ids = keep.get(model, set())
            extra = scoped_queryset(model, company).exclude(pk__in=ids)
            if model._meta.label_lower in ({"core.company"} | retain_existing):
                continue
            if model._meta.label_lower=="treasury.operation" and extra.filter(source="MOBILE_MONEY",status="VALIDATED").exists():
                raise BusinessError("BACKUP_CORRUPT",detail="encaissements vérifiés plus récents ; restauration isolée requise")
            if hasattr(model, "is_deleted"):
                for o in extra.filter(is_deleted=False):
                    o.is_deleted = True
                    o.deleted_at = timezone.now()
                    o.save()
            else:
                extra.delete()
        connection.check_constraints()
    return len(objs)


def _restore_files(payload):
    root = media_root().resolve()
    n = 0
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        for info in z.infolist():
            target = (root / info.filename).resolve()
            if not target.is_relative_to(root) or target == root:  # protection « zip slip »
                continue
            if info.is_dir():
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(z.read(info))
            n += 1
    return n


def restore(backup: Backup, confirm_name, user=None):
    company = backup.company
    if getattr(settings, "SAAS_ENABLED", False) and backup.module_code == "ADMIN":
        from apps.core.models import CompanyOwnership
        scope = current_scope()
        if (scope is None or scope.mode != "tenant" or getattr(getattr(user, "_state", None), "db", None) != scope.database
                or not getattr(user, "is_active", False)
                or not CompanyOwnership.objects.filter(company=company, owner_id=getattr(user, "pk", None)).exists()):
            raise PermissionDenied("Only the designated Company Administrator can restore Administration")
    mod = _module(company, backup.module_code)
    if backup.status != Backup.DONE:
        raise BusinessError("BACKUP_NOT_DONE")
    if not matches_module_name(mod, confirm_name, user):
        raise BusinessError("CONFIRM_NAME")
    if backup.module_version and backup.module_version != mod.semver:
        raise BusinessError("VERSION_MISMATCH", a=backup.module_version, b=mod.semver)
    data = artifact_path(backup).read_bytes()
    _man, payload = archive.unpack(data)
    if (_man.get("company") != company.code
            or _man.get("company_id", str(company.pk)) != str(company.pk)
            or _man.get("module") != backup.module_code
            or _man.get("kind") != backup.kind
            or _man.get("version") != backup.module_version):
        raise BusinessError("BACKUP_CORRUPT", detail="identité de l'archive incohérente")
    pre = run_backup(company, mod.code, backup.kind, origin="PRE_RESTORE", user=user)
    if pre.status != Backup.DONE:
        raise BusinessError("BACKUP_CORRUPT", detail="la sauvegarde de sécurité préalable a échoué")
    prev_status = mod.status
    InstalledModule.objects.filter(pk=mod.pk).update(status=InstalledModule.MAINTENANCE)
    try:
        with transaction.atomic():
            event=emit("ADMIN", "sauvegardes", "restore", obj=backup,
                       label=f"Restauration {mod.display_name}", company=company,user=user,
                       params={"backup_id":str(backup.pk),"pre_restore_id":str(pre.pk)})
            if event is None:
                raise BusinessError("BACKUP_CORRUPT",detail="audit indisponible ; restauration annulée")
            n = _restore_data(company, mod.code, payload) if backup.kind == Backup.DATA else _restore_files(payload)
            backup.refresh_from_db()
            backup.restored_at, backup.restored_by = timezone.now(), user
            backup.save(update_fields=["restored_at", "restored_by", "updated_at"])
    finally:
        mod.refresh_from_db()
        mod.status = prev_status if prev_status != InstalledModule.MAINTENANCE else InstalledModule.ACTIVE
        mod.save(update_fields=["status"])
    from apps.iam.services.privileges import invalidate
    invalidate(company.pk)
    from apps.core.services.notifications import notify_admins
    notify_admins(company, "MODULE_RESTORED", f"{mod.display_name} restauré",
                  f"Données ramenées au {timezone.localtime(backup.started_at):%d/%m/%Y %H:%M}.")
    return n


def deletable(b: Backup):
    if b.legal_hold:
        return False, "Sauvegarde sous conservation légale"
    if b.status == Backup.DONE:
        last = Backup.objects.filter(company=b.company, module_code=b.module_code, status=Backup.DONE) \
            .order_by("-started_at").first()
        if last and last.pk == b.pk:
            return False, "Dernière sauvegarde réussie du module"
    return True, ""


def delete_backup(b: Backup):
    ok, _ = deletable(b)
    if not ok:
        raise BusinessError("BACKUP_LAST")
    if b.file_path:
        path = artifact_path(b)
        if path.exists():
            path.unlink()
    emit("ADMIN", "sauvegardes", "delete", obj=b, label=f"Sauvegarde supprimée · {b}", company=b.company)
    b.delete()
    recompute_storage(b.company)


def recompute_storage(company):
    """Espace utilisé par module = ses sauvegardes (+ médias pour ADMIN)."""
    from django.db.models import Sum
    total = {}
    for code, size in Backup.objects.filter(company=company, status=Backup.DONE).values_list("module_code") \
            .annotate(s=Sum("size_bytes")).values_list("module_code", "s"):
        total[code] = size or 0
    media = dir_size(media_root())
    for m in InstalledModule.objects.filter(company=company):
        used = total.get(m.code, 0) + (media if m.code == "ADMIN" else 0)
        if used != m.storage_used_bytes:
            InstalledModule.objects.filter(pk=m.pk).update(storage_used_bytes=used)
            if m.quota_alert_mb and used > m.quota_alert_mb * 1048576 >= m.storage_used_bytes:
                from apps.core.services.notifications import notify_admins
                notify_admins(company, "QUOTA_ALERT", f"Quota d'alerte dépassé · {m.display_name}",
                              f"{used / 1048576:.1f} Mo utilisés (alerte {m.quota_alert_mb} Mo).")


def dir_size(path: Path):
    if not path.exists():
        return 0
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file())


def due_backups(company, now=None):
    """Sauvegardes planifiées échues (politique par module)."""
    from apps.plateforme.models import FREQ_DAYS
    now = now or timezone.now()
    out = []
    for m in InstalledModule.objects.filter(company=company).exclude(status=InstalledModule.UNINSTALLED):
        for kind, freq in ((Backup.DATA, m.backup_data_every), (Backup.FILES, m.backup_files_every)):
            days = FREQ_DAYS.get(freq)
            if not days:
                continue
            last = Backup.objects.filter(company=company, module_code=m.code, kind=kind, status=Backup.DONE) \
                .order_by("-started_at").first()
            if last is None or last.started_at + timedelta(days=days) <= now:
                out.append((m.code, kind))
    return out


def retention_purge(company):
    """Garde les 30 dernières par module & type + la première de chaque mois (12 mois)
    + conservation légale ; jamais la dernière réussie."""
    removed = 0
    for code in set(Backup.objects.filter(company=company).values_list("module_code", flat=True)):
        for kind in (Backup.DATA, Backup.FILES):
            qs = list(Backup.objects.filter(company=company, module_code=code, kind=kind).order_by("-started_at"))
            keep = {b.pk for b in qs[:30]} | {b.pk for b in qs if b.legal_hold}
            months = {}
            for b in reversed(qs):
                key = (b.started_at.year, b.started_at.month)
                if b.status == Backup.DONE and key not in months and b.started_at >= timezone.now() - timedelta(days=366):
                    months[key] = b.pk
            keep |= set(months.values())
            for b in qs[30:]:
                if b.pk not in keep and deletable(b)[0]:
                    if b.file_path:
                        path = artifact_path(b)
                        if path.exists():
                            path.unlink()
                    b.delete()
                    removed += 1
    return removed
