"""Manifeste G-HR & Payroll : catalogue des fonctions et privilèges.
Les codes de fonction reprennent ceux de la version 2.0.5 (profils existants conservés)."""
from apps.core.module_names import MODULE_LABELS

from apps.transport.manifest import CRUD, _f, _p

CONF = [("departements", "Départements"), ("postes", "Postes"), ("tresorerie", "Trésorerie"), ("grades", "Grades"),
        ("partenaires", "Partenaires"), ("types_contrat", "Types de contrat"), ("types_depense", "Types de dépense"),
        ("assiettes", "Assiettes de salaire"), ("avantages", "Avantages de salaire"), ("retenues", "Retenues sur salaire"),
        ("permissions", "Permissions"), ("emploi_du_temps", "Emploi du temps"), ("baremes", "Barèmes"),
        ("reglementations", "Réglementations"), ("categories", "Grille salariale")]

MANIFEST = {
    "code": "HRPAYROLL", "name": MODULE_LABELS["HRPAYROLL"], "version": "3.0.0", "system": False,
    "requires": {"ADMIN": ">=2.0.5"},
    "functions": [
        _f("tableau_de_bord", "Tableau de bord", _p(("read", "Consulter")), "Tableau de bord"),
        _f("parametrage", "Paramétrage", _p(("read", "Consulter"), ("edit", "Modifier")), "Configuration"),
    ] + [_f(c, l, CRUD[:4], "Configuration") for c, l in CONF] + [
        _f("personnel", "Personnel", CRUD + _p(("deactivate", "Désactiver")), "Gestion des RH"),
        _f("personnel_employe", "Personnel employé", CRUD + _p(("suspend", "Suspendre / lever"), ("stop", "Arrêter / invalider l'arrêt"),
                                                               ("view_salary", "Voir les salaires")), "Gestion des RH"),
        _f("exterieurs", "Personnel extérieur", CRUD[:4] + _p(("workflow", "Démarrer / terminer")), "Gestion des RH"),
        _f("stagiaires", "Stagiaires", CRUD[:4] + _p(("workflow", "Démarrer / terminer"), ("print", "Attestation")),
           "Gestion des RH"),
        _f("conges", "Congés", CRUD[:4] + _p(("validate", "Valider"), ("reject", "Rejeter"), ("invalidate", "Invalider"),
                                             ("pay", "Payer l'allocation")), "Gestion des RH"),
        _f("absences", "Absences", CRUD[:4] + _p(("validate", "Valider"), ("invalidate", "Invalider")), "Gestion des RH"),
        _f("suspensions", "Suspensions", CRUD[:4] + _p(("lift", "Lever / invalider")), "Gestion des RH"),
        _f("jours_non_ouvrables", "Jours non-ouvrables", CRUD[:4], "Gestion des RH"),
        _f("promotions", "Promotions", CRUD[:4] + _p(("apply", "Valider et appliquer"), ("invalidate", "Invalider"),
                                                     ("cancel", "Annuler")), "Gestion des RH"),
        _f("transferts", "Transferts", CRUD[:4] + _p(("apply", "Valider et appliquer"), ("invalidate", "Invalider"),
                                                     ("cancel", "Annuler")), "Gestion des RH"),
        _f("missions", "Missions", CRUD[:4] + _p(("validate", "Valider / invalider"), ("pay", "Payer les frais"),
                                                 ("cancel", "Annuler"), ("print", "Ordre de mission")), "Gestion des RH"),
        _f("formations", "Formations", CRUD[:4] + _p(("workflow", "Démarrer / terminer / annuler")), "Gestion des RH"),
        _f("elements_de_paie", "Éléments de paie", _p(("read", "Consulter"), ("attrib", "Attribuer"), ("edit", "Modifier")),
           "Gestion de la Paie"),
        _f("prets_avances", "Prêts / Avances", CRUD[:4] + _p(("validate", "Valider / rejeter"), ("invalidate", "Invalider"),
                                                             ("settle", "Solder")), "Gestion de la Paie"),
        _f("salaires", "Salaires", _p(("read", "Consulter"), ("simulate", "Simuler"), ("validate", "Valider"),
                                      ("invalidate", "Invalider"), ("close", "Clôturer"), ("reopen", "Annuler la clôture"),
                                      ("delete", "Supprimer les simulés"), ("payslip", "Imprimer les bulletins")),
           "Gestion de la Paie"),
        _f("paiements", "Paiements", CRUD + _p(("validate", "Valider"), ("invalidate", "Invalider / annuler"),
                                               ("generate", "Générer depuis la paie"), ("print", "Pièce de caisse")),
           "Gestion de la Paie"),
        _f("rapports", "Rapports", _p(("read", "Consulter"), ("export", "Exporter"), ("payroll_book", "Livre de paie"),
                                      ("tele_declaration", "Télé-déclaration")), "Rapports"),
        _f("portee", "Portée", [("all_branches", "Toutes les agences", False)], "Configuration"),
    ],
    "document_types": ["BULLETIN", "PAYMENT", "CONTRAT", "ATTESTATION", "ORDREMISSION"],
    "audit_actions": {"salaires": ["simulate", "validate", "close", "reopen"], "paiements": ["validate", "invalidate"],
                      "personnel_employe": ["create", "edit", "suspend", "stop"]},
    "backup_apps": ["hr", "payroll"], "backup_exclude": [], "files_prefixes": ["hr/"], "importable_tables": {},
    "seed_triggers": [],
}
