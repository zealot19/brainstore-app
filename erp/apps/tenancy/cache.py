"""Namespace shared cache entries by immutable company identity."""
from .context import current_scope, database_alias


def tenant_cache_key(key, key_prefix, version):
    scope = current_scope()
    database_alias()  # In SaaS mode a missing scope must fail closed.
    namespace = f"{scope.tenant_id}:{scope.cache_epoch}" if scope and scope.mode in {"tenant","agency"} else "control"
    return f"{key_prefix}:{version}:{namespace}:{key}"


def invalidate_company_cache(company_id):
    from apps.tenancy import db as transaction
    from .context import TenantScope, tenant_scope, TenantContextError, set_cache_epoch
    from .models import Tenant
    scope = current_scope()
    if scope and scope.mode=="agency":
        from django.conf import settings
        from apps.agency.runtime_setup import load_instance,write_instance
        from apps.core.models import Company
        if str(company_id)!=str(getattr(settings,"AGENCY_COMPANY_ID","")) or not Company.objects.filter(pk=company_id).exists():
            raise TenantContextError("Cache company differs from local installation")
        value=load_instance(settings.AGENCY_DATA_DIR)
        value["cache_epoch"]=max(value.get("cache_epoch",0),scope.cache_epoch)+1
        write_instance(settings.AGENCY_DATA_DIR,value)
        return set_cache_epoch(value["cache_epoch"])
    if scope is None or scope.mode != "tenant":
        raise TenantContextError("Select a company before cache maintenance")
    with tenant_scope(TenantScope.control()), transaction.atomic():
        tenant = Tenant.objects.select_for_update().filter(pk=scope.tenant_id, company_id=company_id,
                                                         database_alias=scope.database).first()
        if tenant is None:
            raise TenantContextError("Cache company differs from selected company")
        tenant.cache_epoch += 1
        tenant.save(update_fields=["cache_epoch", "updated_at"])
    return set_cache_epoch(tenant.cache_epoch)
