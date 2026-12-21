import time

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand
from apps.tenancy.commands import TenantCommand


class Command(TenantCommand):
    help = "Boucle de synchronisation (agence) : sync_once toutes les SYNC_INTERVAL secondes."

    def handle(self, *args, **opts):
        every = max(15, getattr(settings, "SYNC_INTERVAL", 90))
        while True:
            try:
                call_command("sync_once")
            except Exception as e:  # la boucle ne doit jamais mourir
                self.stderr.write(f"Cycle en échec : {e}")
            time.sleep(every)
