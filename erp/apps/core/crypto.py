"""Chiffrement des secrets au repos (colonnes *_enc) — Fernet.

En SaaS, les nouvelles valeurs utilisent la clé privée de leur société. Les
anciennes valeurs restent lisibles avec FIELD_ENCRYPTION_KEY (ou SECRET_KEY
pour les anciennes installations) jusqu’à leur conversion autorisée.
"""
import base64
import hashlib

from cryptography.fernet import Fernet, InvalidToken
from django.conf import settings


def _fernet():
    key = getattr(settings, "FIELD_ENCRYPTION_KEY", "") or ""
    if not key:
        digest = hashlib.sha256(("field-enc:" + settings.SECRET_KEY).encode()).digest()
        key = base64.urlsafe_b64encode(digest).decode()
    return Fernet(key.encode() if isinstance(key, str) else key)


def encrypt(value: str) -> bytes:
    if value in (None, ""):
        return b""
    from apps.tenancy.keys import uses_company_keys, company_keyring
    if uses_company_keys():
        record = company_keyring()
        active = record["active"]
        prefix = f"bsc2:{record['tenant_id']}:{active}:".encode()
        return prefix+Fernet(record["keys"][active]["field"].encode()).encrypt(str(value).encode())
    return _fernet().encrypt(str(value).encode())


def decrypt(token) -> str:
    if not token:
        return ""
    if isinstance(token, memoryview):
        token = token.tobytes()
    token = bytes(token)
    try:
        if token.startswith(b"bsc2:"):
            from apps.tenancy.keys import uses_company_keys, company_keyring
            if not uses_company_keys():
                return ""
            _, identifier, key_id, ciphertext = token.split(b":", 3)
            from apps.tenancy.context import current_scope
            if identifier.decode() != str(current_scope().tenant_id):
                return ""
            record = company_keyring(create=False)
            if identifier.decode() != record["tenant_id"]:
                return ""
            return Fernet(record["keys"][key_id.decode()]["field"].encode()).decrypt(ciphertext).decode()
        return _fernet().decrypt(token).decode()
    except (InvalidToken, ValueError, KeyError, UnicodeError):
        return ""
