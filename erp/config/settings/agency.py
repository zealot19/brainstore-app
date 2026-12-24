"""Private agency settings; never imports development database or vendor secrets."""
import json
import os
import sys
from pathlib import Path
from .base import *  # noqa: F401,F403
from apps.agency.runtime_setup import load_instance

AGENCY_DATA_DIR = Path(os.environ['BRAINSTORE_AGENCY_DATA_DIR'])
AGENCY_INSTANCE = load_instance(AGENCY_DATA_DIR)
AGENCY_MODE = True
AGENCY_INSTALLATION_ID = AGENCY_INSTANCE["installation_id"]
AGENCY_COMPANY_ID = AGENCY_INSTANCE.get("company_id") or ""
AGENCY_COMPANY_SLUG = AGENCY_INSTANCE.get("company_slug") or ""
AGENCY_CACHE_EPOCH = AGENCY_INSTANCE.get("cache_epoch",0)
SAAS_ENABLED = False
DEBUG = False
SECRET_KEY = AGENCY_INSTANCE['django_secret_key']
DATABASES = {'default': AGENCY_INSTANCE['database']}
NODE_ROLE = 'agency'
NODE_ID = AGENCY_INSTANCE['installation_id']
NODE_AGENCY_ID = AGENCY_INSTANCE.get('branch_id') or ''
SYNC_ENABLED = AGENCY_INSTANCE['state'] == 'READY'
# Licence activation uses the existing controlled cloud grant flow. Never copy an
# issuer HMAC secret from the public deployment into an agency installation.
LICENCE_SECRET = AGENCY_INSTANCE['local_licence_validation_secret']
FIELD_ENCRYPTION_KEY = AGENCY_INSTANCE.get('field_encryption_key', '')
BACKUP_ENCRYPTION_KEY = AGENCY_INSTANCE.get('backup_encryption_key', '')
MEDIA_ROOT = AGENCY_DATA_DIR / 'media'
BACKUP_ROOT = AGENCY_DATA_DIR / 'backups'
LOG_ROOT = AGENCY_DATA_DIR / 'logs'
TENANT_KEY_ROOT = AGENCY_DATA_DIR / 'company-keys'
TENANT_LOCK_ROOT = AGENCY_DATA_DIR / 'capture-locks'
PUBLISHER_PUBLIC_KEY_FILE = str(AGENCY_DATA_DIR / 'publisher' / 'public.pem')
STATIC_ROOT = Path(getattr(sys, '_MEIPASS', BASE_DIR)) / 'staticfiles'
ROOT_URLCONF = 'config.urls' if SYNC_ENABLED else 'apps.agency.setup_urls'
ALLOWED_HOSTS = AGENCY_INSTANCE.get('allowed_hosts', ['localhost', '127.0.0.1', '[::1]'])
# Branch server: the other computers of the branch open it over the local network.
AGENCY_LAN = bool(AGENCY_INSTANCE.get('lan')) and AGENCY_INSTANCE['state'] == 'READY'
if AGENCY_LAN:
    ALLOWED_HOSTS = ['*']  # narrowed by LanHostMiddleware to this machine's names and private addresses
    MIDDLEWARE = ['apps.agency.lan.LanHostMiddleware', *MIDDLEWARE]  # noqa: F405
    TEMPLATES[0]['OPTIONS']['context_processors'] = [*TEMPLATES[0]['OPTIONS']['context_processors'],  # noqa: F405
                                                     'apps.agency.lan.context']
CSRF_TRUSTED_ORIGINS = AGENCY_INSTANCE.get('csrf_trusted_origins', [])
EMAIL_BACKEND = 'django.core.mail.backends.dummy.EmailBackend'

_credential_file=AGENCY_DATA_DIR / "credential.json"
_credential=json.loads(_credential_file.read_text()) if _credential_file.is_file() else {}
SYNC_TOKEN=_credential.get("credential","")
SYNC_MASTER_URL=AGENCY_INSTANCE.get("company_url") or ""
