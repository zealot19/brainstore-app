"""Company selection for deployment/maintenance commands; legacy mode unchanged."""
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import DatabaseError

from apps.core.models import Company
from .context import current_scope, TenantScope, tenant_scope
from .models import Tenant, PlatformAuthority
from .support import current_support
from .workers import for_each_tenant, system_context


class TenantCommand(BaseCommand):
    all_tenants = False
    allow_control = False
    require_control = False
    allow_saas = True

    def create_parser(self, *args, **kwargs):
        parser = super().create_parser(*args, **kwargs)
        parser.add_argument("--tenant", help="Ready company URL name in SaaS mode")
        if self.allow_control:
            parser.add_argument("--control", action="store_true", help="Explicit SaaS control database operation")
        return parser

    def execute(self, *args, **options):
        if not getattr(settings, "SAAS_ENABLED", False):
            return super().execute(*args, **options)
        if not self.allow_saas:
            raise CommandError("Use the verified module and licence installer for SaaS companies.")
        if current_support() is not None:
            raise CommandError("Read-only support cannot run maintenance commands.")
        origin = current_scope()
        if options.get("control"):
            if not self.allow_control or (origin is not None and origin.mode != "control"):
                raise CommandError("A company operation cannot select the control database.")
            with tenant_scope(TenantScope.control()), system_context():
                try:
                    initialized = PlatformAuthority.objects.filter(pk=1).exists()
                except DatabaseError:
                    initialized = False
                if not initialized:
                    raise CommandError("SaaS control database unavailable or not initialized.")
                return super().execute(*args, **options)
        if self.require_control:
            raise CommandError("Use --control for this platform operation.")
        slug = options.get("tenant")
        if origin is not None and origin.mode == "tenant":
            if slug is not None and slug != origin.slug:
                raise CommandError("Selected tenant differs from the active company.")
            slug = origin.slug
        company_code = options.get("company")
        if slug is None and company_code:
            record = Tenant.objects.filter(company_code__iexact=str(company_code), status=Tenant.Status.READY).first()
            if record is None:
                raise CommandError("Unknown or unavailable company code.")
            slug = record.slug
        if slug is None and not self.all_tenants:
            raise CommandError("Select a company with --tenant or --company.")

        def run(tenant):
            selected = dict(options)
            if "company" in selected:
                code = tenant.company_code or Company.objects.get(pk=tenant.company_id).code
                if company_code and str(company_code).casefold() != code.casefold():
                    raise CommandError("Company code does not match the selected tenant.")
                selected["company"] = code
            return super(TenantCommand, self).execute(*args, **selected)

        if slug is not None:
            results = for_each_tenant(run, slug=slug)
            if not results:
                raise CommandError("Unknown or unavailable tenant.")
            return results[0]
        def scheduled(tenant):
            run(tenant)
            return True
        results = for_each_tenant(scheduled, continue_on_error=True)
        if any(result is None for result in results):
            raise CommandError("Some company commands failed; inspect the worker diagnostics.")
