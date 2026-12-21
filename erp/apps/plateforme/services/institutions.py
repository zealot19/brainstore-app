"""Local institution provisioning without commercial entitlement activation."""
from django.core.exceptions import PermissionDenied, ValidationError
from apps.tenancy import db as transaction

from apps.audit.services import emit
from apps.core import context
from apps.core.models import Branch, Company, Currency, ExchangeRate, CompanySettingsVersion
from apps.core.services.company import _snapshot
from apps.iam.models import User
from apps.iam.services.passwords import set_password, validate_policy
from apps.plateforme import manifests
from apps.plateforme.models import InstalledModule, InstitutionCommercialProfile
from apps.plateforme.services.catalogue import sync_catalog


def require_operator(user):
    if not user.is_authenticated or not user.is_platform_operator:
        raise PermissionDenied("Console réservée aux opérateurs de plateforme explicitement habilités.")


@transaction.atomic
def save_institution(form, actor):
    require_operator(actor)
    data = form.cleaned_data
    company = form.company
    created = company is None
    if company is not None and company.pk == actor.company_id and not data["is_active"]:
        raise ValidationError("Vous ne pouvez pas désactiver votre propre institution. Utilisez un opérateur rattaché à une autre institution.")
    if created:
        company = Company.objects.create(code=data["code"], is_active=data["is_active"])
    else:
        company = Company.objects.select_for_update().get(pk=company.pk)
        company.is_active = data["is_active"]
        company.save(update_fields=["is_active", "updated_at"])
    with context.acting_as(actor, company):
        identity = form.save(commit=False)
        identity.company = company
        if not created:
            identity.version += 1
        identity.save()
        if not created:
            CompanySettingsVersion.objects.create(settings=identity, user=actor, data=_snapshot(identity))
        InstitutionCommercialProfile.objects.update_or_create(company=company, defaults={"package": data["package"]})
        if created:
            currency = Currency.objects.create(company=company, code=identity.local_currency_code,
                                               name="Franc CFA (BEAC)", is_local=True)
            ExchangeRate.objects.create(currency=currency, rate=1)
            branch = Branch.objects.create(company=company, code="SIEGE", name="Siège social", city=identity.city,
                                           country_code=identity.country_code)
            # ADMIN is the existing system module. No paid module and no licence is issued.
            manifest = manifests.get("ADMIN")
            sync_catalog(manifest)
            InstalledModule.objects.create(company=company, code="ADMIN", name=manifest["name"],
                                           semver=manifest["version"], manifest=manifest, is_system=True)
            admin = User.objects.create(company=company, username=data["admin_username"],
                                        work_email=data["admin_email"], last_name=data["admin_last_name"],
                                        is_superuser=True, default_branch=branch)
            validate_policy(admin, data["admin_password"])
            set_password(admin, data["admin_password"], must_change=True)
            admin.branches.add(branch)
        emit("ADMIN", "institutions", "create" if created else "edit", obj=identity, company=company, user=actor,
             label=f"Institution {'créée' if created else 'modifiée'} : {company.code}",
             params={"commercial_package": str(getattr(data["package"], "pk", ""))})
    return company
