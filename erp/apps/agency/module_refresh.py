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
            except IntegrityError:
                # Name the table only (never row values) so a failing refresh says where it clashed.
                raise ValidationError(f'Module refresh conflict on {label}') from None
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
