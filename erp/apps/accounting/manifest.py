"""Manifeste G-Accounting : catalogue des fonctions et privilèges (§14). Les codes de fonction reprennent
ceux de la version 1.0.6 (plan_comptable, journaux, ecritures, etats_financiers) : les profils existants restent valides."""
from apps.core.module_names import MODULE_LABELS

from apps.transport.manifest import _f, _p

MANIFEST = {
    "code": "ACCOUNTING", "name": MODULE_LABELS["ACCOUNTING"], "version": "2.0.0", "system": False,
    "requires": {"ADMIN": ">=2.0.5"},
    "functions": [
        _f("tableau_de_bord", "Tableau de bord", _p(("read", "Consulter")), "Tableau de bord"),
        _f("parametrage", "Paramétrage", _p(("read", "Consulter"), ("edit", "Modifier")), "Configurations"),
        _f("exercices", "Exercices", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"),
                                        ("delete", "Supprimer"), ("close", "Clôturer"), ("reopen", "Rouvrir"),
                                        ("cancel", "Annuler"), ("set_current", "Définir l'exercice courant")), "Configurations"),
        _f("plan_comptable", "Plan comptable", _p(("read", "Consulter"), ("create", "Créer"), ("series", "Créer en série"),
                                                  ("edit", "Modifier"), ("delete", "Supprimer"), ("lock", "Fermer / ouvrir"),
                                                  ("export", "Exporter"), ("print", "Imprimer")),
           "Configurations"),
        _f("modeles", "Modèles de saisie", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"),
                                              ("delete", "Supprimer"), ("lines", "Lignes du modèle"),
                                              ("managers", "Gestionnaires")), "Configurations"),
        _f("journaux", "Journaux comptables", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"),
                                                 ("delete", "Supprimer"), ("lock", "Fermer / ouvrir"),
                                                 ("managers", "Gestionnaires"), ("export", "Exporter"),
                                                 ("print", "Imprimer")), "Configurations"),
        _f("ecritures", "Opérations", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"),
                                          ("delete", "Supprimer (brouillons)"), ("validate", "Valider"),
                                          ("invalidate", "Ancienne invalidation (désactivée)"), ("reverse", "Contre-passer"),
                                          ("attach", "Pièces jointes"), ("any_journal", "Tous les journaux"),
                                          ("export", "Exporter"), ("print", "Imprimer")),
           "Saisies comptables"),
        _f("transactions", "Transactions", _p(("read", "Consulter"), ("import", "Importer"), ("edit", "Modifier"),
                                              ("validate", "Valider"), ("invalidate", "Préparer les contre-passations"), ("delete", "Supprimer")),
           "Saisies comptables"),
        _f("etats_financiers", "États comptables", _p(("read", "Consulter"), ("releve", "Relevé de compte"), ("journal", "Journal"),
                                           ("grandlivre", "Grand livre"), ("balance", "Balance"), ("bilan", "Bilan"),
                                           ("resultat", "Compte de résultat"), ("export", "Exporter")), "États comptables"),
    ],
    "document_types": ["JOURNAL", "BALANCE", "GRANDLIVRE", "BILAN", "RESULTAT"],
    "audit_actions": {"ecritures": ["create", "edit", "validate", "invalidate", "reverse", "delete"],
                      "exercices": ["create", "close", "reopen", "cancel"], "transactions": ["create", "validate", "invalidate"]},
    "backup_apps": ["accounting"], "backup_exclude": [], "files_prefixes": ["accounting/"], "importable_tables": {},
    "seed_triggers": [],
}
