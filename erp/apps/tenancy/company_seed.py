"""Idempotent initial company data; no demo staff, balances or transactions."""
from django.core.exceptions import ValidationError

from apps.core import context
from apps.core.models import Branch, Company, CompanyOwnership, CompanySettings, Currency, ExchangeRate
from apps.core.services.numbering import next_number
from apps.iam.models import Profile, User
from apps.iam.services.privileges import grant_full, save_profile_tree
from apps.plateforme import manifests
from apps.plateforme.models import InstalledModule
from apps.plateforme.services.catalogue import sync_catalog
from apps.tenancy import db as transaction

from .context import TenantScope, tenant_scope
from .countries import apply_country


def seed_company(tenant, data, job_id):
    with tenant_scope(TenantScope(tenant.pk, tenant.slug, tenant.database_alias)), transaction.atomic():
        existing = list(Company.objects.values_list("pk", flat=True)[:2])
        if existing and existing != [tenant.company_id]:
            raise ValidationError("Company database identity mismatch")
        company, _ = Company.objects.get_or_create(pk=tenant.company_id, defaults={"code": data["code"]})
        with context.acting_as(None, company):
            identity, _ = CompanySettings.objects.get_or_create(company=company, defaults={
                "name": data["name"], "legal_name": data["name"], "short_name": data["code"], "city": data["city"],
            })
            identity = apply_country(company, data["country"], initial=True)
            identity.default_language = data["language"]
            identity.save(update_fields=["default_language"])
            currency = Currency.objects.get(company=company, code=identity.local_currency_code)
            if not ExchangeRate.objects.filter(currency=currency).exists():
                ExchangeRate.objects.create(currency=currency, rate=1)
            branch, _ = Branch.objects.get_or_create(company=company, code="SIEGE", defaults={
                "name": "Siège social", "city": data["city"], "country_code": data["country"],
            })
            manifest = manifests.get("ADMIN")
            sync_catalog(manifest)
            InstalledModule.objects.get_or_create(company=company, code="ADMIN", defaults={
                "name": manifest["name"], "semver": manifest["version"], "manifest": manifest, "is_system": True,
            })
            profile, _ = Profile.objects.get_or_create(company=company, name="ADMINISTRATEUR")
            owner = User.objects.filter(pk=tenant.owner_id).first()
            if owner is None:
                owner = User(id=tenant.owner_id, company=company, username=data["admin_username"],
                             work_email=data["admin_email"], last_name=data["admin_last_name"],
                             employee_no=next_number(company, "USER"), default_branch=branch,
                             language=data["language"], status=User.INACTIVE, is_superuser=True,
                             must_change_password=False)
                owner.set_unusable_password()
                owner.save()
            if owner.company_id != company.pk:
                raise ValidationError("Company owner identity mismatch")
            ownership, _ = CompanyOwnership.objects.get_or_create(company=company, defaults={"owner": owner})
            if ownership.owner_id != owner.pk:
                raise ValidationError("Company owner differs from provisioning record")
            owner.profiles.add(profile)
            owner.branches.add(branch)
            save_profile_tree(profile, grant_full(profile, ["ADMIN"]), owner)
            _references(company)
            from apps.audit.services import emit
            emit("ADMIN", "parametrage", "initialize", company=company,
                 params={"provisioning_job_id": str(job_id)}, label="Entreprise initialisée")
            return identity.country_profile_version


def _references(company):
    from apps.core.management.commands.init_erp import HEADER, FOOTER, ROUTINES
    from apps.documents.models import DocumentTemplate, DocumentTemplateVersion
    from apps.dataio.models import ImportRoutine, ImportRoutineField
    for doc_type, label, height, source in [("ENTETE", "Entête de page standard", 120, HEADER),
                                          ("PIED", "Pied de page standard", 60, FOOTER)]:
        document, _ = DocumentTemplate.objects.get_or_create(company=company, module_code="ADMIN", doc_type=doc_type,
            label=label, defaults={"width_px": 750, "height_px": height, "source": source})
        DocumentTemplateVersion.objects.get_or_create(template=document, version=1,
            defaults={"source": document.source, "params": document.params})
    for label, table, headers, fields in ROUTINES:
        routine, _ = ImportRoutine.objects.get_or_create(company=company, module_code="ADMIN", label=label,
            defaults={"main_table": table, "headers": ",".join(headers)})
        for position, (header, field) in enumerate(zip(headers, fields)):
            ImportRoutineField.objects.get_or_create(routine=routine, position=position, defaults={
                "source_column": header, "target_field": f"{table}.{field}",
                "transform": "upper" if field in ("code", "country_code") else "",
            })
