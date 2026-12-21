from django.conf import settings
from django.core.management.base import BaseCommand
from apps.core.models import Company
from apps.plateforme.services.backups import due_backups
from apps.plateforme.services.jobs import enqueue_backup


class Command(BaseCommand):
    help = 'Enqueue due backups in explicit company scopes; active duplicates are reused.'

    def handle(self, *args, **options):
        def schedule(_tenant=None):
            count = 0
            for company in Company.objects.filter(is_active=True):
                for code, kind in due_backups(company):
                    enqueue_backup(company, code, kind, origin='SCHEDULED')
                    count += 1
            return count
        if getattr(settings, "SAAS_ENABLED", False):
            from apps.tenancy.workers import for_each_tenant
            count = sum(value or 0 for value in for_each_tenant(schedule, continue_on_error=True))
        else:
            count = schedule()
        self.stdout.write(f'{count} due backup(s) queued or already active')
