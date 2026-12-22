"""Cycle de vie des modules (§12.6) : installation / mise à jour par paquet signé,
licence, configuration de sauvegarde, désinstallation."""
import base64
import io
import json
import os
import re
import zipfile
from datetime import timedelta
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from django.conf import settings
from django.core.cache import cache
from django.core.management import call_command
from django.core.exceptions import PermissionDenied
from apps.tenancy.context import current_scope,database_alias
from apps.tenancy.storage import backup_root
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.audit.services import emit
from apps.core.crypto import encrypt
from apps.core.errors import BusinessError
from apps.core.module_names import module_label
from apps.iam.services.privileges import invalidate
from apps.plateforme.models import Backup, InstalledModule, ModuleUpdateJob
from apps.plateforme.services import backups, catalogue, licences
from apps.plateforme.services.names import matches_module_name

SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


def vtuple(v):
    m = SEMVER.match(v or "")
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def satisfies(installed, constraint):
    """Contraintes de dépendance simples : '>=2.0.5', '==1.0.0', '>1.2.0'."""
    m = re.match(r"^(>=|==|>|<=|<)?\s*(\d+\.\d+\.\d+)$", constraint or "")
    if not m:
        return True
    op, ver = m.group(1) or "==", vtuple(m.group(2))
    cur = vtuple(installed)
    return {"<": cur < ver, "<=": cur <= ver, "==": cur == ver, ">": cur > ver, ">=": cur >= ver}[op]


# ─── Clé de l'éditeur (Ed25519) ─────────────────────────────────────────────
def _pub_path():
    return Path(settings.PUBLISHER_PUBLIC_KEY_FILE)


def ensure_dev_keys():
    """Génère une paire de clés éditeur locale (dev/tests) si aucune n'existe."""
    pub = _pub_path()
    priv = pub.with_name("private.pem")
    if pub.exists():
        return priv if priv.exists() else None
    pub.parent.mkdir(parents=True, exist_ok=True)
    key = Ed25519PrivateKey.generate()
    priv.write_bytes(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                       serialization.NoEncryption()))
    pub.write_bytes(key.public_key().public_bytes(serialization.Encoding.PEM,
                                                  serialization.PublicFormat.SubjectPublicKeyInfo))
    return priv


def public_key():
    p = _pub_path()
    if not p.exists():
        return None
    return serialization.load_pem_public_key(p.read_bytes())


def build_package(manifest: dict, private_key_path) -> bytes:
    """Construit un paquet .zip signé (outil éditeur / tests)."""
    key = serialization.load_pem_private_key(Path(private_key_path).read_bytes(), password=None)
    mbytes = json.dumps(manifest, ensure_ascii=False, indent=1).encode()
    sig = base64.b64encode(key.sign(mbytes)).decode()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", mbytes)
        z.writestr("manifest.sig", sig)
    return buf.getvalue()


def read_package(data: bytes):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            mbytes, sig = z.read("manifest.json"), z.read("manifest.sig")
    except KeyError:
        raise BusinessError("PACKAGE_SIGNATURE")
    except Exception:
        raise BusinessError("PACKAGE_INVALID", detail="archive .zip illisible")
    key = public_key()
    if key is None:
        raise BusinessError("PACKAGE_SIGNATURE")
    try:
        key.verify(base64.b64decode(sig), mbytes)
    except (InvalidSignature, ValueError):
        raise BusinessError("PACKAGE_SIGNATURE")
    try:
        man = json.loads(mbytes)
    except ValueError:
        raise BusinessError("PACKAGE_INVALID", detail="manifest.json invalide")
    for k in ("code", "name", "version", "functions"):
        if k not in man:
            raise BusinessError("PACKAGE_INVALID", detail=f"clé « {k} » absente du manifeste")
    if not SEMVER.match(man["version"]):
        raise BusinessError("PACKAGE_INVALID", detail="version non sémantique (x.y.z)")
    return man


def _step(job, i, extra=""):
    job.step_label = ModuleUpdateJob.STEPS[i]
    job.progress = round((i + 1) / len(ModuleUpdateJob.STEPS) * 100)
    job.log = job.log + [{"step": job.step_label, "at": timezone.now().isoformat(), "detail": extra}]
    job.save(update_fields=["step_label", "progress", "log"])


def install_package(company, uploaded, user):
    """Installation / mise à jour. Tout échec après la sauvegarde préalable
    restaure le module à son état antérieur."""
    if getattr(settings,"AGENCY_MODE",False):raise PermissionDenied("Install verified modules in the company cloud")
    data = uploaded.read()
    job = ModuleUpdateJob.objects.create(company=company, package_name=getattr(uploaded, "name", "paquet.zip"),
                                         user=user)
    try:
        man = read_package(data)
        _step(job, 0, "signature Ed25519 vérifiée")
        code = man["code"]
        scope=current_scope()
        if scope is not None and scope.mode=="tenant":
            from django.db import connections
            from django.db.migrations.executor import MigrationExecutor
            executor=MigrationExecutor(connections[database_alias()])
            if executor.migration_plan(executor.loader.graph.leaf_nodes()):
                raise BusinessError("PACKAGE_INVALID",detail="Mettre à jour le schéma avec saas_migrate avant d’activer le module")
        current = InstalledModule.objects.filter(company=company, code=code).first()
        job.module_code, job.to_version = code, man["version"]
        job.from_version = current.semver if current else ""
        job.save(update_fields=["module_code", "to_version", "from_version"])
        if current and current.status != InstalledModule.UNINSTALLED and vtuple(man["version"]) <= vtuple(current.semver):
            raise BusinessError("PACKAGE_VERSION")
        for dep, cons in (man.get("requires") or {}).items():
            d = InstalledModule.objects.filter(company=company, code=dep).exclude(status=InstalledModule.UNINSTALLED).first()
            if d is None or not satisfies(d.semver, cons):
                raise BusinessError("PACKAGE_REQUIRES", detail=f"{dep} {cons}")
    except BusinessError as e:
        job.status, job.error, job.finished_at = ModuleUpdateJob.FAILED, e.message, timezone.now()
        job.save()
        raise

    pre = None
    if current and current.status != InstalledModule.UNINSTALLED:
        pre = backups.run_backup(company, code, Backup.DATA, origin="PRE_UPDATE", user=user)
        job.pre_backup = pre
        job.save(update_fields=["pre_backup"])
        _step(job, 1, f"sauvegarde {pre.get_status_display().lower()}")
        if pre.status != Backup.DONE:
            job.status, job.error, job.finished_at = ModuleUpdateJob.FAILED, pre.error, timezone.now()
            job.save()
            raise BusinessError("BACKUP_CORRUPT", detail="sauvegarde avant mise à jour échouée")
        InstalledModule.objects.filter(pk=current.pk).update(status=InstalledModule.MAINTENANCE)
    else:
        _step(job, 1, "première installation : pas de sauvegarde préalable")
    try:
        pkg_dir = backup_root() / "packages"
        pkg_dir.mkdir(mode=0o700,parents=True, exist_ok=True)
        package_path=pkg_dir / f"{code}-{man['version']}.zip"
        if package_path.is_symlink():raise PermissionDenied("Symbolic package archive refused")
        package_path.write_bytes(data);package_path.chmod(0o600)
        _step(job, 2, "paquet archivé")
        if current_scope() is None:
            call_command("migrate", interactive=False, verbosity=0)
        _step(job, 3, "migrations appliquées")
        with transaction.atomic():
            catalogue.sync_catalog(man)
            mod = current or InstalledModule(company=company, code=code)
            mod.name, mod.semver, mod.manifest = module_label(code, man["name"]), man["version"], man
            mod.is_system = bool(man.get("system"))
            mod.status = InstalledModule.ACTIVE
            if current:
                mod.upgraded_at = timezone.now()
            mod.save()
            _seed_from_manifest(company, man)
        _step(job, 4, "catalogue synchronisé (nouveaux droits accordés au seul profil ADMINISTRATEUR)")
        if current_scope() is not None and current_scope().mode=="tenant":
            from apps.tenancy.cache import invalidate_company_cache
            invalidate_company_cache(company.pk)
        else:
            cache.clear()
        invalidate(company.pk)
        _step(job, 5)
    except Exception as e:
        job.status, job.error, job.finished_at = ModuleUpdateJob.FAILED, str(e), timezone.now()
        job.save()
        if pre is not None and pre.status == Backup.DONE:
            mod = InstalledModule.objects.get(pk=current.pk)
            backups._restore_data(company, code, backups.archive.unpack(Path(pre.file_path).read_bytes())[1])
            InstalledModule.objects.filter(pk=mod.pk).update(status=InstalledModule.ACTIVE)
        raise BusinessError("PACKAGE_INVALID", detail=f"échec, état antérieur restauré ({e})")
    job.status, job.finished_at = ModuleUpdateJob.DONE, timezone.now()
    job.save()
    emit("ADMIN", "modules", "update", obj=mod, company=company, user=user,
         label=f"{mod.display_name} {'mis à jour en' if current else 'installé'} {mod.semver}")
    return job, mod


def _seed_from_manifest(company, man):
    """Nouveaux droits -> profil ADMINISTRATEUR uniquement ; déclencheurs proposés."""
    from apps.audit.models import AuditTrigger
    from apps.iam.models import Profile
    from apps.iam.services.privileges import grant_full, profile_tree, save_profile_tree
    admin_p = Profile.objects.filter(company=company, name="ADMINISTRATEUR").first()
    if admin_p is not None:
        tree = profile_tree(admin_p)
        add = grant_full(admin_p, [man["code"]])
        tree["modules"] = sorted(set(tree["modules"]) | set(add["modules"]))
        tree["functions"].update(add["functions"])
        tree["privileges"].update(add["privileges"])
        from apps.iam.models import User
        actor = User.objects.filter(company=company, is_superuser=True).first()
        if actor:
            save_profile_tree(admin_p, tree, actor)
    for t in man.get("seed_triggers", []):
        AuditTrigger.objects.get_or_create(
            company=company, module_code=man["code"], action=t["action"],
            defaults={"functions": t.get("functions", ["create", "edit", "delete"]), "label": t.get("label", t["action"])})


def renew_licence(mod: InstalledModule, key, user=None):
    info = licences.decode(key, mod.company.code, mod.code)
    mod.licence_key_enc = encrypt(key.strip().upper())
    mod.licence_expires_on = info["expires_on"]
    mod.licence_max_users = info["max_users"]
    mod.licence_max_branches = info["max_branches"]
    if mod.status == InstalledModule.READ_ONLY:
        mod.status = InstalledModule.ACTIVE
    mod.save()
    invalidate(mod.company_id)
    emit("ADMIN", "modules", "attrib", obj=mod, label=f"Licence {mod.display_name} renouvelée", user=user,
         params={"expires_on": str(info["expires_on"] or "permanente")})
    return info


def configure(mod: InstalledModule, data_every, files_every, quota_max, quota_alert, user=None):
    if not (quota_max and quota_alert and 0 < quota_alert < quota_max):
        raise BusinessError("QUOTA_ALERT_ORDER", field="quota_alert_mb")
    mod.backup_data_every, mod.backup_files_every = data_every, files_every
    mod.quota_max_mb, mod.quota_alert_mb = quota_max, quota_alert
    mod.save()
    emit("ADMIN", "modules", "update", obj=mod, label=f"Configuration de sauvegarde · {mod.display_name}", user=user)


def uninstall(mod: InstalledModule, confirm_name, user=None):
    if mod.is_system or mod.code == "ADMIN":
        raise BusinessError("SYSTEM_MODULE")
    if not matches_module_name(mod, confirm_name, user):
        raise BusinessError("CONFIRM_NAME")
    recent = Backup.objects.filter(company=mod.company, module_code=mod.code, status=Backup.DONE,
                                   started_at__gte=timezone.now() - timedelta(hours=24)).exists()
    if not recent:
        raise BusinessError("BACKUP_REQUIRED")
    with transaction.atomic():
        mod.status = InstalledModule.UNINSTALLED
        mod.save(update_fields=["status"])
        # The catalogue is shared. Effective permissions already exclude this
        # company's uninstalled module without disabling other companies.
    invalidate(mod.company_id)
    emit("ADMIN", "modules", "update", obj=mod, label=f"{mod.display_name} désinstallé (données archivées)", user=user)


def licence_and_quota_check(company):
    """Tâche quotidienne : alerte 30 j avant expiration, lecture seule si expirée."""
    from apps.core.services.notifications import notify_admins
    today = timezone.localdate()
    for m in InstalledModule.objects.filter(company=company).exclude(status=InstalledModule.UNINSTALLED):
        if not m.licence_expires_on:
            continue
        days = (m.licence_expires_on - today).days
        if days < 0 and m.status == InstalledModule.ACTIVE:
            m.status = InstalledModule.READ_ONLY
            m.save(update_fields=["status"])
            invalidate(company.pk)
            notify_admins(company, "LICENCE_EXPIRY", f"Licence {m.display_name} expirée : module en lecture seule")
        elif 0 <= days <= 30:
            notify_admins(company, "LICENCE_EXPIRY", f"Licence {m.display_name} : {days} jour(s) restant(s)")
