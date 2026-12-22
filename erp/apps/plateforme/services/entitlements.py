"""Revalidate issuer licences; installed flags alone are not entitlement."""
from django.utils import timezone
from django.core.exceptions import ImproperlyConfigured
from apps.core.crypto import decrypt
from apps.core.errors import BusinessError
from apps.plateforme.models import InstalledModule
from apps.plateforme.services import licences

BUSINESS_MODULES = ('ACCOUNTING', 'HRPAYROLL', 'BUSINESS', 'BOOKING')


def _live_vendor_info(module,company):
    if module.code not in BUSINESS_MODULES or not module.licence_key_enc:
        return None
    try:
        info=licences.decode(decrypt(module.licence_key_enc),company.code,module.code)
    except (BusinessError,ValueError,OSError,ImproperlyConfigured,KeyError,TypeError):
        return None
    if info['expires_on'] is not None and info['expires_on']<timezone.localdate():
        return None
    return info


def valid_business_licence(company):
    return any(_live_vendor_info(module,company) is not None
               for module in InstalledModule.objects.filter(company=company,code__in=BUSINESS_MODULES,
                                                             status=InstalledModule.ACTIVE))


def cloud_module_status(company_id,modules):
    """SaaS role grants cannot authorize an unsigned/foreign/expired module."""
    from apps.core.models import Company
    company=Company.objects.filter(pk=company_id,is_active=True).first()
    statuses={}
    for module in modules:
        status=InstalledModule.UNINSTALLED
        if company is not None:
            if module.code=='ADMIN' and module.is_system:
                status=module.status
            elif (module.status in (InstalledModule.ACTIVE,InstalledModule.READ_ONLY)
                  and _live_vendor_info(module,company) is not None):
                status=module.status
        statuses[module.code]=status
    return statuses
