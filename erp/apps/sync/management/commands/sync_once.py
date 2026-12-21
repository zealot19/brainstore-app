from django.core.management.base import BaseCommand
from apps.tenancy.commands import TenantCommand

from apps.core.models import Company
from apps.sync import services


class Command(TenantCommand):
    help = "Agence : pousse les changements locaux vers le master puis tire les siens (un cycle)."

    def handle(self, *args, **opts):
        company = Company.objects.filter(is_active=True).first()
        try:
            b = services.push(company)
            self.stdout.write(f"Envoi : {b.ops_ok}/{b.ops_count} ({b.get_status_display()}) {b.error}")
            b = services.pull(company)
            self.stdout.write(f"Réception : {b.ops_ok}/{b.ops_count} ({b.get_status_display()}) {b.error}")
        except services.SyncUnavailable as e:
            self.stderr.write(str(e))
