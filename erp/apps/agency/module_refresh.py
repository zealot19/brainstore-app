"""Merge a scoped cloud snapshot for newly licensed modules into an active agency."""
import hashlib
import json
import os
import tempfile
from pathlib import Path

from django.apps import apps
from django.core import serializers
from django.core.exceptions import ValidationError
from django.db import IntegrityError, connections

from apps.agency.enrollment import request_bytes, request_json, scoped_file_url
from apps.agency.replication_policy import module_for
from apps.plateforme.services.agency_entitlements import verify_agency_grant
from apps.sync.capture import suspend_capture
from apps.sync.models import ChangeLog
from apps.sync.schema import schema_fingerprint
from apps.tenancy import db
from apps.tenancy.native import json_bytes
from apps.tenancy.storage import media_root, private_path


def _natural_twin(model, obj):
    """A local row holding the same unique key as `obj` under another primary key."""
    manager = model._base_manager
    keys = [(f.attname,) for f in model._meta.concrete_fields if f.unique and not f.primary_key]
    keys += [tuple(model._meta.get_field(n).attname for n in group) for group in model._meta.unique_together]
    keys += [tuple(model._meta.get_field(n).attname for n in c.fields) for c in model._meta.total_unique_constraints]
    for names in keys:
        values = {name: getattr(obj, name) for name in names}
        if any(v is None for v in values.values()):
            continue
        twin = manager.filter(**values).exclude(pk=obj.pk).first()
        if twin is not None:
            return twin
    return None


def _clash_detail(model, obj):
    twin = _natural_twin(model, obj)
    if twin is None:
        return ' (no unique twin)'
    fields = [f.name for f in model._meta.concrete_fields if f.unique and not f.primary_key
              and getattr(twin, f.attname) == getattr(obj, f.attname)]
    flags = ''
    if hasattr(twin, 'is_replica_reference'):
        flags = f' local_ref={twin.is_replica_reference} cloud_ref={obj.is_replica_reference}'
    return f" ({','.join(fields) or 'constraint'}{flags})"


def _adopt_cloud_row(model, label, entry, instance):
    """The cloud re-created a pure link row (e.g. a profile's function) under a new key.

    The local twin is replaced by the cloud row, but only when nothing points at it
    and it carries no local change waiting for upload; otherwise reconciliation stops."""
    twin = _natural_twin(model, entry.object)
    if twin is None or model._meta.related_objects:
        return False
    if ChangeLog.objects.filter(entity=label, object_id=str(twin.pk), synced_at__isnull=True,
                                origin_node=instance['installation_id']).exists():
        raise ValidationError('Upload local changes before module reconciliation')
    with db.atomic():
        model._base_manager.filter(pk=twin.pk).delete()
        entry.save(using='default', save_m2m=False)
    return True


def refresh(instance, credential, pin, added, versions):
    from apps.agency.bootstrap import _permitted_model
    schema = schema_fingerprint()
    options = {'credential': credential, 'schema': schema}
    url = instance['company_url']
    package = request_json(url + 'api/v1/agency/bootstrap/?refresh=modules', **options)
    expected = package.pop('package_sha256', None)
    if (hashlib.sha256(json_bytes(package)).hexdigest() != expected or
            package['format'] != 'brainstore-agency-bootstrap/1' or
            package['company_url'] != url or package['schema'] != schema or
            any(package[k] != instance[k] for k in ('company_id', 'branch_id', 'installation_id'))):
        raise ValidationError('Invalid module snapshot')
    grant = verify_agency_grant(package['licence_grant'], instance['company_id'],
                                instance['branch_id'], instance['installation_id'], pin)
    if package['module_versions'] != versions or set(grant['modules']) != set(versions):
        raise ValidationError('Agency entitlements changed during refresh')

    connection = connections['default']
    with suspend_capture(), db.atomic():
        relations = []
        files = set()
        descriptors = {item['name']: item for item in package['files']}
        for row in package['rows']:
            label = row['model']
            module = module_for(label)
            model = apps.get_model(label)
            if not _permitted_model(model) or module not in {'ADMIN', *versions}:
                raise ValidationError('Unlicensed module refresh row')
            current = model._base_manager.filter(pk=row['pk']).first()
            catalog_row = label == 'plateforme.installedmodule' and row['fields']['code'] in added
            if current is not None and module not in added and not catalog_row:
                continue
            if ChangeLog.objects.filter(entity=label, object_id=row['pk'], synced_at__isnull=True,
                                        origin_node=instance['installation_id']).exists():
                raise ValidationError('Upload local changes before module reconciliation')
            entry, = serializers.deserialize('json', json.dumps([row]), using='default')
            for f in model._meta.concrete_fields:
                from django.db.models import FileField
                if isinstance(f, FileField) and row['fields'].get(f.name):
                    files.add(row['fields'][f.name])
            relations.append((entry.object, dict(entry.m2m_data or {})))
            try:
                with db.atomic():
                    entry.save(using='default', save_m2m=False)
            except IntegrityError as error:
                if not _adopt_cloud_row(model, label, entry, instance):
                    # Schema names only (table, constraint, field), never row values.
                    diag = getattr(getattr(error, '__cause__', None), 'diag', None)
                    where = f" [{getattr(diag, 'table_name', '') or '?'}.{getattr(diag, 'constraint_name', '') or '?'}]" if diag else ''
                    raise ValidationError(f'Module refresh conflict on {label}{_clash_detail(model, entry.object)}{where}') from None
        for obj, fields in relations:
            for name, values in fields.items():
                getattr(obj, name).set(values)
        connection.check_constraints()
        for name in sorted(files):
            item = descriptors[name]
            target = private_path(media_root(), name)
            if target.exists():
                if hashlib.sha256(target.read_bytes()).hexdigest() != item['sha256']:
                    raise ValidationError('Existing local file differs from module snapshot')
                continue
            if not 0 <= item['size'] <= 256*1024*1024:
                raise ValidationError('Oversized module file')
            data = request_bytes(scoped_file_url(url, item), **options, limit=item['size'])
            if len(data) != item['size'] or hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValidationError('Module file checksum mismatch')
            target.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
                path = Path(output.name)
                try:
                    output.write(data)
                    output.flush()
                    os.fsync(output.fileno())
                except BaseException:
                    output.close()
                    path.unlink(missing_ok=True)
                    raise
            try:
                os.link(path, target)
            finally:
                path.unlink(missing_ok=True)
