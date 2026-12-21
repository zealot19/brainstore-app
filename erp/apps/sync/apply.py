"""Apply engine — idempotently apply an incoming change to the local DB.

Runs under `suspend_capture()` so applying a remote change does not re-emit a
local ChangeLog entry (no echo loop). Upserts by UUID; preserves the incoming
`updated_at` (via QuerySet.update, which bypasses auto_now) so watermarks and
last-write-wins conflict resolution stay coherent.
"""
import base64
import os
from pathlib import Path
from apps.tenancy.storage import media_root

from django.apps import apps as django_apps
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.db.models import DateField, DateTimeField, ForeignKey
from django.utils.dateparse import parse_datetime

from apps.sync import membership
from apps.sync.capture import suspend_capture


def _write_media(payload):
    """Écrit les fichiers média embarqués (base64) dans le MEDIA_ROOT local, au même
    chemin relatif que la source -> le FileField (dont le chemin est déjà appliqué)
    résout un vrai fichier côté agence. Idempotent (n'écrase pas un fichier existant)."""
    media = (payload or {}).get("__media__") or {}
    root = media_root() if getattr(settings, "MEDIA_ROOT", "") else ""
    if not root or not media:
        return
    for info in media.values():
        name, b64 = info.get("name"), info.get("b64")
        if not name or not b64:
            continue
        root_path = Path(root).resolve()
        relative = Path(name)
        path = (root_path / relative).resolve()
        if relative.is_absolute() or not path.is_relative_to(root_path) or path == root_path:
            raise ValidationError("Chemin de fichier de synchronisation invalide.")
        if os.path.exists(path):
            continue
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(base64.b64decode(b64))
        except Exception:
            pass


def _unique_conflict(model, manager, defaults):
    """Ligne locale partageant une clé naturelle (unique / unique_together) avec
    `defaults`, sous un PK différent (seed par instance). Renvoie None si aucune."""
    for f in model._meta.concrete_fields:
        if getattr(f, "unique", False) and not f.primary_key \
                and f.attname in defaults and defaults[f.attname] is not None:
            row = manager.filter(**{f.attname: defaults[f.attname]}).first()
            if row is not None:
                return row
    for ut in getattr(model._meta, "unique_together", ()):  # tuples de noms de champs
        keys, ok = {}, True
        for name in ut:
            an = model._meta.get_field(name).attname
            if an not in defaults:
                ok = False
                break
            keys[an] = defaults[an]
        if ok and keys:
            row = manager.filter(**keys).first()
            if row is not None:
                return row
    return None


def _field_by_attname(model, attname):
    for f in model._meta.concrete_fields:
        if f.attname == attname:
            return f
    return None


def _to_python(field, value):
    if value is None:
        return None
    if isinstance(field, ForeignKey):
        return field.target_field.to_python(value)
    # Un DateField PUR (pas un DateTimeField, qui en hérite) peut recevoir une valeur
    # datetime ISO complète (ex. « 2026-10-12T08:44:45.124265+00:00 ») : DateField.to_python
    # n'accepte que AAAA-MM-JJ et lèverait une ValidationError qui bloque tout le cycle de
    # synchro. On conserve la partie date.
    if isinstance(field, DateField) and not isinstance(field, DateTimeField) and isinstance(value, str):
        dt = parse_datetime(value)
        if dt is not None:
            value = dt.date().isoformat()
    return field.to_python(value)


def _incoming_dt(entry):
    v = entry.get("version")
    if isinstance(v, str):
        return parse_datetime(v)
    return v


def _apply_m2m(model, entry) -> str:
    """Table de liaison M2M auto-créée (PK bigint non fiable entre instances) :
    on identifie la ligne par le COUPLE de FK et on upsert/supprime par ce couple."""
    payload = entry.get("payload") or {}
    fks = [f for f in model._meta.concrete_fields if isinstance(f, ForeignKey)]
    keys = {}
    for f in fks:
        raw = payload.get(f.attname)
        if raw in (None, ""):
            return "ignored"
        keys[f.attname] = _to_python(f, raw)
    with suspend_capture():
        if entry["op"] == "delete":
            model._default_manager.filter(**keys).delete()
            return "applied"
        model._default_manager.get_or_create(**keys)
        return "applied"


def apply_change(entry) -> str:
    """Apply one change entry. Returns 'applied' | 'skipped' | 'ignored'."""
    model = django_apps.get_model(entry["entity"])
    if getattr(model._meta, "auto_created", False):   # M2M through table
        if not membership.is_syncable_m2m(model):
            raise ValidationError("Modèle non synchronisable.")
        return _apply_m2m(model, entry)
    if not membership.is_syncable_model(model):
        raise ValidationError("Modèle non synchronisable.")
    pk = entry["object_id"]
    op = entry["op"]
    from apps.sync.conflicts import STOCK_ENTITIES,fingerprint,record_stock_conflict
    from apps.sync.models import RejectedStockAttempt
    stock=model._meta.label_lower in STOCK_ENTITIES
    if stock and RejectedStockAttempt.objects.filter(pk=fingerprint(entry)).exists():return 'ignored'
    manager = getattr(model, "all_objects", None) or model._default_manager

    with suspend_capture():
        if op == "delete":
            local = manager.filter(pk=pk).first()
            if local is None:
                return "ignored"
            if stock:
                record_stock_conflict(entry,local);return 'conflict'
            incoming = _incoming_dt(entry)
            local_v = getattr(local, "updated_at", None)
            if incoming and local_v and local_v > incoming:
                return "skipped"
            if hasattr(local, "is_deleted"):
                manager.filter(pk=pk).update(is_deleted=True)
            else:
                local.delete()
            return "applied"

        # upsert
        payload = entry.get("payload") or {}
        pk_name = model._meta.pk.attname
        defaults = {}
        for attname, raw in payload.items():
            if attname == pk_name:
                continue
            f = _field_by_attname(model, attname)
            if f is None:
                continue
            val = _to_python(f, raw)
            # FK vers une cible NON synchronisée (pile héritée morte, contenttype…) :
            # la ligne n'existera jamais localement -> on annule le lien s'il est
            # nullable (évite une violation de FK au commit). Sinon on le garde.
            if isinstance(f, ForeignKey) and val is not None and f.null \
                    and not membership.is_syncable_model(f.related_model):
                val = None
            defaults[attname] = val

        _write_media(payload)   # reconstitue les fichiers média (logos…) localement

        local = manager.filter(pk=pk).first()
        if local is not None:
            incoming = _incoming_dt(entry)
            local_v = getattr(local, "updated_at", None)
            if all(getattr(local,key)==value for key,value in defaults.items()):return 'ignored'
            if stock:
                same=all(getattr(local,key)==value for key,value in defaults.items() if key not in {'updated_at','version'})
                raw_base=payload.get('__base_version__')
                base=parse_datetime(raw_base) if isinstance(raw_base,str) else None
                if not same and (model._meta.label_lower=='business.stockmove' or base is None or base!=local_v):
                    record_stock_conflict(entry,local);return 'conflict'
            if incoming and local_v and local_v > incoming:
                return "skipped"  # local is newer (out-of-order replay)
            manager.filter(pk=pk).update(**defaults)
            return "applied"

        # create with the given pk, then pin the timestamps the snapshot carried
        obj = model(pk=pk, **defaults)
        try:
            with transaction.atomic():
                obj.save(force_insert=True)
        except IntegrityError:
            # Un enregistrement local partage une clé naturelle unique sous un
            # autre PK (seed par instance : devise, UdM, permission…). Le master
            # fait autorité -> on remplace le seed local puis on ré-insère.
            conflict = _unique_conflict(model, manager, defaults)
            if conflict is None or str(conflict.pk) == str(pk):
                raise
            manager.filter(pk=conflict.pk).delete()
            obj.save(force_insert=True)
        ts = {k: defaults[k] for k in ("created_at", "updated_at") if k in defaults}
        if ts:
            manager.filter(pk=pk).update(**ts)
        return "applied"
