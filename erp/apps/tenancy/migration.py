"""Read-only legacy inventory and isolated migration preparation.

A shared legacy database is inspected through explicit deployment connections;
unknown ownership is a blocker, never permission to copy foreign information.
"""
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import uuid

from django.apps import apps
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import connections, transaction
from django.db.models import ForeignKey, FileField

from .native import canonical, json_bytes, quote, tables

# These authorities are instance-local. A migration creates reviewed local
# ownership and invalidates authentication rather than importing root powers.
EXCLUDED = frozenset({"sessions.session", "core.companyownership", "core.owneractivationreceipt",
    "core.ownershiptransferreceipt", "core.supportaccess", "iam.mfadevice", "iam.passwordresettoken",
    "iam.loginattempt", "plateforme.platformoperatorgrant"})
GLOBAL_REFERENCES = frozenset({"contenttypes.contenttype", "auth.permission", "iam.modulecatalog",
                              "iam.functioncatalog", "iam.privilegecatalog"})
ACTOR_FIELDS = frozenset({"created_by", "updated_by", "deleted_by", "uploaded_by", "restored_by", "closed_by",
                         "validated_by", "approved_by", "resolved_by"})


def _key(value):
    try:
        return str(uuid.UUID(str(value)))
    except (ValueError, TypeError, AttributeError):
        return str(value)


def _is_actor(model, field):
    return field.name in ACTOR_FIELDS or (model._meta.label_lower == "audit.auditevent" and field.name == "user")


@contextmanager
def readonly_source(alias):
    if alias not in connections.databases:
        raise ValidationError("Configure an explicit legacy source connection")
    if getattr(settings, "SAAS_ENABLED", False) and alias == "default":
        raise ValidationError("The SaaS control database cannot be a legacy company source")
    source = connections[alias]
    source.ensure_connection()
    if source.in_atomic_block:
        raise ValidationError("Inspect the legacy source outside an existing transaction")
    if source.vendor == "sqlite":
        with source.cursor() as cursor:
            cursor.execute("PRAGMA query_only")
            previous = cursor.fetchone()[0]
            cursor.execute("PRAGMA query_only=ON")
        try:
            with transaction.atomic(using=alias):
                yield source
        finally:
            with source.cursor() as cursor:
                cursor.execute("PRAGMA query_only="+("ON" if previous else "OFF"))
    elif source.vendor == "postgresql":
        with transaction.atomic(using=alias):
            with source.cursor() as cursor:
                cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
            yield source
    else:
        raise ValidationError("Unsupported legacy source database engine")


def _snapshot(alias):
    models = {model._meta.db_table: model for model in apps.get_models(include_auto_created=True)
              if not model._meta.proxy and model._meta.managed}
    rows, columns, unknown, omitted = {}, {}, [], {}
    with readonly_source(alias) as source:
        vendor = source.vendor
        for table in tables(source, vendor):
            cursor = source.cursor()
            try:
                model = models.get(table)
                if table == "django_migrations":
                    continue
                cursor.execute("SELECT * FROM "+quote(table))
                names = [item[0] for item in cursor.description]
                values = cursor.fetchall()
            finally:
                cursor.close()
            if model is None:
                if values:
                    unknown.append({"table": table, "rows": len(values)})
                continue
            label = model._meta.label_lower
            if model._meta.app_label == "tenancy" or label in EXCLUDED:
                if values:
                    omitted[label] = len(values)
                continue
            columns[label] = names
            rows[label] = [dict(zip(names, row)) for row in values]
    if any(label.startswith("tenancy.") for label in omitted):
        raise ValidationError("Use native company export for an already managed SaaS source")
    return {"models": {model._meta.label_lower: model for model in models.values()},
            "rows": rows, "columns": columns, "unknown": unknown, "omitted": omitted, "vendor": vendor}


def _select(snapshot, company_id):
    models, rows = snapshot["models"], snapshot["rows"]
    identifier = _key(company_id)
    selected = {label: {} for label in rows}
    indexes = {label: {_key(row.get(models[label]._meta.pk.column)): row for row in values} for label, values in rows.items()}
    company = indexes.get("core.company", {}).get(identifier)
    if company is None:
        raise ValidationError("Company is not present in the selected legacy source")
    has_owner = {"core.company"}
    while True:
        changed = False
        for label, model in models.items():
            if label in has_owner or model._meta.app_label == "tenancy":
                continue
            if any(isinstance(field, ForeignKey) and not _is_actor(model, field)
                   and field.related_model._meta.label_lower in has_owner for field in model._meta.concrete_fields):
                has_owner.add(label); changed = True
        if not changed:
            break
    direct = set()
    for label, values in rows.items():
        model = models[label]
        company_field = next((field for field in model._meta.concrete_fields
                              if isinstance(field, ForeignKey) and field.related_model._meta.label_lower == "core.company"), None)
        if label == "core.company":
            selected[label][identifier] = company
        elif company_field is not None:
            direct.add(label)
            selected[label] = {_key(row[model._meta.pk.column]): row for row in values
                               if _key(row.get(company_field.column)) == identifier}
        elif label in GLOBAL_REFERENCES:
            selected[label] = dict(indexes[label])
    while True:
        changed = False
        for label, values in rows.items():
            if label not in has_owner or label in direct or label == "core.company":
                continue
            model = models[label]
            parents = [field for field in model._meta.concrete_fields if isinstance(field, ForeignKey)
                       and not _is_actor(model, field) and field.related_model._meta.label_lower in has_owner]
            for row in values:
                pk = _key(row[model._meta.pk.column])
                if pk not in selected[label] and any(_key(row.get(field.column)) in selected.get(field.related_model._meta.label_lower, {}) for field in parents):
                    selected[label][pk] = row;changed = True
        # Referenced global catalogues are copied by ID, never an entire
        # unrelated commercial/operator catalogue.
        for label, values in list(selected.items()):
            model = models[label]
            for row in list(values.values()):
                for field in model._meta.concrete_fields:
                    if not isinstance(field, ForeignKey) or row.get(field.column) is None:
                        continue
                    parent = field.related_model._meta.label_lower
                    pk = _key(row[field.column])
                    if parent not in has_owner and parent in selected and pk not in selected[parent] and pk in indexes[parent]:
                        selected[parent][pk] = indexes[parent][pk];changed = True
        if not changed:
            break
    blockers = [{"code": "UNKNOWN_TABLE", **value} for value in snapshot["unknown"]]
    for label, values in selected.items():
        model = models[label]
        for row in values.values():
            for field in model._meta.concrete_fields:
                if not isinstance(field, ForeignKey) or row.get(field.column) is None:
                    continue
                parent = field.related_model._meta.label_lower
                if parent in EXCLUDED:
                    continue
                if _key(row[field.column]) not in selected.get(parent, {}):
                    blockers.append({"code": "CROSS_COMPANY_REFERENCE", "model": label,
                                     "id": _key(row[model._meta.pk.column]), "field": field.name})
    # CDC has scalar references instead of FKs. Retain selected-company pending
    # rows and use its audit evidence to attribute tombstones; never guess.
    outbox = {}
    audit_owners = {(row.get("object_type"), _key(row.get("object_id"))) for row in selected.get("audit.auditevent", {}).values()}
    for row in rows.get("sync.changelog", []):
        payload = row.get("payload") or {}
        if isinstance(payload, str):
            try:payload = json.loads(payload)
            except ValueError:payload = {}
        owner = payload.get("company_id", payload.get("company")) if isinstance(payload, dict) else None
        entity, object_id = row.get("entity"), _key(row.get("object_id"))
        evidence_here = object_id in selected.get(entity, {}) or (entity, object_id) in audit_owners
        if owner is not None and _key(owner) != identifier and evidence_here:
            blockers.append({"code": "CONFLICTING_OUTBOX_OWNER", "entity": entity,
                             "outbox_id": _key(row[models["sync.changelog"]._meta.pk.column])})
            continue
        if ((owner is not None and _key(owner) == identifier) or object_id in selected.get(entity, {})
                or (entity, object_id) in audit_owners):
            outbox[_key(row[models["sync.changelog"]._meta.pk.column])] = row
        elif owner is None and object_id not in indexes.get(entity, {}) and not row.get("synced_at"):
            blockers.append({"code": "UNATTRIBUTED_OUTBOX", "entity": entity,
                             "outbox_id": _key(row[models["sync.changelog"]._meta.pk.column])})
    if "sync.changelog" in selected:
        selected["sync.changelog"] = outbox
    return selected, blockers


def inventory_company(source_alias, company_id):
    snapshot = _snapshot(source_alias)
    selected, blockers = _select(snapshot, company_id)
    users = selected.get("iam.user", {})
    owners = [key for key, row in users.items() if row.get("is_superuser") and row.get("status", "ACTIVE") == "ACTIVE" and not row.get("is_deleted")]
    owner = {"candidate_ids": sorted(owners), "proposed_id": owners[0] if len(owners) == 1 else None,
             "review_required": len(owners) != 1}
    if owner["review_required"]:
        blockers.append({"code": "OWNER_REVIEW", "candidates": len(owners)})
    fingerprint = hashlib.sha256(json_bytes({"columns": snapshot["columns"], "rows": {label: sorted(json_bytes(canonical(row)).hex() for row in values)
        for label, values in snapshot["rows"].items()}})).hexdigest()
    encrypted = sum(1 for label, values in selected.items() for row in values.values()
                    for name, value in row.items() if name.endswith("_enc") and value)
    return {"format": "brainstore-company-inventory/1", "company_id": _key(company_id),
            "source_alias": source_alias, "source_fingerprint": fingerprint,
            "counts": {label: len(values) for label, values in selected.items() if values},
            "owned_ids": {label: sorted(values) for label, values in selected.items() if values},
            "owner": owner, "blockers": blockers, "encrypted_fields": encrypted,
            "excluded_local_authority": snapshot["omitted"], "activation_allowed": False,
            "state": "INVENTORY_ONLY"}



def register_legacy_source(configuration_file):
    """Trusted deployment configuration only; never accepted from a browser URL."""
    import os
    import stat
    from .infrastructure import install_connection
    path = Path(configuration_file)
    if path.is_symlink() or not path.is_file() or (os.name != "nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
        raise ValidationError("Legacy connection configuration must be a private file")
    record = json.loads(path.read_text())
    definition = dict(record["database"])
    if definition.get("ENGINE") == "django.db.backends.sqlite3":
        filename = Path(definition["NAME"]).resolve()
        if not filename.is_file():
            raise ValidationError("Legacy SQLite source must already exist")
        definition["NAME"] = filename.as_uri()+"?mode=ro"
        definition["OPTIONS"] = dict(definition.get("OPTIONS", {}), uri=True)
    elif definition.get("ENGINE") != "django.db.backends.postgresql":
        raise ValidationError("Unsupported legacy source engine")
    alias = "legacy_"+uuid.uuid4().hex
    install_connection(alias, definition)
    return alias, record
