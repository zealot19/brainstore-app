"""Format d'archive .bsk : zip contenant manifest.json + payload.enc + signature.

payload.enc = AES-256-GCM(nonce ‖ texte chiffré) ; signature = HMAC-SHA256 de
manifest.json ‖ payload.enc. Clé : BACKUP_ENCRYPTION_KEY (ou dérivée de SECRET_KEY).
"""
import base64
import hashlib
import hmac
import io
import json
import os
import zipfile

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from django.conf import settings

from apps.core.errors import BusinessError


def _legacy_key():
    raw = getattr(settings, "BACKUP_ENCRYPTION_KEY", "") or ""
    if raw:
        k = base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4))
    else:
        k = hashlib.sha256(("backup-enc:" + settings.SECRET_KEY).encode()).digest()
    return k[:32]


def _key(manifest=None, recovery=None):
    from apps.tenancy.keys import uses_company_keys, company_keyring
    from apps.tenancy.context import current_scope
    if recovery is not None:
        try:
            if (manifest.get("format") != "bsk/2" or recovery["format"] != "brainstore-company-keys/1"
                    or recovery["tenant_id"] != manifest.get("tenant_id")):
                raise ValueError
            key = base64.urlsafe_b64decode(recovery["keys"][manifest["company_key_version"]]["backup"])
            if len(key) != 32:
                raise ValueError
            return key
        except (ValueError, KeyError, TypeError):
            raise BusinessError("BACKUP_CORRUPT", detail="fichier de récupération incompatible") from None
    if manifest is not None and manifest.get("format") == "bsk/1":
        return _legacy_key()
    if manifest is not None and manifest.get("format") != "bsk/2":
        raise BusinessError("BACKUP_CORRUPT", detail="format inconnu")
    if uses_company_keys():
        if manifest is not None and manifest.get("tenant_id") != str(current_scope().tenant_id):
            raise BusinessError("BACKUP_CORRUPT", detail="archive d'une autre entreprise")
        record = company_keyring(create=manifest is None)
        key_version = record["active"] if manifest is None else manifest.get("company_key_version")
        try:
            return base64.urlsafe_b64decode(record["keys"][key_version]["backup"])
        except (ValueError, KeyError, TypeError):
            raise BusinessError("BACKUP_CORRUPT", detail="clé de récupération indisponible") from None
    if manifest is not None:
        raise BusinessError("BACKUP_CORRUPT", detail="contexte d'entreprise requis")
    return _legacy_key()


def key_id():
    return hashlib.sha256(_key()).hexdigest()[:8]


def pack(manifest: dict, payload: bytes) -> bytes:
    from apps.tenancy.keys import uses_company_keys, company_keyring
    company = uses_company_keys()
    key = _key()
    nonce = os.urandom(12)
    enc = nonce + AESGCM(key).encrypt(nonce, payload, None)
    manifest = dict(manifest, checksum_sha256=hashlib.sha256(enc).hexdigest(),
                    key_id=hashlib.sha256(key).hexdigest()[:8], format="bsk/2" if company else "bsk/1")
    if company:
        record = company_keyring()
        manifest.update(tenant_id=record["tenant_id"], company_key_version=record["active"])
    mbytes = json.dumps(manifest, ensure_ascii=False, sort_keys=True).encode()
    sig = hmac.new(key, mbytes + enc, hashlib.sha256).hexdigest()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("manifest.json", mbytes)
        z.writestr("payload.enc", enc)
        z.writestr("signature", sig)
    return buf.getvalue()


def unpack(data: bytes, *, recovery=None):
    """Vérifie signature et somme de contrôle ; renvoie (manifest, payload clair)."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            mbytes, enc, sig = z.read("manifest.json"), z.read("payload.enc"), z.read("signature").decode()
        manifest = json.loads(mbytes)
    except Exception:
        raise BusinessError("BACKUP_CORRUPT", detail="ce n'est pas une archive .bsk")
    key = _key(manifest, recovery=recovery)
    if not hmac.compare_digest(sig, hmac.new(key, mbytes + enc, hashlib.sha256).hexdigest()):
        raise BusinessError("BACKUP_CORRUPT", detail="signature invalide (autre instance ou fichier altéré)")
    if hashlib.sha256(enc).hexdigest() != manifest.get("checksum_sha256"):
        raise BusinessError("BACKUP_CORRUPT", detail="somme de contrôle incorrecte")
    try:
        payload = AESGCM(key).decrypt(enc[:12], enc[12:], None)
    except Exception:
        raise BusinessError("BACKUP_CORRUPT", detail="déchiffrement impossible")
    return manifest, payload


def read_manifest(data: bytes):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return json.loads(z.read("manifest.json"))
