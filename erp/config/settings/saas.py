"""Dedicated hosted SaaS settings; private data is separate from application code."""
import base64

from django.core.exceptions import ImproperlyConfigured
from .production import *  # noqa: F401,F403

SAAS_ENABLED = True
if not env("BRAINSTORE_SAAS_DATA"):
    raise ImproperlyConfigured("Set BRAINSTORE_SAAS_DATA to a private persistent data directory")
if len(SECRET_KEY) < 32 or not env("LICENCE_SECRET"):
    raise ImproperlyConfigured("Configure private DJANGO_SECRET_KEY and LICENCE_SECRET values")
# Both keys must be 32 random bytes in URL-safe base64, otherwise encryption
# fails at the first use (MFA enrolment) instead of at start.
for _name in ("FIELD_ENCRYPTION_KEY", "BACKUP_ENCRYPTION_KEY"):
    _raw = env(_name, "")
    try:
        _ok = not _raw or len(base64.urlsafe_b64decode(_raw.encode())) == 32
    except (ValueError, TypeError):
        _ok = False
    if not _ok:
        raise ImproperlyConfigured(
            f"{_name} must be 32 random bytes in URL-safe base64; generate it with: "
            "python3 -c \"import base64,os;print(base64.urlsafe_b64encode(os.urandom(32)).decode())\"")
SAAS_DATA_ROOT = Path(env("BRAINSTORE_SAAS_DATA")).expanduser().resolve()
TENANT_CONFIG_ROOT = SAAS_DATA_ROOT / "connections"
TENANT_DATABASE_ROOT = SAAS_DATA_ROOT / "databases"
MEDIA_ROOT = SAAS_DATA_ROOT / "media"
BACKUP_ROOT = SAAS_DATA_ROOT / "backups"
LOG_ROOT = SAAS_DATA_ROOT / "logs"
SAAS_ALLOW_SQLITE = env_bool("BRAINSTORE_SAAS_SQLITE", False)
# The platform is the master of its offline agencies: without the change log
# they would never receive what is created or edited online.
SYNC_ENABLED = env_bool("SYNC_ENABLED", True)
if SAAS_ALLOW_SQLITE:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": SAAS_DATA_ROOT / "control.sqlite3", "OPTIONS": {"timeout": 20, "transaction_mode": "IMMEDIATE"}}}
else:
    if DATABASES["default"]["ENGINE"] != "django.db.backends.postgresql":
        raise ImproperlyConfigured("Production SaaS requires a dedicated PostgreSQL control database")
    DATABASES["default"]["OPTIONS"] = {"sslmode": env("POSTGRES_SSLMODE", "require")}
# Only the provisioning worker needs these variables. Web workers need their
# control connection and the resulting private per-company manifests.
if env("PROVISION_POSTGRES_USER"):
    TENANT_POSTGRES_PROVISIONING = {
        "NAME": env("PROVISION_POSTGRES_DB", "postgres"), "USER": env("PROVISION_POSTGRES_USER"),
        "PASSWORD": env("PROVISION_POSTGRES_PASSWORD", ""),
        "HOST": env("PROVISION_POSTGRES_HOST", env("POSTGRES_HOST", "localhost")),
        "PORT": env("PROVISION_POSTGRES_PORT", "5432"),
        "OPTIONS": {"sslmode": env("PROVISION_POSTGRES_SSLMODE", "require")},
    }
if env_bool("BRAINSTORE_LOCAL_HTTP", False):
    if not SAAS_ALLOW_SQLITE:
        raise ImproperlyConfigured("Local HTTP preview requires explicit SQLite local/test mode")
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False
    SECURE_HSTS_SECONDS = 0
    SECURE_PROXY_SSL_HEADER = None
# Hosts without a separate web server for /static/ (Railway): the application
# serves the collected files itself, before tenant resolution.
if env_bool("BRAINSTORE_SERVE_STATIC", False):
    MIDDLEWARE = [MIDDLEWARE[0], "whitenoise.middleware.WhiteNoiseMiddleware", *MIDDLEWARE[1:]]
