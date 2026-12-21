"""Private per-company recovery material using established Fernet/AES keys.

No platform signing, session or database credential is part of this keyring.
Legacy fields are rewrapped with their authorized configured key before export.
"""
import base64
import json
import os
from pathlib import Path
import secrets
import stat
import uuid

from cryptography.fernet import Fernet
from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from .context import current_scope, database_alias, TenantContextError


def uses_company_keys():
    if not getattr(settings, "SAAS_ENABLED", False):
        return False
    database_alias()
    return current_scope().mode == "tenant"


def _identity():
    scope = current_scope()
    if scope is None or scope.mode != "tenant":
        raise TenantContextError("Company recovery keys require an explicit company")
    return scope.tenant_id


def _path():
    identifier = _identity()
    root = getattr(settings, "TENANT_KEY_ROOT", None)
    if root is None:
        configuration = getattr(settings, "TENANT_CONFIG_ROOT", None)
        if not configuration:
            raise ImproperlyConfigured("Configure a private company key directory")
        root = Path(configuration)/"keys"
    root = Path(root).resolve()
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != "nt" and stat.S_IMODE(root.stat().st_mode) & 0o077:
        raise ImproperlyConfigured("Company key directory must be private")
    return root/(identifier.hex+".json")


def company_keyring(*, create=True):
    identifier = _identity()
    path = _path()
    if not path.exists() and create:
        active = uuid.uuid4().hex
        record = {"format": "brainstore-company-keys/1", "tenant_id": str(identifier),
                  "active": active, "keys": {active: {"field": Fernet.generate_key().decode(),
                  "backup": base64.urlsafe_b64encode(secrets.token_bytes(32)).decode()}}}
        temporary = path.with_name(path.name+"."+secrets.token_hex(8)+".tmp")
        try:
            with os.fdopen(os.open(temporary, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600), "w") as stream:
                json.dump(record, stream, sort_keys=True)
                stream.flush(); os.fsync(stream.fileno())
            try:
                os.link(temporary, path)  # Never replace another worker's key.
            except FileExistsError:
                pass
        finally:
            temporary.unlink(missing_ok=True)
    if path.is_symlink() or not path.is_file():
        raise ImproperlyConfigured("Company recovery material is unavailable")
    if os.name != "nt" and stat.S_IMODE(path.stat().st_mode) & 0o077:
        raise ImproperlyConfigured("Company recovery material must be private")
    try:
        record = json.loads(path.read_text())
        if (record["format"] != "brainstore-company-keys/1" or record["tenant_id"] != str(identifier)
                or record["active"] not in record["keys"]):
            raise ValueError("Mismatched company keys")
        for key_id, values in record["keys"].items():
            if uuid.UUID(key_id).hex != key_id:
                raise ValueError("Invalid key identifier")
            Fernet(values["field"].encode())
            if len(base64.urlsafe_b64decode(values["backup"])) != 32:
                raise ValueError("Invalid backup key")
    except (ValueError, KeyError, TypeError):
        raise ImproperlyConfigured("Company recovery material is invalid") from None
    return record


def recovery_material():
    return json.dumps(company_keyring(), sort_keys=True).encode()


def rewrap_legacy_fields():
    """Authorized conversion only; failure rolls back rather than losing a secret."""
    from django.apps import apps
    from django.db.models import BinaryField
    from django.core.exceptions import ValidationError
    from apps.core.crypto import encrypt, decrypt
    from . import db
    _identity()
    if not uses_company_keys():
        raise TenantContextError("Legacy rewrap requires managed company mode")
    company_keyring()
    count = 0
    with db.atomic():
        for model in apps.get_models():
            fields = [f.name for f in model._meta.concrete_fields
                      if isinstance(f, BinaryField) and f.name.endswith("_enc")]
            if model._meta.app_label == "tenancy" or not fields:
                continue
            for obj in model._base_manager.all().iterator(chunk_size=200):
                changed = {}
                for field in fields:
                    value = bytes(getattr(obj, field) or b"")
                    if not value:
                        continue
                    plain = decrypt(value)
                    if not plain:
                        raise ValidationError("Configured recovery key cannot read an encrypted company field")
                    if not value.startswith(b"bsc2:"):
                        changed[field] = encrypt(plain)
                if changed:
                    model._base_manager.filter(pk=obj.pk).update(**changed)
                    count += len(changed)
    return count
