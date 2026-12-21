"""Separate physical databases; tests explicitly enable SaaS during operations."""
from .test import *  # noqa: F401,F403
DATABASES = {
    alias: {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}
    for alias in ("default", "tenant_a", "tenant_b")
}
DATABASE_ROUTERS = ["apps.tenancy.router.TenantRouter"]
SAAS_ENABLED = False
