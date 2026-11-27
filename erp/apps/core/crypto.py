"""Chiffrement des secrets au repos (colonnes *_enc) — Fernet.

La clé vient de FIELD_ENCRYPTION_KEY ; à défaut elle est dérivée de SECRET_KEY
(acceptable en dev, à fixer explicitement en production pour pouvoir tourner la clé).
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
    return _fernet().encrypt(str(value).encode())


def decrypt(token) -> str:
    if not token:
        return ""
    if isinstance(token, memoryview):
        token = token.tobytes()
    try:
        return _fernet().decrypt(bytes(token)).decode()
    except InvalidToken:
        return ""
