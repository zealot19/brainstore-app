"""Réglages communs de BrainStore ERP (master et agences).

Le rôle du nœud (master | agency) et la synchronisation se pilotent par
variables d'environnement — un seul code pour tous les nœuds.
"""
import os
import uuid
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent


def env(key, default=None):
    return os.environ.get(key, default)


def env_bool(key, default=False):
    v = os.environ.get(key)
    if v is None:
        return default
    return v.strip().lower() in ("1", "true", "yes", "oui", "on")


def env_int(key, default=0):
    try:
        return int(os.environ.get(key, default))
    except (TypeError, ValueError):
        return default


SECRET_KEY = env("DJANGO_SECRET_KEY", "dev-insecure-change-me")
DEBUG = env_bool("DJANGO_DEBUG", False)
ALLOWED_HOSTS = [h.strip() for h in env("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1").split(",") if h.strip()]
CSRF_TRUSTED_ORIGINS = [o.strip() for o in env("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",") if o.strip()]

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.humanize",
    # Plateforme Administration
    "apps.tenancy",
    "apps.agency",
    "apps.core",
    "apps.iam",
    "apps.plateforme",
    "apps.documents",
    "apps.dataio",
    "apps.messagerie",
    "apps.audit",
    "apps.sync",
    "apps.espace",
    # G-Booking (transport)
    "apps.transport",
    "apps.fleet",
    "apps.trips",
    "apps.ticketing",
    "apps.courier",
    "apps.treasury",
    "apps.sms",
    "apps.stats",
    "apps.hr",
    "apps.payroll",
    "apps.accounting",
    "apps.business",
    "apps.ui",
]

SAAS_ENABLED = env_bool("SAAS_ENABLED", False)
DATABASE_ROUTERS = ["apps.tenancy.router.TenantRouter"]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "apps.tenancy.middleware.TenantMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    # Contexte de requête (utilisateur courant, société, fuseau, id de corrélation)
    "apps.core.middleware.RequestContextMiddleware",
    "apps.tenancy.support_middleware.SupportMiddleware",
    # Sessions applicatives : suivi, fin de session, verrouillage d'écran, mot de passe expiré
    "apps.iam.middleware.SessionSecurityMiddleware",
    "apps.plateforme.middleware.BusinessLicenceMiddleware",
    # Langues : interface selon l'utilisateur, documents imprimés selon la société
    "apps.ui.i18n_middleware.LanguageMiddleware",
    # Modules en maintenance -> 503
    "apps.plateforme.middleware.ModuleMaintenanceMiddleware",
]

CSRF_FAILURE_VIEW = "apps.tenancy.error_pages.csrf_failure"
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.template.context_processors.i18n",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.ui.context_processors.shell",
                "apps.ui.context_processors.languages",
            ],
        },
    },
]

# Base : SQLite sur les agences / en dev, PostgreSQL sur le master (DATABASE_URL-like).
if env("POSTGRES_DB"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": env("POSTGRES_DB"),
            "USER": env("POSTGRES_USER", "postgres"),
            "PASSWORD": env("POSTGRES_PASSWORD", ""),
            "HOST": env("POSTGRES_HOST", "localhost"),
            "PORT": env("POSTGRES_PORT", "5432"),
            "CONN_MAX_AGE": 60,
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "var" / "db.sqlite3",
            "OPTIONS": {"timeout": 20},
        }
    }

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
AUTH_USER_MODEL = "iam.User"
AUTHENTICATION_BACKENDS = ["apps.iam.backends.UsernameOrEmailBackend", "apps.tenancy.support_backend.SupportBackend"]
LOGIN_URL = "iam:login"
LOGIN_REDIRECT_URL = "plateforme:dashboard"

PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]

# Sessions en base : on peut les fermer à distance (admin, max sessions, mot de passe changé)
SESSION_ENGINE = "django.contrib.sessions.backends.db"
SESSION_COOKIE_AGE = 60 * 60 * 12
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"

# Langue & fuseau — projet francophone d'abord ; stockage UTC, affichage Africa/Douala.
LANGUAGE_CODE = "fr"
LANGUAGES = [("fr", "Français"), ("en", "English")]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "Africa/Douala"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "var" / "static"
STORAGES = {
    "default": {"BACKEND": "apps.tenancy.storage.TenantFileSystemStorage"},
    "staticfiles": {"BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage"},
}
MEDIA_URL = "/media/"
MEDIA_ROOT = Path(env("MEDIA_ROOT", str(BASE_DIR / "var" / "media")))
# Sauvegardes (.bsk) : hors MEDIA_ROOT, jamais servies directement.
BACKUP_ROOT = Path(env("BACKUP_ROOT", str(BASE_DIR / "var" / "backups")))
LOG_ROOT = Path(env("LOG_ROOT", str(BASE_DIR / "var" / "logs")))

DATA_UPLOAD_MAX_MEMORY_SIZE = 50 * 1024 * 1024
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024

CACHES = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache", "LOCATION": "brainstore", "KEY_FUNCTION": "apps.tenancy.cache.tenant_cache_key"}}

# E-mails automatiques (activation, réinitialisation) : le compte système de la
# messagerie est utilisé s'il existe ; sinon ce backend Django.
EMAIL_BACKEND = env("EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend")
DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", "no-reply@brainstore.local")

# Chiffrement des secrets (mots de passe e-mail, licences, secret de réplication).
# Clé Fernet (base64 urlsafe 32 octets). Dérivée de SECRET_KEY si absente (dev).
FIELD_ENCRYPTION_KEY = env("FIELD_ENCRYPTION_KEY", "")
# Clé AES-256 des archives de sauvegarde (.bsk). Dérivée de SECRET_KEY si absente.
BACKUP_ENCRYPTION_KEY = env("BACKUP_ENCRYPTION_KEY", "")
# Paths to operator evidence, never credentials. Readiness reports their absence.
RECOVERY_OFFSITE_EVIDENCE = env("RECOVERY_OFFSITE_EVIDENCE", "")
RECOVERY_RESTORE_DRILL_EVIDENCE = env("RECOVERY_RESTORE_DRILL_EVIDENCE", "")
RECOVERY_PITR_EVIDENCE = env("RECOVERY_PITR_EVIDENCE", "")

# Éditeur : clé publique Ed25519 (PEM) qui signe les paquets de modules,
# secret HMAC des codes de licence. En dev, var/publisher/ est généré à la demande.
PUBLISHER_PUBLIC_KEY_FILE = env("PUBLISHER_PUBLIC_KEY_FILE", str(BASE_DIR / "var" / "publisher" / "public.pem"))
LICENCE_SECRET = env("LICENCE_SECRET", "brainstore-dev-licence-secret")

# Capture SQL dans l'Historique (diagnostic) — désactivée par défaut.
AUDIT_CAPTURE_SQL = env_bool("AUDIT_CAPTURE_SQL", False)

# ─── Synchronisation multi-instances (hub-and-spoke) ─────────────────────────
NODE_ROLE = env("NODE_ROLE", "master")            # master | agency
NODE_ID = env("NODE_ID", "") or str(uuid.uuid5(uuid.NAMESPACE_DNS, NODE_ROLE + ".brainstore.local"))
NODE_AGENCY_ID = env("NODE_AGENCY_ID", "")
SYNC_ENABLED = env_bool("SYNC_ENABLED", False)
SYNC_MASTER_URL = env("SYNC_MASTER_URL", "")      # ex. https://master/api/v1
SYNC_TOKEN = env("SYNC_TOKEN", "")
SYNC_INTERVAL = env_int("SYNC_INTERVAL", 90)
SYNC_HEARTBEAT_TTL = env_int("SYNC_HEARTBEAT_TTL", 90)
SYNC_JOB_TIMEOUT = env_int("SYNC_JOB_TIMEOUT", 15)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": env("LOG_LEVEL", "WARNING")},
}

# Enforced by session middleware even for pre-existing privileged sessions.
REQUIRE_PRIVILEGED_MFA = True
