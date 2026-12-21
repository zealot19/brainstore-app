"""System workers select a ready company and clear inherited request authority."""
from contextlib import contextmanager
import logging
import zoneinfo

from django.conf import settings
from django.db import connections
from django.utils import timezone, translation

from apps.core import context
from apps.core.models import CompanySettings
from .capture import company_operation
from .context import TenantScope, tenant_scope
from .databases import register_database
from .models import Tenant
from .support import without_support

log = logging.getLogger(__name__)


@contextmanager
def system_context():
    with context.request_context(None), without_support():
        yield


def for_each_tenant(handler, *, slug=None, continue_on_error=False):
    results = []
    with system_context():
        with tenant_scope(TenantScope.control()):
            tenants = Tenant.objects.filter(status=Tenant.Status.READY).order_by("slug")
            if slug is not None:
                tenants = tenants.filter(slug=slug)
            tenants = list(tenants)
        for tenant in tenants:
            alias = None
            try:
                with tenant_scope(TenantScope.control()):
                    alias = register_database(tenant)
                with tenant_scope(TenantScope(tenant.pk, tenant.slug, alias, cache_epoch=tenant.cache_epoch)), company_operation():
                    preferences = CompanySettings.objects.filter(company_id=tenant.company_id).first()
                    try:
                        zone = zoneinfo.ZoneInfo(getattr(preferences, "timezone", "") or settings.TIME_ZONE)
                    except (ValueError, zoneinfo.ZoneInfoNotFoundError):
                        zone = zoneinfo.ZoneInfo(settings.TIME_ZONE)
                    from apps.ui.i18n import norm
                    language = norm(getattr(preferences, "default_language", "fr-FR"))
                    with timezone.override(zone), translation.override(language):
                        results.append(handler(tenant))
            except Exception as error:
                if not continue_on_error:
                    raise
                log.error("Company worker failed for %s (%s)", tenant.pk, type(error).__name__)
                results.append(None)
            finally:
                # Bound persistent workers to one company's idle connection at
                # a time. A nested caller still owns any active transaction.
                if alias is not None:
                    connection = connections[alias]
                    if not connection.in_atomic_block:
                        connection.close()
    return results
