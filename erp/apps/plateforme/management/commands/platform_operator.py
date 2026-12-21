"""Deployment-only opt-in; never available through tenant user editors or synchronization."""
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.commands import TenantCommand
from apps.tenancy import db as transaction

from apps.audit.services import emit
from apps.iam.models import User
from apps.plateforme.models import PlatformOperatorGrant


class Command(TenantCommand):
    allow_control = True
    require_control = True

    help = "Accorde ou retire explicitement l'accès local à la console globale des institutions."

    def add_arguments(self, parser):
        parser.add_argument("username")
        actions = parser.add_mutually_exclusive_group(required=True)
        actions.add_argument("--grant", action="store_true")
        actions.add_argument("--revoke", action="store_true")

    @transaction.atomic
    def handle(self, *args, **options):
        if bool(options.get("grant")) == bool(options.get("revoke")):
            raise CommandError("Choisir explicitement --grant ou --revoke.")
        user = User.objects.filter(username=options["username"]).first()
        if user is None:
            raise CommandError("Utilisateur introuvable.")
        if options.get("grant"):
            if not user.is_active:
                raise CommandError("Le compte doit être actif.")
            PlatformOperatorGrant.bind_credentials(user)
        else:
            PlatformOperatorGrant.objects.filter(user=user).delete()
        emit("ADMIN", "operateurs", "grant" if options.get("grant") else "revoke", obj=user,
             company=user.company, security=True, label=f"Habilitation locale opérateur : {user.username}")
        self.stdout.write(self.style.SUCCESS("Habilitation locale mise à jour."))
