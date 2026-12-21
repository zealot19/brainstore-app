"""Queue native company capture using an explicitly selected administrator."""
from django.core.management.base import CommandError
from apps.iam.models import User
from apps.tenancy.commands import TenantCommand
from apps.tenancy.context import current_scope
from apps.tenancy.exports import export_company
from apps.tenancy.models import Tenant


class Command(TenantCommand):
    help = "Queue a complete native company export; saas_worker performs it."
    allow_control = True

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)
        parser.add_argument("--request-key")

    def handle(self, **options):
        scope = current_scope()
        if scope is None or not options.get("tenant"):
            raise CommandError("Select a SaaS company with --tenant")
        tenant = Tenant.objects.get(slug=options["tenant"])
        actor = User.objects.get(username=options["username"])
        job = export_company(tenant, actor, request_key=options.get("request_key"))
        self.stdout.write(str(job.pk))
