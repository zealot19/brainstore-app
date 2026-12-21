"""Installe le module Equilibra (code livré avec l'application) pour chaque société :
catalogue des droits, module installé, droits du profil ADMINISTRATEUR, plan comptable
SYSCOHADA, journaux, modèles et exercice en cours. Idempotent."""
from django.core.management.base import BaseCommand
from apps.tenancy.commands import TenantCommand
from apps.tenancy import db as transaction

from apps.core import context
from apps.core.models import Company


class Command(TenantCommand):
    allow_saas = False

    help = "Active le module Equilibra sur la base existante."

    def handle(self, *a, **o):
        from apps.iam.models import Profile, User
        from apps.iam.services.privileges import grant_full, profile_tree, save_profile_tree
        from apps.plateforme.models import InstalledModule
        from apps.plateforme.services.catalogue import sync_catalog
        from apps.accounting.manifest import MANIFEST
        from apps.accounting.seeds import seed_company
        sync_catalog(MANIFEST)
        for company in Company.objects.all():
            admin = User.objects.filter(company=company, is_superuser=True).first()
            with transaction.atomic(), context.acting_as(admin, company):
                m, created = InstalledModule.objects.get_or_create(
                    company=company, code="ACCOUNTING",
                    defaults={"name": MANIFEST["name"], "semver": MANIFEST["version"], "manifest": MANIFEST,
                              "quota_max_mb": 1000, "quota_alert_mb": 900})
                if not created:
                    m.name, m.semver, m.manifest, m.status = MANIFEST["name"], MANIFEST["version"], MANIFEST, "ACTIVE"
                    m.save()
                p = Profile.objects.filter(company=company, name="ADMINISTRATEUR").first()
                if p is not None and admin is not None:
                    tree = profile_tree(p)
                    add = grant_full(p, ["ACCOUNTING"])
                    tree["modules"] = sorted(set(tree["modules"]) | {"ACCOUNTING"})
                    tree["functions"].update(add["functions"])
                    tree["privileges"].update(add["privileges"])
                    save_profile_tree(p, tree, admin)
                seed_company(company)
            self.stdout.write(self.style.SUCCESS(f"Equilibra actif pour {company} ({'installé' if created else 'mis à jour'})."))
