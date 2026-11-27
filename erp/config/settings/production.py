"""Master en production (PostgreSQL derrière nginx/HTTPS)."""
from .base import *  # noqa: F401,F403

DEBUG = False
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_HSTS_SECONDS = 31536000
SECURE_CONTENT_TYPE_NOSNIFF = True

if SECRET_KEY.startswith("dev-"):  # noqa: F405
    raise RuntimeError("DJANGO_SECRET_KEY doit être défini en production.")
