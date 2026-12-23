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
    if (any(label.startswith("tenancy.") for label in omitted)
            or any(label in omitted for label in {"core.companyownership", "core.owneractivationreceipt", "core.ownershiptransferreceipt", "core.supportaccess"})):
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
            non_user_parents = [field for field in parents if field.related_model._meta.label_lower != "iam.user"]
            if non_user_parents:
                parents = non_user_parents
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
    for label in {"audit.auditevent","core.attachment"}:
        for row in selected.get(label,{}).values():
            parent = row.get("object_type")
            identifier_value = _key(row.get("object_id"))
            if (parent in has_owner and identifier_value in indexes.get(parent,{})
                    and identifier_value not in selected.get(parent,{})):
                blockers.append({"code":"CROSS_COMPANY_REFERENCE","model":label,
                                 "id":_key(row[models[label]._meta.pk.column]),"field":"object_id"})
    for label in direct:
        model = models[label]
        owner_field = next(field for field in model._meta.concrete_fields
                           if isinstance(field,ForeignKey) and field.related_model._meta.label_lower == "core.company")
        if owner_field.null:
            for row in rows[label]:
                if row.get(owner_field.column) is None:
                    blockers.append({"code":"UNATTRIBUTED_RECORD","model":label,
                                     "id":_key(row[model._meta.pk.column])})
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


def _inventory_report(snapshot, selected, blockers, source_alias, company_id):
    users = selected.get("iam.user", {})
    owners = [key for key, row in users.items() if row.get("is_superuser") and row.get("status", "ACTIVE") == "ACTIVE" and not row.get("is_deleted")]
    privileged = [key for key,row in users.items() if row.get("is_superuser")]
    owner = {"candidate_ids": sorted(owners), "proposed_id": owners[0] if len(owners) == 1 else None,
             "privileged_account_ids":sorted(privileged),
             "review_required": len(owners) != 1 or len(privileged) != 1}
    if owner["review_required"]:
        blockers.append({"code": "OWNER_REVIEW", "candidates": len(owners)})
    fingerprint = hashlib.sha256(json_bytes({"columns": snapshot["columns"], "rows": {label: sorted(json_bytes(canonical(row)).hex() for row in values.values())
        for label, values in selected.items()}, "blockers": blockers})).hexdigest()
    encrypted = sum(1 for label, values in selected.items() for row in values.values()
                    for name, value in row.items() if name.endswith("_enc") and value)
    return {"format": "brainstore-company-inventory/1", "company_id": _key(company_id),
            "source_alias": source_alias, "source_fingerprint": fingerprint,
            "counts": {label: len(values) for label, values in selected.items() if values},
            "owned_ids": {label: sorted(values) for label, values in selected.items() if values},
            "owner": owner, "blockers": blockers, "encrypted_fields": encrypted,
            "excluded_local_authority": snapshot["omitted"], "activation_allowed": False,
            "state": "INVENTORY_ONLY"}



def inventory_company(source_alias, company_id):
    snapshot = _snapshot(source_alias)
    selected, blockers = _select(snapshot, company_id)
    return _inventory_report(snapshot, selected, blockers, source_alias, company_id)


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
        # A read-only source cannot take the write lock of an immediate transaction.
        definition["OPTIONS"] = dict(definition.get("OPTIONS", {}), uri=True, transaction_mode="DEFERRED")
    elif definition.get("ENGINE") != "django.db.backends.postgresql":
        raise ValidationError("Unsupported legacy source engine")
    alias = "legacy_"+uuid.uuid4().hex
    install_connection(alias, definition)
    return alias, record



def _write_report(path, report):
    import os
    temporary = path.with_name(path.name+"."+uuid.uuid4().hex+".tmp")
    try:
        with os.fdopen(os.open(temporary, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600), "w") as stream:
            json.dump(report, stream, ensure_ascii=False, sort_keys=True, indent=2)
            stream.flush(); os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def _source_file_hash(alias):
    from urllib.parse import urlparse, unquote
    source = connections[alias]
    if source.vendor != "sqlite":
        return None
    name = str(source.settings_dict["NAME"])
    filename = Path(unquote(urlparse(name).path)) if name.startswith("file:") else Path(name)
    return hashlib.sha256(filename.read_bytes()).hexdigest() if filename.is_file() else None


def _source_files(snapshot, selected, root):
    from .storage import private_path
    names = set()
    for label, values in selected.items():
        fields = [field for field in snapshot["models"][label]._meta.concrete_fields if isinstance(field, FileField)]
        for row in values.values():
            names.update(str(row[field.column]) for field in fields if row.get(field.column))
    if names and root is None:
        raise ValidationError("Provide the legacy media directory before copying referenced files")
    result = {}
    for name in sorted(names):
        path = private_path(root, name)
        if not path.is_file():
            raise ValidationError("A referenced legacy file is missing")
        result[name] = {"bytes": path.stat().st_size, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    return result


def _field_value(field, value, source_timezone):
    """Normalize driver types without interpreting UTC storage as company time."""
    from datetime import datetime, timezone as datetime_timezone
    from decimal import Decimal
    from django.db.models import JSONField, BinaryField, DateTimeField
    from django.utils import timezone
    if value is None:
        return None
    if isinstance(field, JSONField):
        return json.loads(value) if isinstance(value, str) else value
    if isinstance(field, BinaryField):
        return bytes(value)
    base = field.target_field if isinstance(field, ForeignKey) else field
    value = base.to_python(value)
    if isinstance(base, DateTimeField) and isinstance(value, datetime) and timezone.is_naive(value) and settings.USE_TZ:
        value = timezone.make_aware(value, source_timezone)
    return value


def _logical_value(field, value, source_timezone, legacy_reader=None):
    from datetime import datetime, time, timedelta, timezone as datetime_timezone
    from decimal import Decimal
    from django.db.models import BinaryField
    value = _field_value(field, value, source_timezone)
    if isinstance(field, BinaryField) and field.name.endswith("_enc") and value:
        from apps.core.crypto import decrypt
        if bytes(value).startswith(b"bsc2:"):
            plain = decrypt(value)
        elif legacy_reader is not None:
            plain = legacy_reader.decrypt(value).decode()
        else:
            raise ValidationError("Provide legitimate legacy field recovery material")
        if not plain:
            raise ValidationError("An encrypted legacy field could not be recovered")
        return {"encrypted_plain_sha256": hashlib.sha256(plain.encode()).hexdigest()}
    if isinstance(value, datetime) and value.tzinfo is not None:
        return {"datetime_utc": value.astimezone(datetime_timezone.utc).isoformat()}
    if isinstance(value, Decimal):
        return {"decimal": str(value.normalize())}
    if isinstance(value, time):
        return {"time": value.isoformat()}
    if isinstance(value, timedelta):
        return {"duration_microseconds": (value.days*86400+value.seconds)*1000000+value.microseconds}
    return canonical(value)


def _row_digest(model, rows, columns, zone, legacy_reader=None):
    fields = {field.column: field for field in model._meta.concrete_fields}
    encoded = []
    for row in rows:
        encoded.append(json_bytes({column: _logical_value(fields[column], row.get(column), zone, legacy_reader)
                                   for column in columns if column in fields}))
    return hashlib.sha256(b"".join(len(row).to_bytes(8,"big")+row for row in sorted(encoded))).hexdigest()


def _copy_rows(snapshot, selected, alias, legacy_reader):
    from django.core.management.color import no_style
    from django.db.models import AutoField, BinaryField, DateTimeField, DateField, CharField
    from django.utils import timezone
    from apps.core.crypto import encrypt
    from . import db
    target = connections[alias]
    source_zone = connections[snapshot["source_alias"]].timezone
    with target.constraint_checks_disabled(), db.atomic():
        present = target.introspection.table_names()
        with target.cursor() as cursor:
            # This is a newly allocated, unpublished database, never a live or
            # source alias. Preserve its current migration ledger.
            for table in reversed(present):
                if table != "django_migrations":
                    cursor.execute("DELETE FROM "+quote(table))
            for label, values in selected.items():
                if not values:
                    continue
                model = snapshot["models"][label]
                fields = list(model._meta.concrete_fields)
                for row in values.values():
                    prepared = []
                    for field in fields:
                        if field.column in row:
                            value = _field_value(field, row[field.column], source_zone)
                        elif getattr(field, "auto_now", False) or getattr(field, "auto_now_add", False):
                            value = timezone.now()
                            if isinstance(field, DateField) and not isinstance(field, DateTimeField):
                                value = value.date()
                        elif field.has_default():
                            value = field.get_default()
                        elif field.null:
                            value = None
                        elif field.empty_strings_allowed:
                            value = ""
                        else:
                            raise ValidationError("A required target field has no verified legacy mapping: "+label+"."+field.name)
                        if isinstance(field, BinaryField) and field.name.endswith("_enc") and value:
                            if bytes(value).startswith(b"bsc2:"):
                                raise ValidationError("Use native export for already scoped company encryption")
                            if legacy_reader is None:
                                raise ValidationError("Provide legitimate legacy field recovery material")
                            value = encrypt(legacy_reader.decrypt(bytes(value)).decode())
                        if isinstance(field, CharField) and field.max_length and value is not None and len(value)>field.max_length:
                            raise ValidationError("A legacy value exceeds its verified target mapping: "+label+"."+field.name)
                        prepared.append(field.get_db_prep_save(value, connection=target))
                    sql = "INSERT INTO "+quote(model._meta.db_table)+" ("+",".join(quote(field.column) for field in fields)+") VALUES ("+",".join(["%s"]*len(fields))+")"
                    cursor.execute(sql, prepared)
            for sql in target.ops.sequence_reset_sql(no_style(), [snapshot["models"][label] for label, rows in selected.items() if rows]):
                cursor.execute(sql)
        target.check_constraints()


def _verify_copy(snapshot, selected, alias, legacy_reader, generated_audit_id=None):
    target = connections[alias]
    source_zone = connections[snapshot["source_alias"]].timezone
    proof = {}
    for label, values in selected.items():
        model = snapshot["models"][label]
        columns = snapshot["columns"][label]
        with target.cursor() as cursor:
            cursor.execute("SELECT "+",".join(quote(column) for column in columns)+" FROM "+quote(model._meta.db_table))
            actual = [dict(zip(columns, row)) for row in cursor.fetchall()]
        if label == "audit.auditevent" and generated_audit_id:
            actual = [row for row in actual if _key(row[model._meta.pk.column]) != _key(generated_audit_id)]
        expected_digest = _row_digest(model, values.values(), columns, source_zone, legacy_reader)
        actual_digest = _row_digest(model, actual, columns, target.timezone, legacy_reader)
        if len(actual) != len(values) or expected_digest != actual_digest:
            raise ValidationError("Source and target evidence differ for "+label)
        proof[label] = {"rows": len(actual), "sha256": actual_digest}
    return proof


def migrate_company(source_alias, company_id, destination, *, source_media_root=None, legacy_field_key=None,
                    dry_run=True, source_quiesced=False, owner_review=None):
    """Prepare a verified unpublished copy; activation is a separate approval."""
    import shutil
    from types import SimpleNamespace
    from cryptography.fernet import Fernet
    from .context import TenantScope, tenant_scope
    from .infrastructure import ensure_company_database, migrate_company_schema
    from .storage import media_root, private_path
    if not dry_run:
        raise ValidationError("Live cutover requires a separately reviewed activation procedure")
    if not getattr(settings, "SAAS_ENABLED", False):
        raise ValidationError("Use the dedicated SaaS environment to prepare an isolated copy")
    destination = Path(destination).resolve()
    if source_media_root is not None and destination.is_relative_to(Path(source_media_root).resolve()):
        raise ValidationError("Migration output cannot be placed inside the legacy media directory")
    before = _source_file_hash(source_alias)
    snapshot = _snapshot(source_alias)
    snapshot["source_alias"] = source_alias
    selected, blockers = _select(snapshot, company_id)
    for label, columns in snapshot["columns"].items():
        if not selected.get(label):
            continue
        known = {field.column for field in snapshot["models"][label]._meta.concrete_fields}
        for column in set(columns)-known:
            blockers.append({"code": "UNKNOWN_COLUMN", "model": label, "column": column})
    report = _inventory_report(snapshot, selected, blockers, source_alias, company_id)
    if owner_review is not None:
        selected,report = _apply_owner_review(snapshot,selected,report,owner_review)
    report["copy_counts"] = {label:len(rows) for label,rows in selected.items() if rows}
    files = _source_files(snapshot, selected, source_media_root)
    report_path = destination/"migration-report.json"
    if destination.exists():
        if not report_path.is_file() or report_path.is_symlink():
            raise FileExistsError("Choose a new isolated migration destination")
        previous = json.loads(report_path.read_bytes())
        if (previous.get("state") != "VERIFIED_AWAITING_APPROVAL" or previous.get("company_id") != report["company_id"]
                or previous.get("source_fingerprint") != report["source_fingerprint"] or previous.get("files") != files
                or previous.get("owner_review_sha256") != report.get("owner_review_sha256")
                or previous.get("source_quiesced") != bool(source_quiesced) or report["blockers"]):
            raise ValidationError("Migration destination differs from the current reviewed source; use a new destination")
        from .infrastructure import install_connection,read_manifest
        target = previous["target"]
        tenant = SimpleNamespace(pk=uuid.UUID(target["tenant_id"]), company_id=uuid.UUID(report["company_id"]),
                                 slug=target["slug"], database_alias=target["database_alias"])
        alias = install_connection(tenant.database_alias,read_manifest(tenant)["connection"])
        reader = Fernet(legacy_field_key.encode() if isinstance(legacy_field_key, str) else legacy_field_key) if legacy_field_key else None
        with tenant_scope(TenantScope(tenant.pk,tenant.slug,alias)):
            from apps.audit.models import AuditEvent
            event = AuditEvent.objects.get(pk=previous["generated_audit_id"])
            if (event.company_id != tenant.company_id or event.function != "migration_prepare"
                    or event.params.get("source_fingerprint") != previous["source_fingerprint"]
                    or _preparation_audit_digest(alias,event.pk) != previous["generated_audit_sha256"]):
                raise ValidationError("Migration preparation audit differs")
            if _verify_copy(snapshot, selected, alias, reader, generated_audit_id=event.pk) != previous["verification"]:
                raise ValidationError("Existing migration destination has changed")
            for name, info in files.items():
                actual = private_path(media_root(), name)
                if not actual.is_file() or hashlib.sha256(actual.read_bytes()).hexdigest() != info["sha256"]:
                    raise ValidationError("Existing migration file differs")
        return dict(previous, reused=True)
    destination.mkdir(parents=True, mode=0o700)
    report.update(files=files, source_read_only=True, source_database_sha256_before=before,
                  source_quiesced=bool(source_quiesced), state="BLOCKED" if report["blockers"] else "PREPARING",
                  requires_final_quiesced_copy=not bool(source_quiesced))
    _write_report(report_path, report)
    if report["blockers"]:
        return report
    try:
        reader = Fernet(legacy_field_key.encode() if isinstance(legacy_field_key, str) else legacy_field_key) if legacy_field_key else None
        if report["encrypted_fields"] and reader is None:
            raise ValidationError("Provide legitimate legacy field recovery material")
        identifier = uuid.uuid4()
        tenant = SimpleNamespace(pk=identifier, company_id=uuid.UUID(report["company_id"]),
            slug="migration-"+identifier.hex[:16], database_alias="tenant_migration_"+identifier.hex)
        report["target"] = {"tenant_id":str(identifier),"slug":tenant.slug,"database_alias":tenant.database_alias}
        _write_report(report_path,report)
        record = ensure_company_database(tenant)
        migrate_company_schema(tenant, record)
        with tenant_scope(TenantScope(tenant.pk,tenant.slug,tenant.database_alias)):
            _copy_rows(snapshot, selected, tenant.database_alias, reader)
            proof = _verify_copy(snapshot, selected, tenant.database_alias, reader)
            for name, info in files.items():
                target = private_path(media_root(),name)
                target.parent.mkdir(parents=True,mode=0o700,exist_ok=True)
                shutil.copyfile(private_path(source_media_root,name),target);target.chmod(0o600)
                if target.stat().st_size != info["bytes"] or hashlib.sha256(target.read_bytes()).hexdigest() != info["sha256"]:
                    raise ValidationError("Legacy file changed during copy")
            from apps.core import context
            from apps.core.models import Company
            from apps.audit.services import emit
            company = Company.objects.get(pk=tenant.company_id)
            with context.acting_as(None,company):
                event = emit("ADMIN","institutions","migration_prepare",company=company,security=True,
                             params={"source_fingerprint":report["source_fingerprint"]},label="Copie isolée de migration vérifiée")
                if event is None:
                    raise ValidationError("Migration audit unavailable")
        # Verification is taken before the extra local preparation audit row;
        # retain its identity separately so idempotent retries can reconcile it.
        report.update(target={"tenant_id":str(identifier),"slug":tenant.slug,"database_alias":tenant.database_alias},
                      verification=proof,generated_audit_id=str(event.pk),
                      generated_audit_sha256=_preparation_audit_digest(tenant.database_alias,event.pk),
                      state="VERIFIED_AWAITING_APPROVAL",reused=False,
                      source_database_sha256_after=_source_file_hash(source_alias))
        if _source_files(snapshot,selected,source_media_root) != files:
            raise ValidationError("Legacy files changed during migration")
        latest = inventory_company(source_alias,company_id)
        report["source_changed_after_snapshot"] = latest["source_fingerprint"] != report["source_fingerprint"]
        if source_quiesced and report["source_changed_after_snapshot"]:
            raise ValidationError("Source company changed despite the quiesced-copy attestation")
        _write_report(report_path,report)
        return report
    except Exception as error:
        report.update(state="FAILED",error_type=type(error).__name__,activation_allowed=False,
                      source_database_sha256_after=_source_file_hash(source_alias))
        _write_report(report_path,report)
        raise



def _preparation_audit_digest(alias, identifier):
    from apps.audit.models import AuditEvent
    connection = connections[alias]
    model = AuditEvent
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM "+quote(model._meta.db_table)+" WHERE "+quote(model._meta.pk.column)+"=%s",
                       [model._meta.pk.get_db_prep_value(model._meta.pk.to_python(identifier),connection=connection)])
        row = cursor.fetchone()
        if row is None:
            raise ValidationError("Migration preparation audit is missing")
        return hashlib.sha256(json_bytes(canonical(row))).hexdigest()



def _apply_owner_review(snapshot, selected, report, decision):
    """Project explicit owner/profile decisions without mutating source rows."""
    from apps.iam.models import User
    allowed = {"format","company_id","source_fingerprint","owner_id","accounts"}
    if (not isinstance(decision,dict) or set(decision)-allowed
            or decision.get("format","brainstore-owner-review/1") != "brainstore-owner-review/1"
            or _key(decision.get("company_id")) != report["company_id"]
            or decision.get("source_fingerprint") != report["source_fingerprint"]):
        raise ValidationError("Owner review must match the exact source company and fingerprint")
    users = selected.get("iam.user",{})
    owner_id = _key(decision.get("owner_id"))
    owner = users.get(owner_id)
    if (owner is None or owner.get("status") != User.ACTIVE or owner.get("is_deleted")
            or not owner.get("password") or str(owner["password"]).startswith("!")):
        raise ValidationError("Select an active local owner with a usable password")
    others = {key for key,row in users.items() if row.get("is_superuser") and key != owner_id}
    accounts = decision.get("accounts")
    if not isinstance(accounts,dict) or set(accounts) != others:
        raise ValidationError("Review status and profiles for every other legacy super administrator")
    profiles = selected.get("iam.profile",{})
    for key,plan in accounts.items():
        if (not isinstance(plan,dict) or set(plan) != {"status","profiles"}
                or plan["status"] not in {User.ACTIVE,User.LOCKED,User.INACTIVE}
                or not isinstance(plan["profiles"],list) or len(plan["profiles"]) != len(set(plan["profiles"]))
                or any(_key(identifier) not in profiles for identifier in plan["profiles"])):
            raise ValidationError("Review profiles must exist in this company and the status must be explicit")
    adjusted = {label:{key:dict(row) for key,row in values.items()} for label,values in selected.items()}
    for key,row in adjusted["iam.user"].items():
        row["is_superuser"] = key == owner_id
        if key in accounts:
            row["status"] = accounts[key]["status"]
    model = snapshot["models"].get("iam.user_profiles")
    if model is None and any(plan["profiles"] for plan in accounts.values()):
        raise ValidationError("Legacy profile membership mapping unavailable")
    if model is not None:
        rows = adjusted.setdefault("iam.user_profiles",{})
        pk_column = model._meta.pk.column
        rows = {key:row for key,row in rows.items() if _key(row.get("user_id")) not in others}
        next_pk = max((int(key) for key in selected.get("iam.user_profiles",{})), default=0)+1
        for user_id,plan in sorted(accounts.items()):
            for profile_id in sorted(plan["profiles"]):
                rows[str(next_pk)] = {pk_column:next_pk,"user_id":user_id,"profile_id":profile_id}
                next_pk += 1
        adjusted["iam.user_profiles"] = rows
    reviewed = dict(report,owner=dict(report["owner"],proposed_id=owner_id,approved_id=owner_id,review_required=False),
                    blockers=[item for item in report["blockers"] if item["code"] != "OWNER_REVIEW"],
                    owner_review_sha256=hashlib.sha256(json_bytes(decision)).hexdigest(),
                    reviewed_accounts={key:{"status":plan["status"],"profiles":sorted(plan["profiles"])} for key,plan in accounts.items()})
    return adjusted,reviewed
