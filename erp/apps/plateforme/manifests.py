"""Manifestes des modules : fonctions, privilèges, types de documents, actions
tracées, tables importables… (annexe C). Le catalogue des privilèges est
synchronisé depuis ces manifestes à l'installation / mise à jour.

Seul ADMIN est construit dans ce dépôt ; les manifestes des autres modules
décrivent leur catalogue (repris de l'existant V 2.0.5) pour que les profils
puissent déjà les accorder.
"""
import json
import re
import unicodedata
from pathlib import Path

from apps.core.module_names import MODULE_LABELS

GEN = [("read", "Consulter", True), ("create", "Créer", False), ("edit", "Modifier", False),
       ("delete", "Supprimer", False), ("export", "Exporter", False), ("print", "Imprimer", False)]


def _f(code, label, privs, menu=""):
    return {"code": code, "label": label, "menu": menu,
            "privileges": [{"code": c, "label": l, "is_read": r} for c, l, r in privs]}


ADMIN = {
    "code": "ADMIN", "name": MODULE_LABELS["ADMIN"], "version": "2.0.5", "system": True, "requires": {},
    "functions": [
        _f("parametrage", "Paramétrage", GEN[:3], "Configuration"),
        _f("devises", "Devises", GEN, "Configuration"),
        _f("agences", "Agences", GEN, "Configuration"),
        _f("installations", "Installations locales", [("read", "Consulter", True), ("provision", "Appairer et gérer", False)], "Configuration"),
        _f("modeles", "Modèles de documents", GEN + [("edit_file", "Éditer le fichier", False)], "Configuration"),
        _f("corbeille", "Corbeille", [("read", "Consulter", True), ("restore", "Restaurer", False)], "Sécurité"),
        _f("profils", "Profils", GEN + [("edit_privileges", "Éditer les privilèges", False)], "Sécurité"),
        _f("utilisateurs", "Utilisateurs", GEN + [("reset_password", "Réinitialiser le mot de passe", False),
                                                  ("lock_unlock", "Verrouiller / déverrouiller", False)], "Sécurité"),
        _f("modules", "Modules", [("read", "Consulter", True), ("install", "Installer / mettre à jour", False),
                                  ("licence", "Renouveler la licence", False), ("uninstall", "Désinstaller", False),
                                  ("configure", "Configurer", False)], "Sécurité"),
        _f("sauvegardes", "Sauvegardes", [("read", "Consulter", True), ("create", "Créer", False),
                                          ("import", "Importer", False), ("restore", "Restaurer", False),
                                          ("download", "Télécharger", False), ("delete", "Supprimer", False)], "Sécurité"),
        _f("routines", "Import / Export", GEN + [("import", "Importer", False), ("export_data", "Exporter les données", False)],
           "Sécurité"),
        _f("messagerie", "Messagerie", [("read", "Consulter", True), ("create", "Créer", False), ("edit", "Modifier", False),
                                        ("delete", "Supprimer", False), ("test", "Tester", False)], "Client de messagerie"),
        _f("declencheurs", "Déclencheurs", GEN, "Surveillance"),
        _f("historique", "Historique", [("read", "Consulter", True), ("export", "Exporter", False)], "Surveillance"),
        _f("replication", "Réplication", [("read", "Consulter", True), ("connect", "Connexion", False), ("review", "Réconcilier les conflits", False),
                                          ("push", "Exporter", False), ("pull", "Importer", False)], "Surveillance"),
        _f("maintenance", "Maintenance", [("clear_cache", "Vider le cache", False), ("clear_logs", "Vider les logs", False),
                                          ("clear_drafts", "Vider les brouillons", False)], "Tableau de bord"),
        _f("contacts", "Carnet d'adresses public", [("manage", "Gérer les contacts publics", False)], "Espace personnel"),
    ],
    "document_types": ["ENTETE", "PIED"],
    "audit_actions": {
        "utilisateurs": ["create", "edit", "delete", "login", "lock", "unlock"],
        "sauvegardes": ["create", "restore", "delete"],
        "profils": ["create", "edit", "delete"], "parametrage": ["edit"], "modules": ["update", "attrib"],
    },
    # Applications Django dont les données forment la sauvegarde « Données » du module
    "backup_apps": ["core", "iam", "documents", "dataio", "messagerie", "espace", "plateforme", "audit"],
    "backup_exclude": ["dataio.portabilityarchive", "plateforme.backgroundjob", "plateforme.backup", "plateforme.moduleupdatejob", "iam.usersession", "iam.mfadevice",
                       "iam.loginattempt", "iam.passwordresettoken", "core.notification",
                       "messagerie.mailmessage", "messagerie.mailattachment"],
    "files_prefixes": ["attachments", "company", "avatars", "audit", "documents/print", "imports"],
    "importable_tables": {
        "core_branch": ["code", "name", "country_code", "city", "phone", "email", "address"],
        "core_currency": ["code", "name", "symbol"],
        "ws_contact": ["scope", "last_name", "first_name", "personal_email", "personal_phone", "company_name",
                       "job_title", "work_email", "work_phone"],
        "std_routines": ["module", "libelle", "table", "entetes"],
    },
}

_LABEL_CODES = {"Consulter": "read", "Créer": "create", "Modifier": "edit", "Supprimer": "delete",
                "Exporter": "export", "Imprimer": "print", "Valider": "validate", "Invalider": "invalidate",
                "Rejeter": "reject", "Payer": "pay", "Ouvrir": "open", "Fermer": "close", "Clôturer": "close",
                "Lancer la simulation": "simulate", "Annuler la clôture": "reopen", "Bulletin de paie": "payslip",
                "Annuler": "cancel", "Livrer": "deliver", "Encaisser": "cash_in", "Attribuer": "attrib",
                "Appliquer": "apply", "Solder": "settle", "Désactiver": "deactivate", "Suspendre": "suspend",
                "Arrêter le contrat": "stop", "Lettrer": "reconcile", "Imprimer le ticket": "print_ticket"}


def slug(label):
    s = unicodedata.normalize("NFKD", label).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def privilege_code(label):
    return _LABEL_CODES.get(label) or slug(label)


_OTHER = {
    "ACCOUNTING": (MODULE_LABELS["ACCOUNTING"], "1.0.6", ["JOURNAL", "BALANCE", "GRANDLIVRE"]),
    "HRPAYROLL": (MODULE_LABELS["HRPAYROLL"], "2.0.5", ["BULLETIN", "PAYMENT", "CONTRAT", "ATTESTATION", "ORDREMISSION"]),
    "BUSINESS": (MODULE_LABELS["BUSINESS"], "2.0.5", ["FACTURE", "DEVIS", "BONLIVRAISON", "RECU"]),
    "BOOKING": (MODULE_LABELS["BOOKING"], "2.0.4", ["BUSCOLFISC", "BUSLISTECOLISAGE", "BUSLISTESESSION", "BUSTRATRESOR",
                                       "BUSCTRLVOY", "BUSBAGTCK", "BUSMANIFEST", "BUSRESFISC", "BUSALLTRESOR",
                                       "BUSRESTCK", "BUSANALYSE"]),
}
_AUDIT = {
    "HRPAYROLL": {"payments": ["simulation", "create", "edit", "delete", "valid", "invalid"],
                  "salaires": ["create", "edit", "lock", "unlock"], "deductions": ["create", "edit", "delete"],
                  "attributions": ["attrib", "edit"], "transferts": ["create", "edit", "delete"],
                  "suspensions": ["create", "edit", "delete"], "promotions": ["create", "edit", "delete"],
                  "missions": ["create", "edit", "delete"], "conges": ["create", "edit", "delete"],
                  "contrats": ["create", "edit", "suspend", "stop"]},
    "BOOKING": {"openclose": ["open", "close"], "colis": ["create", "attrib", "update", "deliver"],
                "reservations": ["create", "cancel"]},
    "ACCOUNTING": {"ecritures": ["create", "edit", "valid"]},
    "BUSINESS": {},
}


def _load_other():
    data = json.loads((Path(__file__).parent / "legacy_catalog.json").read_text(encoding="utf-8"))
    out = {}
    for code, (name, version, doc_types) in _OTHER.items():
        fns = []
        for flabel, privs in data["functions"][code].items():
            seen, plist = set(), []
            for pl in privs:
                pc = privilege_code(pl)
                if pc in seen:
                    pc = pc + "_2"
                seen.add(pc)
                plist.append((pc, pl, pc == "read"))
            fns.append(_f(slug(flabel), flabel, plist))
        out[code] = {"code": code, "name": name, "version": version, "system": False,
                     "requires": {"ADMIN": ">=2.0.5"}, "functions": fns, "document_types": doc_types,
                     "audit_actions": _AUDIT.get(code, {}), "backup_apps": [], "backup_exclude": [],
                     "files_prefixes": [], "importable_tables": {}}
    return out


_CACHE = {}


def all_manifests():
    if not _CACHE:
        _CACHE["ADMIN"] = ADMIN
        _CACHE.update(_load_other())
        from apps.transport.manifest import MANIFEST as BOOKING  # module construit dans ce dépôt
        _CACHE["BOOKING"] = BOOKING
        from apps.hr.manifest import MANIFEST as HRPAYROLL
        _CACHE["HRPAYROLL"] = HRPAYROLL
        from apps.accounting.manifest import MANIFEST as ACCOUNTING
        _CACHE["ACCOUNTING"] = ACCOUNTING
        from apps.business.manifest import MANIFEST as BUSINESS
        _CACHE["BUSINESS"] = BUSINESS
    return _CACHE


def get(code):
    return all_manifests().get(code)


def function_label_map(code):
    """libellé de fonction -> code (pour convertir les arbres de droits hérités)."""
    m = get(code) or {}
    return {f["label"]: f["code"] for f in m.get("functions", [])}


def privilege_label_map(code, function_code):
    m = get(code) or {}
    for f in m.get("functions", []):
        if f["code"] == function_code:
            return {p["label"]: p["code"] for p in f["privileges"]}
    return {}
