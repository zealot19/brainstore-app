"""Tâche périodique Transvia (à planifier chaque minute : cron, systemd timer ou --loop) :
démarrage / arrivée automatiques des voyages en mode AUTO, libération des sièges non payés,
purge des verrous de siège expirés, envoi des SMS en file (si un fournisseur est configuré)."""
import time

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone


class Command(BaseCommand):
    help = "Exécute les automatismes Transvia (une fois, ou en boucle avec --loop)."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", help="Company URL name in SaaS mode")
        parser.add_argument("--loop", action="store_true", help="Répéter toutes les --every secondes")
        parser.add_argument("--every", type=int, default=60)

    def handle(self, *a, loop=False, every=60, **o):
        from apps.tenancy.context import current_scope
        selected = o.get("tenant")
        origin = current_scope()
        if origin is not None and origin.mode == "tenant":
            if selected is not None and selected != origin.slug:
                raise CommandError("Selected tenant differs from the active company")
            selected = origin.slug
        while True:
            if getattr(settings, "SAAS_ENABLED", False):
                from apps.tenancy.workers import for_each_tenant
                result = for_each_tenant(lambda tenant: self.tick(), slug=selected, continue_on_error=True)
                if selected is not None and not result:
                    raise CommandError("Unknown or unavailable tenant")
            else:
                self.tick()
            if not loop:
                return
            time.sleep(max(10, every))

    def tick(self):
        from apps.sms.models import SmsAccount, SmsMessage
        from apps.sms.services import dispatch
        from apps.ticketing.models import SeatHold
        from apps.trips.services import run_auto_transitions
        done = run_auto_transitions()
        purged, _ = SeatHold.objects.filter(expires_at__lte=timezone.now()).delete()
        companies = SmsAccount.objects.filter(provider="HTTP").values_list("company_id", flat=True)
        ids = list(SmsMessage.objects.filter(status=SmsMessage.QUEUED, company_id__in=companies).values_list("pk", flat=True)[:500])
        if ids:
            dispatch(ids)
        self.stdout.write(f"{timezone.localtime():%H:%M:%S} · {len(done)} transition(s) · {purged} verrou(s) purgé(s) · "
                          f"{len(ids)} SMS traité(s)")
