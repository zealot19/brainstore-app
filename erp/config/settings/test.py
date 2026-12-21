"""Tests : base en mémoire, hachage rapide."""
from .base import *  # noqa: F401,F403
import tempfile
from pathlib import Path

DATABASES = {
    alias: {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}
    for alias in ("default", "tenant_a", "tenant_b")
}
SAAS_ENABLED = False
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
_TMP = Path(tempfile.mkdtemp(prefix="brainstore-test-"))
MEDIA_ROOT = _TMP / "media"
BACKUP_ROOT = _TMP / "backups"
LOG_ROOT = _TMP / "logs"
TENANT_KEY_ROOT = _TMP / "company-keys"
TENANT_LOCK_ROOT = _TMP / "capture-locks"
PUBLISHER_PUBLIC_KEY_FILE = str(_TMP / "publisher" / "public.pem")
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
ALLOWED_HOSTS = ["*"]

# Existing functional fixtures omit interactive possession proof. MFA security tests explicitly enable enforcement.
REQUIRE_PRIVILEGED_MFA = False
