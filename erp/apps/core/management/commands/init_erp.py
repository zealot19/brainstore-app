"""Initialise une base neuve avec le strict nécessaire (aucune donnée fictive).

Crée : la société (identité à compléter dans Configuration › Paramétrage), la
devise locale, l'agence siège, le module Administration et son catalogue de
droits, le profil ADMINISTRATEUR, le premier super administrateur, les modèles
d'en-tête / pied de page par défaut et les routines d'import des tables du module.
"""
import getpass
import secrets
import string

from django.core.management.base import BaseCommand, CommandError
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.core import context
from apps.core.models import Branch, Company, CompanySettings, Currency, ExchangeRate

HEADER = """<header class="doc-h">
  <img src="{{entreprise.logo}}" alt="">
  <div>
    <b>{{entreprise.nom}}</b>
    <span>{{entreprise.adresse}} · {{entreprise.telephone}}</span>
    <span>NIU {{entreprise.niu}} · RC {{entreprise.rccm}}</span>
  </div>
</header>"""
FOOTER = "<footer>{{entreprise.nom}} — {{entreprise.siteweb}} · Édité le {{date}} à {{heure}}</footer>"
ROUTINES = [
    ("Importer les agences", "core_branch", ["Sigle", "Nom", "Pays", "Ville", "Telephone", "Email", "Adresse"],
     ["code", "name", "country_code", "city", "phone", "email", "address"]),
    ("Importer les contacts", "ws_contact",
     ["Portee", "Nom", "Prenom", "EmailPerso", "TelPerso", "Entreprise", "Fonction", "EmailPro", "TelPro"],
     ["scope", "last_name", "first_name", "personal_email", "personal_phone", "company_name", "job_title", "work_email",
      "work_phone"]),
]


def _password():
    alphabet = string.ascii_letters + string.digits
    while True:
        p = "".join(secrets.choice(alphabet) for _ in range(10)) + "#" + secrets.choice(string.digits)
        if any(c.isupper() for c in p) and any(c.islower() for c in p):
            return p


class Command(BaseCommand):
    help = "Initialise une base neuve (société, agence siège, module Administration, premier administrateur)."

    def add_arguments(self, p):
        p.add_argument("--company-code", help="Code court de la société (ex. TEC)")
        p.add_argument("--company-name", help="Nom de la société")
        p.add_argument("--currency", default="XAF", help="Devise locale ISO 4217 (défaut XAF)")
        p.add_argument("--currency-name", default="Franc CFA (BEAC)")
        p.add_argument("--branch-code", default="SIEGE")
        p.add_argument("--branch-name", default="Siège social")
        p.add_argument("--branch-city", help="Ville du siège")
        p.add_argument("--admin-username", default="admin")
        p.add_argument("--admin-email", help="E-mail professionnel de l'administrateur")
        p.add_argument("--admin-lastname", default="ADMINISTRATEUR")
        p.add_argument("--admin-password", help="Mot de passe (sinon généré, à changer à la 1re connexion)")
        p.add_argument("--no-input", action="store_true", help="Ne rien demander (valeurs obligatoires en arguments)")

    def _ask(self, o, key, label, default=None):
        v = o.get(key)
        if v:
            return v
        if o["no_input"]:
            if default is not None:
                return default
            raise CommandError(f"--{key.replace('_', '-')} est requis avec --no-input")
        v = input(f"{label}{f' [{default}]' if default else ''} : ").strip()
        return v or default or self._ask(o, key, label, default)

    def handle(self, *a, **o):
        if Company.objects.exists():
            raise CommandError("La base est déjà initialisée.")
        code = self._ask(o, "company_code", "Code de la société").upper()[:20]
        name = self._ask(o, "company_name", "Nom de la société")
        city = self._ask(o, "branch_city", "Ville du siège")
        email = self._ask(o, "admin_email", "E-mail de l'administrateur")
        pwd = o.get("admin_password")
        generated = not pwd
        if generated and not o["no_input"]:
            pwd = getpass.getpass("Mot de passe de l'administrateur (vide = généré) : ").strip()
            generated = not pwd
        pwd = pwd or _password()

        from apps.audit.services import emit
        from apps.dataio.models import ImportRoutine, ImportRoutineField
        from apps.documents.models import DocumentTemplate, DocumentTemplateVersion
        from apps.iam.models import Profile, User
        from apps.iam.services.passwords import set_password, validate_policy
        from apps.iam.services.privileges import grant_full, save_profile_tree
        from apps.plateforme import manifests
        from apps.plateforme.models import InstalledModule
        from apps.plateforme.services.catalogue import sync_catalog
        from apps.plateforme.services.modules import ensure_dev_keys

        with transaction.atomic():
            company = Company.objects.create(code=code)
            CompanySettings.objects.create(company=company, name=name, short_name=code, legal_name=name, city=city,
                                           local_currency_code=o["currency"].upper())
            with context.acting_as(None, company):
                cur = Currency.objects.create(company=company, code=o["currency"].upper(), name=o["currency_name"],
                                              is_local=True)
                ExchangeRate.objects.create(currency=cur, rate=1)
                siege = Branch.objects.create(company=company, code=o["branch_code"].upper(), name=o["branch_name"],
                                              city=city)
                man = manifests.get("ADMIN")
                sync_catalog(man)
                InstalledModule.objects.create(company=company, code="ADMIN", name=man["name"], semver=man["version"],
                                               is_system=True, manifest=man, quota_max_mb=1000, quota_alert_mb=900)
                prof = Profile.objects.create(company=company, name="ADMINISTRATEUR",
                                              description="Accès complet au module Administration.")
                admin = User(company=company, username=o["admin_username"].lower(), work_email=email,
                             last_name=o["admin_lastname"].upper(), job_title="Administrateur système",
                             is_superuser=True, default_branch=siege)
                admin.set_unusable_password()
                admin.save()
                try:
                    validate_policy(admin, pwd)
                except Exception as e:
                    raise CommandError(str(e))
                set_password(admin, pwd, must_change=generated)
                admin.profiles.set([prof])
                admin.branches.set([siege])
            with context.acting_as(admin, company):
                save_profile_tree(prof, grant_full(prof, ["ADMIN"]), admin)
                head = DocumentTemplate.objects.create(company=company, module_code="ADMIN", doc_type="ENTETE",
                                                       label="Entête de page standard", width_px=750, height_px=120,
                                                       source=HEADER)
                foot = DocumentTemplate.objects.create(company=company, module_code="ADMIN", doc_type="PIED",
                                                       label="Pied de page standard", width_px=750, height_px=60,
                                                       source=FOOTER)
                for t in (head, foot):
                    DocumentTemplateVersion.objects.create(template=t, version=1, source=t.source, params=t.params)
                for label, table, heads, fields in ROUTINES:
                    r = ImportRoutine.objects.create(company=company, module_code="ADMIN", label=label, main_table=table,
                                                     headers=",".join(heads))
                    for i, (h, f) in enumerate(zip(heads, fields)):
                        ImportRoutineField.objects.create(routine=r, position=i, source_column=h,
                                                          target_field=f"{table}.{f}",
                                                          transform="upper" if f in ("code", "country_code") else "")
                emit("ADMIN", "parametrage", "create", obj=company.settings, label="Initialisation de la plateforme",
                     company=company, user=admin)
        ensure_dev_keys()
        self.stdout.write(self.style.SUCCESS(f"Plateforme initialisée : {name} ({code})."))
        self.stdout.write(f"Super administrateur : {admin.username} / {pwd}" +
                          ("  (mot de passe généré : changement imposé à la 1re connexion)" if generated else ""))
        self.stdout.write("Complétez l'identité de la société dans Configuration › Paramétrage.")
