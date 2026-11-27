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


def _key():
    raw = getattr(settings, "BACKUP_ENCRYPTION_KEY", "") or ""
    if raw:
        k = base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4))
    else:
        k = hashlib.sha256(("backup-enc:" + settings.SECRET_KEY).encode()).digest()
    return k[:32]


def key_id():
    return hashlib.sha256(_key()).hexdigest()[:8]


def pack(manifest: dict, payload: bytes) -> bytes:
    nonce = os.urandom(12)
    enc = nonce + AESGCM(_key()).encrypt(nonce, payload, None)
    manifest = dict(manifest, checksum_sha256=hashlib.sha256(enc).hexdigest(), key_id=key_id(), format="bsk/1")
    mbytes = json.dumps(manifest, ensure_ascii=False, sort_keys=True).encode()
    sig = hmac.new(_key(), mbytes + enc, hashlib.sha256).hexdigest()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as z:
        z.writestr("manifest.json", mbytes)
        z.writestr("payload.enc", enc)
        z.writestr("signature", sig)
    return buf.getvalue()


def unpack(data: bytes):
    """Vérifie signature et somme de contrôle ; renvoie (manifest, payload clair)."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            mbytes, enc, sig = z.read("manifest.json"), z.read("payload.enc"), z.read("signature").decode()
        manifest = json.loads(mbytes)
    except Exception:
        raise BusinessError("BACKUP_CORRUPT", detail="ce n'est pas une archive .bsk")
    if not hmac.compare_digest(sig, hmac.new(_key(), mbytes + enc, hashlib.sha256).hexdigest()):
        raise BusinessError("BACKUP_CORRUPT", detail="signature invalide (autre instance ou fichier altéré)")
    if hashlib.sha256(enc).hexdigest() != manifest.get("checksum_sha256"):
        raise BusinessError("BACKUP_CORRUPT", detail="somme de contrôle incorrecte")
    try:
        payload = AESGCM(_key()).decrypt(enc[:12], enc[12:], None)
    except Exception:
        raise BusinessError("BACKUP_CORRUPT", detail="déchiffrement impossible")
    return manifest, payload


def read_manifest(data: bytes):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return json.loads(z.read("manifest.json"))
