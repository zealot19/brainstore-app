"""JEU DE DONNÉES DE TEST (tests automatisés uniquement) — amorce une base : société, référentiels, catalogue des modules, profils,
utilisateurs, modèles, routines, messagerie et déclencheurs.

Les données reprennent celles de la référence de construction (Transport Express
Cameroun). --demo ajoute contacts, tâches et messages de démonstration.
"""
import json
from datetime import date, datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from apps.core import context
from apps.core.models import Branch, Company, CompanySettings, Currency, ExchangeRate

SEED = Path(__file__).resolve().parent / "demo.json"
FREQ = {"Jamais": "NEVER", "Chaque jour": "DAILY", "Après 1 semaine": "1W", "Après 2 semaines": "2W",
        "Après 3 semaines": "3W", "Après 1 mois": "1M", "Après 2 mois": "2M"}
COUNTRY = {"Cameroun": "CM", "Tchad": "TD", "RCA": "CF", "Gabon": "GA", "Congo": "CG"}
REPL = {"Non": "NONE", "Envoi": "SEND", "Réception": "RECEIVE", "Envoi/Réception": "BOTH"}
PRIO = {"Très basse": 1, "Basse": 2, "Normale": 3, "Haute": 4, "Très haute": 5}
HEADER = """<header class="doc-h">
  <img src="{{entreprise.logo}}" alt="">
  <div>
    <b>{{entreprise.nom}}</b>
    <span>{{entreprise.adresse}} · {{entreprise.telephone}}</span>
    <span>NIU {{entreprise.niu}} · RC {{entreprise.rccm}}</span>
  </div>
</header>"""
FOOTER = "<footer>{{entreprise.nom}} — {{entreprise.siteweb}} · Édité le {{date}} à {{heure}}</footer>"


def aware(s):
    if not s:
        return None
    fmt = "%Y-%m-%d %H:%M" if len(s) > 10 else "%Y-%m-%d"
    return timezone.make_aware(datetime.strptime(s, fmt))


class Command(BaseCommand):
    help = "Amorce la base (société, référentiels, droits, comptes). --demo pour les données de démonstration."

    def add_arguments(self, p):
        p.add_argument("--demo", action="store_true", help="Ajoute contacts, tâches et messages de démonstration")
        p.add_argument("--password", default="Brainstore@2026", help="Mot de passe des comptes créés")
        p.add_argument("--no-backup", action="store_true", help="Ne pas lancer la première sauvegarde")

    def handle(self, *args, **o):
        if Company.objects.exists():
            raise CommandError("La base contient déjà une société : rien à faire (supprimez var/db.sqlite3 pour repartir à zéro).")
        data = json.loads(SEED.read_text(encoding="utf-8"))
        with transaction.atomic():
            company = self.company(data)
            with context.acting_as(None, company):
                self.modules(company, data)
                self.references(company, data)
                profiles = self.profiles(company, data)
                users = self.users(company, data, profiles, o["password"])
                admin = users["admin"]
            with context.acting_as(admin, company):
                self.templates(company, data, users)
                self.routines(company, data)
                self.mail(company, data, users)
                self.triggers(company, data)
                if o["demo"]:
                    self.demo(company, data, users)
        from apps.plateforme.services.modules import ensure_dev_keys
        ensure_dev_keys()
        if not o["no_backup"]:
            from apps.plateforme.services.backups import run_backup
            with context.acting_as(admin, company):
                b = run_backup(company, "ADMIN", origin="MANUAL", user=admin)
            self.stdout.write(f"Première sauvegarde ADMIN : {b.get_status_display()} ({b.size_mb} Mo)")
        self.stdout.write(self.style.SUCCESS(
            f"Base amorcée : {company}. Connexion : admin / {o['password']} (changement non imposé)."))

    # ────────────────────────────────────────────────────────────────────
    def company(self, data):
        p = data["params"]
        c = Company.objects.create(code=p["sigle"])
        CompanySettings.objects.create(
            company=c, name=p["nom"], short_name=p["sigle"], legal_name=p["raisonSociale"], business_activity=p["activite"],
            share_capital=p["capital"], rccm=p["rccm"], niu=p["niu"], local_currency_code=p["deviseLocale"],
            phone=p["telephone"], fax=p["fax"], email=p["email"], website=p["siteWeb"], po_box=p["bp"],
            address=p["adresse"], city=p["ville"], country_code=COUNTRY.get(p["pays"], "CM"),
            lock_after_minutes=p["lockMinutes"], password_min_length=p["pwdMin"], password_expiry_days=p["pwdExpireDays"],
            max_failed_logins=p["maxEchecs"], max_concurrent_sessions=p["sessionMax"], timezone=p["fuseau"],
            replication_server_name=p["replServeur"], replication_url=p["replAdresse"],
            replication_site_code=p["replIdentifiant"], storage_quota_mb=p["espaceTotal"])
        return c

    def modules(self, company, data):
        from apps.plateforme import manifests
        from apps.plateforme.models import InstalledModule
        from apps.plateforme.services.catalogue import sync_catalog
        for m in data["modules"]:
            man = manifests.get(m["code"])
            sync_catalog(man)
            InstalledModule.objects.create(
                company=company, code=m["code"], name=man["name"], semver=m["version"], installed_at=aware(m["install"]),
                upgraded_at=aware(m["maj"]), is_system=bool(m.get("system")),
                licence_expires_on=date.fromisoformat(m["licence"]) if m["licence"] else None,
                backup_data_every=FREQ.get(m["saveData"], "1W"), backup_files_every=FREQ.get(m["saveFiles"], "1M"),
                quota_max_mb=m["quotaMax"], quota_alert_mb=m["quotaAlert"], manifest=man)

    def references(self, company, data):
        for d in data["devises"]:
            cur = Currency.objects.create(company=company, code=d["symbole"], name=d["nom"],
                                          symbol="FCFA" if d["symbole"] == "XAF" else "", is_local=d["locale"] == "Oui")
            ExchangeRate.objects.create(currency=cur, rate=d["taux"])
        for a in data["agences"]:
            Branch.objects.create(company=company, code=a["cigle"], name=a["nom"], country_code=COUNTRY.get(a["pays"], "CM"),
                                  city=a["ville"], phone=a["telephone"], email=a["email"], address=a["adresse"],
                                  status=Branch.ACTIVE if a["statut"] == "Active" else Branch.INACTIVE)

    def profiles(self, company, data):
        from apps.iam.models import Profile
        from apps.iam.services.privileges import save_profile_tree
        from apps.plateforme import manifests
        out = {}
        trees = {}
        for p in data["profils"]:
            prof = Profile.objects.create(company=company, name=p["nom"], description=p["description"],
                                          status=Profile.ACTIVE if p["statut"] == "Actif" else Profile.INACTIVE)
            out[p["nom"]] = prof
            src = p["privileges"]
            tree = {"modules": list(src["modules"]), "functions": {}, "privileges": {}}
            for mod, flabels in src["functions"].items():
                fmap = manifests.function_label_map(mod)
                for fl in flabels:
                    fc = fmap.get(fl)
                    if not fc:
                        continue
                    tree["functions"].setdefault(mod, []).append(fc)
                    pmap = manifests.privilege_label_map(mod, fc)
                    tree["privileges"][f"{mod}/{fc}"] = [pmap[x] for x in src["privileges"].get(f"{mod}/{fl}", []) if x in pmap]
            if p["nom"] == "ADMINISTRATEUR":  # + Carnet d'adresses public
                tree["functions"].setdefault("ADMIN", []).append("contacts")
                tree["privileges"]["ADMIN/contacts"] = ["manage"]
                for f in [x["code"] for x in manifests.get("ADMIN")["functions"]]:
                    if f not in tree["functions"]["ADMIN"]:
                        tree["functions"]["ADMIN"].append(f)
                        tree["privileges"][f"ADMIN/{f}"] = [x["code"] for x in next(
                            y for y in manifests.get("ADMIN")["functions"] if y["code"] == f)["privileges"]]
            trees[prof] = tree
        self._trees = trees
        return out

    def users(self, company, data, profiles, password):
        from apps.iam.models import User
        from apps.iam.services.passwords import set_password
        from apps.iam.services.privileges import save_profile_tree
        branches = {b.code: b for b in Branch.objects.filter(company=company)}
        out = {}
        for u in data["users"]:
            user = User.objects.create(
                company=company, title=User.MRS if u["civilite"] == "Mme" else User.MR, last_name=u["nom"],
                first_name=u["prenom"], employee_no=u["matricule"], job_title=u["fonction"],
                birth_date=date.fromisoformat(u["dateNaissance"]), birth_place=u["lieu"], work_email=u["emailPro"],
                work_phone=u["telPro"], is_superuser=u["superAdmin"] == "Oui", username=u["login"],
                default_branch=branches[u["agence"]], preferred_module=u["modulePrefere"],
                failed_logins=u["echecs"],
                status={"Actif": User.ACTIVE, "Verrouillé": User.LOCKED, "Inactif": User.INACTIVE}[u["statut"]],
                lock_reason="Verrouillage automatique après 5 échecs de connexion" if u["statut"] == "Verrouillé" else "")
            set_password(user, password)
            user.profiles.set([profiles[n] for n in u["profils"] if n in profiles])
            user.branches.set([branches[c] for c in u["agences"] if c in branches])
            out[u["login"]] = user
        admin = out["admin"]
        with context.acting_as(admin, company):
            for prof, tree in self._trees.items():
                save_profile_tree(prof, tree, admin)
        from apps.core.models import NumberSequence
        NumberSequence.objects.create(company=company, key="USER", prefix="USE", padding=3, next_value=len(out) + 1)
        return out

    def templates(self, company, data, users):
        from apps.documents.models import DocumentTemplate, DocumentTemplateVersion
        branches = {b.code: b for b in Branch.objects.filter(company=company)}
        head = foot = None
        for i, m in enumerate(data["modeles"]):
            if m["type"] == "ENTETE":
                src = HEADER
            elif m["type"] == "PIED":
                src = FOOTER
            else:
                src = f"<h1>{m['libelle']}</h1>\n<p>Agence : {{{{agence.nom}}}} · Édité le {{{{date}}}} par {{{{utilisateur.nom}}}}</p>\n{{{{contenu}}}}"
            t = DocumentTemplate.objects.create(
                company=company, branch=branches.get(m["agence"]) if m["agence"] else None, module_code=m["module"],
                doc_type=m["type"], label=m["libelle"], params=m["parametres"], width_px=m["largeur"],
                height_px=m["longueur"], source=src,
                header_template=head if m["type"] not in ("ENTETE", "PIED") else None,
                footer_template=foot if m["type"] not in ("ENTETE", "PIED") else None)
            DocumentTemplateVersion.objects.create(template=t, version=1, source=src, params=t.params)
            if m["type"] == "ENTETE":
                head = t
            if m["type"] == "PIED":
                foot = t
            if m["utilisateurs"]:
                t.users.set([users[x] for x in m["utilisateurs"] if x in users])

    def routines(self, company, data):
        from apps.dataio.models import ImportRoutine, ImportRoutineField
        for r in data["routines"]:
            ro = ImportRoutine.objects.create(company=company, module_code=r["module"], label=r["libelle"],
                                              main_table=r["table"], parent_tables=r["parents"], child_tables=r["enfants"],
                                              headers=r["entetes"], defaults=r["defauts"],
                                              last_run_at=aware(r["derniere"]) if r["derniere"] else None)
            for i, f in enumerate(r["champs"]):
                ImportRoutineField.objects.create(routine=ro, position=i, source_column=f["colonne"], target_field=f["champ"])
        # Routines d'import des tables de ce module (utilisables tout de suite)
        for label, table, heads in [("Importer les agences", "core_branch", "Sigle,Nom,Pays,Ville,Telephone,Email,Adresse"),
                                    ("Importer les contacts", "ws_contact", "Portee,Nom,Prenom,EmailPerso,TelPerso,Entreprise,Fonction,EmailPro,TelPro")]:
            ro = ImportRoutine.objects.create(company=company, module_code="ADMIN", label=label, main_table=table, headers=heads)
            fields = {"core_branch": ["code", "name", "country_code", "city", "phone", "email", "address"],
                      "ws_contact": ["scope", "last_name", "first_name", "personal_email", "personal_phone", "company_name",
                                     "job_title", "work_email", "work_phone"]}[table]
            for i, (h, f) in enumerate(zip(heads.split(","), fields)):
                ImportRoutineField.objects.create(routine=ro, position=i, source_column=h, target_field=f"{table}.{f}",
                                                  transform="upper" if f in ("code", "country_code") else "")

    def mail(self, company, data, users):
        from apps.messagerie.models import MailAccount, MailServer
        CERT = {"Certificat valide": "VALID", "Certificat non validé": "UNVERIFIED", "Aucun certificat": "NONE"}
        OUT = {"Serveur SMTP": "SMTP", "Fonction mail": "PHP_MAIL", "Sendmail": "SENDMAIL"}
        srv = {}
        for s in data["serveurs"]:
            srv[s["id"]] = MailServer.objects.create(
                company=company, name=s["designation"], in_protocol=s["protocole"], in_host=s["serveurIn"],
                in_port=s["portIn"], in_certificate=CERT[s["certificat"]], out_kind=OUT[s["typeOut"]],
                out_host=s["serveurOut"], out_port=s["portOut"], out_secure=s["securisee"] == "Activée")
        for a in data["comptes"]:
            MailAccount.objects.create(company=company, user=users.get(a["utilisateur"]), server=srv[a["serveur"]],
                                       email=a["email"], login=a["login"], is_active=a["actif"] == "Oui")
        first = next(iter(srv.values()))
        MailAccount.objects.create(company=company, user=None, server=first, email="no-reply@transport-express.cm",
                                   login="no-reply@transport-express.cm", is_system=True, is_active=False)

    def triggers(self, company, data):
        from apps.audit.models import AuditTrigger
        for d in data["declencheurs"]:
            AuditTrigger.objects.create(company=company, module_code=d["module"], action=d["action"],
                                        functions=d["fonctions"], label=d["libelle"], replication=REPL[d["replication"]],
                                        message_template=d["template"],
                                        status=AuditTrigger.ACTIVE if d["statut"] == "Actif" else AuditTrigger.INACTIVE)

    def demo(self, company, data, users):
        from apps.espace.models import Contact, Task
        from apps.messagerie.models import InternalMessage, InternalRecipient, MailAccount, MailMessage
        admin = users["admin"]
        for c in data["contacts"]:
            Contact.objects.create(company=company, owner=admin, scope="PUBLIC" if c["portee"] == "Publique" else "PRIVATE",
                                   last_name=c["nom"], first_name=c["prenom"], personal_email=c["emailPerso"],
                                   personal_phone=c["telPerso"], company_name=c["entreprise"], job_title=c["fonction"],
                                   work_email=c["emailPro"], work_phone=c["telPro"])
        for t in data["taches"]:
            Task.objects.create(company=company, user=admin, title=t["titre"], priority=PRIO[t["priorite"]],
                                due_date=date.fromisoformat(t["date"]), due_time=t["heure"], description=t["description"],
                                status="DONE" if t["statut"] == "Validée" else "TODO", is_template=t["predefinie"] == "Oui")
        acc = MailAccount.objects.filter(user=admin).first()
        for m in data["messages"]:
            if m["dossier"] == "Message interne":
                sender = users.get(m["de"], admin)
                im = InternalMessage.objects.create(company=company, sender=sender, subject=m["objet"], body=m["corps"],
                                                    sent_at=aware(m["date"]))
                InternalRecipient.objects.create(message=im, user=admin,
                                                 read_at=timezone.now() if m["lu"] == "Oui" else None)
                continue
            folder = {"Réception": "INBOX", "Envoyés": "SENT", "Brouillons": "DRAFTS"}[m["dossier"]]
            MailMessage.objects.create(account=acc, folder=folder, from_addr=m["de"], to_addrs=m["a"], cc_addrs=m["cc"],
                                       subject=m["objet"], sent_at=aware(m["date"]), seen=m["lu"] == "Oui",
                                       has_attachments=bool(m["pj"]), body=m["corps"],
                                       snippet=m["corps"].replace("\n", " ")[:200])
