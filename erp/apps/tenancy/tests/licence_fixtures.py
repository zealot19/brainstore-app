"""Authentic test-issued module licences for licensed SaaS journeys.

Keep negative licensing fixtures empty so the production lock remains exercised.
"""
from datetime import timedelta
from django.utils import timezone


def license_company(company, code="BOOKING"):
    from apps.core.crypto import encrypt
    from apps.plateforme import manifests
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services.licences import issue
    manifest=manifests.get(code)
    key=issue(company.code,code,timezone.localdate()+timedelta(days=30),max_users=30,max_branches=10)
    module,_=InstalledModule.objects.get_or_create(company=company,code=code,
        defaults={"name":manifest["name"],"semver":manifest["version"],"manifest":manifest})
    module.licence_key_enc=encrypt(key)
    module.save(update_fields=["licence_key_enc"])
    return module
