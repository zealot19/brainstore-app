"""Activation of product modules already shipped with the application."""
from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.utils import timezone

from apps.agency.models import BranchModuleLicence
from apps.core.crypto import decrypt, encrypt
from apps.core.errors import BusinessError
from apps.core.models import Company
from apps.core.module_names import module_label
from apps.plateforme import manifests
from apps.plateforme.models import InstalledModule
from apps.tenancy import db
from . import licences, modules
from .catalogue import sync_catalog
from .entitlements import BUSINESS_MODULES, _live_vendor_info, cloud_module_status


def live_branch_licences(company, branch):
    if branch.company_id != company.pk or branch._state.db != company._state.db:
        raise PermissionDenied
    enabled = InstalledModule.objects.filter(company=company, status=InstalledModule.ACTIVE).values_list('code', flat=True)
    rows = BranchModuleLicence.objects.filter(branch=branch, code__in=enabled)
    return {row.code: info for row in rows if (info := _live_vendor_info(row, company))}


def inherit_company_licences(company, branch):
    """Give an agency branch the company's live module licences it lacks.

    The company key is reused for the branch, as an operator would do on the
    licence page, so the key's agency limit still applies: once reached,
    activate_branch_module refuses and the branch stays without that module.
    A branch licence that is still live is never replaced.
    """
    if getattr(settings, 'AGENCY_MODE', False):
        return []
    live = set(live_branch_licences(company, branch))
    added = []
    for module in InstalledModule.objects.filter(company=company, code__in=BUSINESS_MODULES,
                                                 status=InstalledModule.ACTIVE).exclude(code__in=live):
        if _live_vendor_info(module, company) is None:
            continue
        try:
            activate_branch_module(company, branch, module.code, decrypt(module.licence_key_enc))
        except BusinessError:
            continue
        added.append(module.code)
    return added


def catalogue(company, branch=None):
    if getattr(settings, 'AGENCY_MODE', False):
        from apps.agency.licensing import agency_grant
        grant = agency_grant(company.pk)
        active = set(grant['modules']) if grant else set()
    elif branch is None:
        status = cloud_module_status(company.pk, InstalledModule.objects.filter(company=company))
        active = {code for code, value in status.items() if value == InstalledModule.ACTIVE}
    else:
        active = set(live_branch_licences(company, branch))
    return [{'code': code, 'name': module_label(code, manifests.get(code)['name']),
             'active': code == 'ADMIN' or code in active} for code in ('ADMIN', *BUSINESS_MODULES)]


# Données de référence de chaque module (types système, plan comptable, correspondances…), idempotentes
MODULE_SEEDS = {'BOOKING': 'apps.transport.seeds', 'BUSINESS': 'apps.business.seeds', 'HRPAYROLL': 'apps.hr.seeds',
                'ACCOUNTING': 'apps.accounting.seeds'}


def seed_reference(company, code):
    from importlib import import_module
    if code in MODULE_SEEDS:
        import_module(MODULE_SEEDS[code]).seed_company(company)


def _prepare(company, code, key):
    if getattr(settings, 'AGENCY_MODE', False):
        raise PermissionDenied
    if code not in BUSINESS_MODULES:
        raise BusinessError('LICENCE_INVALID')
    info = licences.decode(key, company.code, code)
    if info['expires_on'] and info['expires_on'] < timezone.localdate():
        raise BusinessError('LICENCE_INVALID')
    Company.objects.select_for_update().get(pk=company.pk, is_active=True)
    manifest = manifests.get(code)
    module, created = InstalledModule.objects.get_or_create(company=company, code=code, defaults={
        'name': module_label(code, manifest['name']), 'semver': manifest['version'], 'manifest': manifest})
    if module.status == InstalledModule.MAINTENANCE:
        raise BusinessError('MODULE_MAINTENANCE')
    if created or module.status == InstalledModule.UNINSTALLED:
        sync_catalog(manifest)
        modules._seed_from_manifest(company, manifest)
        seed_reference(company, code)
        module.status = InstalledModule.ACTIVE
        module.save(update_fields=['status'])
    return module, info


@db.atomic()
def activate_company_module(company, code, key, user=None):
    module, _ = _prepare(company, code, key)
    return modules.renew_licence(module, key, user)


@db.atomic()
def activate_branch_module(company, branch, code, key, user=None):
    if branch.company_id != company.pk or branch._state.db != company._state.db:
        raise PermissionDenied
    module, info = _prepare(company, code, key)
    if info['max_branches']:
        # Company lock in _prepare serializes concurrent allocation of this code.
        other_keys = BranchModuleLicence.objects.filter(branch__company=company, code=code).exclude(
            branch=branch).values_list('licence_key_enc', flat=True)
        if sum(decrypt(value) == key.strip().upper() for value in other_keys) >= info['max_branches']:
            raise BusinessError('LICENCE_BRANCH_LIMIT')
    from apps.audit.services import emit
    BranchModuleLicence.objects.update_or_create(branch=branch, code=code, defaults={
        'licence_key_enc': encrypt(key.strip().upper())})
    if emit('ADMIN','modules','attrib',company=company,obj=module,user=user,security=True,
            label='Activation de module pour une agence',params={'branch_id':str(branch.pk),'module':code}) is None:
        raise BusinessError('COMPANY_OWNER_AUDIT')
    return info
