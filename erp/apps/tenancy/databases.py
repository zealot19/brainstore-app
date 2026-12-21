"""Resolve only deployment-managed database aliases, never URL-derived names."""
from django.core.exceptions import ImproperlyConfigured
from django.db import connections
from .context import TenantContextError, TenantScope


def register_database(tenant):
    # Provisioning installs trusted connection definitions before marking READY.
    TenantScope(tenant.pk, tenant.slug, tenant.database_alias)
    if tenant.database_alias not in connections.databases:
        from .infrastructure import install_connection, read_manifest
        try:
            install_connection(tenant.database_alias, read_manifest(tenant)["connection"])
        except (ImproperlyConfigured, OSError):
            raise TenantContextError("Company connection has not been provisioned") from None
    from apps.core.models import Company
    if not Company.objects.using(tenant.database_alias).filter(pk=tenant.company_id, is_active=True).exists():
        raise TenantContextError("Company identity differs from its provisioned database")
    return tenant.database_alias
