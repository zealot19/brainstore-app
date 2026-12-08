from django.core.management.base import BaseCommand
from apps.core.models import Company
from apps.plateforme.services.backups import due_backups
from apps.plateforme.services.jobs import enqueue_backup


class Command(BaseCommand):
    help = 'Enqueue due backups for active companies; active duplicates are reused.'

    def handle(self, *args, **options):
        count = 0
        for company in Company.objects.filter(is_active=True):
            for code, kind in due_backups(company):
                enqueue_backup(company, code, kind, origin='SCHEDULED')
                count += 1
        self.stdout.write(f'{count} due backup(s) queued or already active')
