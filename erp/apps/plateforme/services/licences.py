"""Codes de licence XXXX-XXXX-XXXX-XXXX (80 bits, base32).

Charge utile signée (HMAC-SHA256 tronqué, secret éditeur LICENCE_SECRET) :
  module (4 bits) · expiration en jours depuis 2020-01-01 (16 bits, 0 = permanente)
  · utilisateurs max (10 bits, 0 = illimité) · agences max (8 bits, 0 = illimité)
  · étiquette HMAC (42 bits) liée au code société.
"""
import base64
import hashlib
import hmac
import re
from datetime import date, timedelta

from django.conf import settings

from apps.core.errors import BusinessError

MODULE_IDS = {"ADMIN": 0, "ACCOUNTING": 1, "HRPAYROLL": 2, "BUSINESS": 3, "BOOKING": 4}
EPOCH = date(2020, 1, 1)
FORMAT = re.compile(r"^[A-Z0-9]{4}(-[A-Z0-9]{4}){3}$")


def _tag(company_code, payload38):
    msg = f"{company_code}|{payload38}".encode()
    d = hmac.new(settings.LICENCE_SECRET.encode(), msg, hashlib.sha256).digest()
    return int.from_bytes(d[:6], "big") >> 6  # 42 bits


def issue(company_code, module_code, expires_on=None, max_users=0, max_branches=0):
    mid = MODULE_IDS[module_code]
    days = (expires_on - EPOCH).days if expires_on else 0
    if not (0 <= days < 2 ** 16 and 0 <= max_users < 2 ** 10 and 0 <= max_branches < 2 ** 8):
        raise ValueError("Valeurs de licence hors limites")
    payload = (mid << 34) | (days << 18) | (max_users << 8) | max_branches
    value = (payload << 42) | _tag(company_code, payload)
    raw = base64.b32encode(value.to_bytes(10, "big")).decode()  # 16 caractères exactement
    return "-".join(raw[i:i + 4] for i in range(0, 16, 4))


def decode(key, company_code, module_code):
    key = (key or "").strip().upper()
    if not FORMAT.match(key):
        raise BusinessError("LICENCE_INVALID")
    try:
        value = int.from_bytes(base64.b32decode(key.replace("-", "")), "big")
    except Exception:
        raise BusinessError("LICENCE_INVALID")
    payload, tag = value >> 42, value & ((1 << 42) - 1)
    if not hmac.compare_digest(str(tag), str(_tag(company_code, payload))):
        raise BusinessError("LICENCE_MISMATCH")
    mid = (payload >> 34) & 0xF
    if mid != MODULE_IDS.get(module_code, -1):
        raise BusinessError("LICENCE_MISMATCH")
    days = (payload >> 18) & 0xFFFF
    return {
        "module": module_code,
        "expires_on": EPOCH + timedelta(days=days) if days else None,
        "max_users": ((payload >> 8) & 0x3FF) or None,
        "max_branches": (payload & 0xFF) or None,
    }
