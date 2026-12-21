"""One scoped sync cycle at a time; release capture/DB resources while idle."""
import time
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.context import current_scope
from apps.tenancy.support import current_support


class Command(BaseCommand):
    help = "Boucle de synchronisation (agence) : sync_once toutes les SYNC_INTERVAL secondes."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", help="Company URL name in SaaS mode")

    def handle(self, *args, **opts):
        selected = opts.get("tenant")
        scope = current_scope()
        if current_support() is not None:
            raise CommandError("Read-only support cannot start synchronization services")
        if getattr(settings, "SAAS_ENABLED", False):
            if scope is not None and scope.mode == "tenant":
                if selected is not None and selected != scope.slug:
                    raise CommandError("Selected tenant differs from the active company")
                selected = scope.slug
            if selected is None:
                raise CommandError("Select a company with --tenant")
        every = max(15, getattr(settings, "SYNC_INTERVAL", 90))
        while True:
            try:
                call_command("sync_once", tenant=selected)
            except Exception as error:
                self.stderr.write(f"Cycle en échec : {type(error).__name__}")
            time.sleep(every)
