"""Tests : base en mémoire, hachage rapide."""
from .base import *  # noqa: F401,F403
import tempfile
from pathlib import Path

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
_TMP = Path(tempfile.mkdtemp(prefix="brainstore-test-"))
MEDIA_ROOT = _TMP / "media"
BACKUP_ROOT = _TMP / "backups"
LOG_ROOT = _TMP / "logs"
PUBLISHER_PUBLIC_KEY_FILE = str(_TMP / "publisher" / "public.pem")
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
ALLOWED_HOSTS = ["*"]

# Existing functional fixtures omit interactive possession proof. MFA security tests explicitly enable enforcement.
REQUIRE_PRIVILEGED_MFA = False
