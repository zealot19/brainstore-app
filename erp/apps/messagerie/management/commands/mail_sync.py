from django.core.management.base import BaseCommand
from apps.tenancy.commands import TenantCommand

from apps.messagerie.models import MailAccount
from apps.messagerie.services.servers import sync_account


class Command(TenantCommand):
    all_tenants = True

    help = "Synchronise les boîtes IMAP actives (à planifier toutes les 5 minutes)."

    def handle(self, *args, **opts):
        for acc in MailAccount.objects.filter(is_active=True, server__in_protocol="IMAP").select_related("server"):
            try:
                n = sync_account(acc)
                self.stdout.write(f"{acc.email} : {n} nouveau(x) message(s)")
            except Exception as e:
                self.stderr.write(f"{acc.email} : {e}")
