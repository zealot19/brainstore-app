"""Tâche quotidienne G-HR (cron 02:10) : applique au contrat les promotions et transferts validés
dont la date d'effet est arrivée. Les alertes RH sont calculées en direct (tableau de bord)."""
from django.core.management.base import BaseCommand
from apps.tenancy.commands import TenantCommand

from apps.hr.services import apply_scheduled


class Command(TenantCommand):
    all_tenants = True

    help = "Applique les mouvements de carrière et transferts arrivés à leur date d'effet."

    def handle(self, *a, **o):
        n = apply_scheduled()
        self.stdout.write(f"{n} mouvement(s) appliqué(s)")
