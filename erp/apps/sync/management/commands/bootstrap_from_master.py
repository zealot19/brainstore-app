from django.core.management.base import BaseCommand

from apps.sync import services


class Command(BaseCommand):
    help = "Amorce une agence neuve depuis l'instantané complet du master, puis fixe le curseur."

    def handle(self, *args, **opts):
        try:
            n = services.bootstrap()
        except services.SyncUnavailable as e:
            self.stderr.write(str(e))
            return
        self.stdout.write(f"Bootstrap terminé : {n} enregistrement(s) appliqués.")
