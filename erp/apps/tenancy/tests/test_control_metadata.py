"""Control records never follow a company's active database selection."""
import uuid

import pytest
from django.test import override_settings

from apps.tenancy.context import TenantScope, tenant_scope


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_tenant_registry_is_central_and_contains_no_cross_database_fk():
    from apps.tenancy.models import Tenant
    scope = TenantScope(uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"), "amour-mezam", "tenant_a")
    with override_settings(SAAS_ENABLED=True), tenant_scope(scope):
        tenant = Tenant.objects.create(id=scope.tenant_id, slug=scope.slug, database_alias=scope.database,
                                       company_id=uuid.uuid4(), name="Amour Mezam")
        tenant.refresh_from_db()
        assert tenant._state.db == "default"
        assert tenant.status == Tenant.Status.PROVISIONING
        assert tenant.country_code == "CM"
        assert not [field for field in Tenant._meta.fields if field.is_relation]
