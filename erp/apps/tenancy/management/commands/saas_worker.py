"""Durable control worker; web requests only queue company creation."""
import time

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import close_old_connections
from django.db.models import Q
from django.utils import timezone

from apps.core import context
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.models import ProvisioningJob, ExportJob
from apps.tenancy.exports import run_company_export
from apps.tenancy.provisioning import run_provisioning
from apps.tenancy.workers import for_each_tenant


def _run_company_job(_tenant):
    from apps.plateforme.services import jobs
    job = jobs.claim_next()
    if job is None:
        return 0
    jobs.execute(job)
    return 1


class Command(BaseCommand):
    help = "Process company provisioning, exports and each company's background jobs (backups)."

    def add_arguments(self, parser):
        parser.add_argument("--once", action="store_true")
        parser.add_argument("--poll", type=int, default=5)

    def handle(self, *args, **options):
        if not getattr(settings, "SAAS_ENABLED", False):
            raise CommandError("Use dedicated SaaS settings.")
        try:
            while True:
                close_old_connections()
                with tenant_scope(TenantScope.control()), context.acting_as(None, None):
                    jobs = list(ProvisioningJob.objects.filter(
                        Q(status="QUEUED") | Q(status="RUNNING", lease_expires_at__lte=timezone.now())
                    ).order_by("created_at").values_list("pk", flat=True)[:10])
                    for identifier in jobs:
                        result = run_provisioning(identifier)
                        self.stdout.write(f"Provisioning {identifier}: {result.status} ({result.phase})")
                    exports = list(ExportJob.objects.filter(
                        Q(status="QUEUED") | Q(status="RUNNING", lease_expires_at__lte=timezone.now())
                    ).order_by("created_at").values_list("pk", flat=True)[:10])
                    for identifier in exports:
                        result = run_company_export(identifier)
                        self.stdout.write(f"Company export {identifier}: {result.status}")
                # Company queues (backups): one job per company per pass, so a long
                # backup cannot starve provisioning. Claims are compare-and-swap,
                # so a separate run_background_jobs process may also run.
                processed = sum(value or 0 for value in for_each_tenant(_run_company_job, continue_on_error=True))
                if processed:
                    self.stdout.write(f"Company jobs: {processed} processed")
                if options["once"]:
                    break
                time.sleep(max(1, options["poll"]))
        except KeyboardInterrupt:
            self.stdout.write("Provisioning worker stopped.")
        finally:
            close_old_connections()
