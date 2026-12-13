from config.settings.base import *
from datetime import datetime, timedelta, timezone as dt_timezone
import time
from django.utils import timezone
SIM_ROOT = BASE_DIR / 'var/amour-mezam-week'
DEBUG = True
SECRET_KEY = 'amour-mezam-isolated-week-only'
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': SIM_ROOT / 'db.sqlite3', 'OPTIONS': {'timeout': 30}}}
MEDIA_ROOT = SIM_ROOT / 'media'
BACKUP_ROOT = SIM_ROOT / 'backups'
LOG_ROOT = SIM_ROOT / 'logs'
PUBLISHER_PUBLIC_KEY_FILE = str(SIM_ROOT / 'publisher/public.pem')
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'
SYNC_ENABLED = False
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'testserver']
SESSION_COOKIE_NAME = 'amour_week_session'
CSRF_COOKIE_NAME = 'amour_week_csrf'
def simulation_now():
    clock = SIM_ROOT / 'clock.txt'
    return datetime.fromisoformat(clock.read_text().strip()) + timedelta(seconds=max(0, time.time() - clock.stat().st_mtime))
timezone.now = simulation_now
