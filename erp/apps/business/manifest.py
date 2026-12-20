"""Manifeste G-Business : catalogue des fonctions et privilèges (§16). Les codes de fonction reprennent ceux de
la version 2.0.5 (clients, fournisseurs, articles, ventes, achats, caisses, banques) : les profils existants restent valides."""
from apps.core.module_names import MODULE_LABELS

from apps.transport.manifest import CRUD, _f, _p

C6 = CRUD + _p(("print", "Imprimer"))
DOCS = _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"), ("delete", "Supprimer"), ("export", "Exporter"),
          ("print", "Imprimer"), ("validate", "Valider / livrer / retourner"), ("cancel", "Annuler"), ("convert", "Transformer"),
          ("attach", "Pièces jointes"), ("lock", "Verrouiller"), ("unlock", "Déverrouiller"))
MANIFEST = {
    "code": "BUSINESS", "name": MODULE_LABELS["BUSINESS"], "version": "3.0.0", "system": False, "requires": {"ADMIN": ">=2.0.5"},
    "functions": [
        _f("tableau_de_bord", "Tableau de bord", _p(("read", "Consulter")), "Tableau de bord"),
        _f("parametrage", "Paramétrage", _p(("read", "Consulter"), ("edit", "Modifier")), "Paramétrage"),
        _f("clients", "Clients", C6 + _p(("restore", "Restaurer"), ("managers", "Gestionnaires"), ("all_partners", "Tous les partenaires"),
                                         ("credit_limit", "Modifier le seuil d'endettement")), "Partenaires"),
        _f("fournisseurs", "Fournisseurs", C6 + _p(("restore", "Restaurer"), ("managers", "Gestionnaires"),
                                                   ("all_partners", "Tous les partenaires")), "Partenaires"),
        _f("commerciaux", "Commerciaux", CRUD[:4], "Partenaires"),
        _f("banques", "Banques", C6 + _p(("statement", "Relevé")), "Trésorerie"),
        _f("caisses", "Caisses", C6 + _p(("open_close", "Ouvrir / fermer"), ("count", "Billetage"), ("statement", "Relevé")),
           "Trésorerie"),
        _f("familles", "Familles", CRUD[:4], "Articles"), _f("unites", "Unités", CRUD[:4], "Articles"),
        _f("promotions", "Promotions et soldes", CRUD[:4], "Articles"),
        _f("articles", "Articles", C6 + _p(("price_ranges", "Gamme de prix"), ("purchase_prices", "Voir les prix d'achat"),
                                           ("under_min", "Vendre sous le prix minimal")), "Articles"),
        _f("emballages", "Emballages", CRUD[:4], "Articles"),
        _f("magasins", "Magasins", CRUD[:4], "Gestion du stock"),
        _f("inventaire", "Inventaire", _p(("read", "Consulter"), ("entry", "Entrée"), ("exit", "Sortie"),
                                          ("transform", "Transformation"), ("count", "Inventaire physique"),
                                          ("expired", "Sortir un lot périmé")), "Gestion du stock"),
        _f("achats", "Achats", DOCS, "Achats"),
        _f("ventes", "Ventes", DOCS + _p(("over_limit", "Dépasser le seuil d'endettement")), "Ventes"),
        _f("abonnements", "Abonnements", CRUD[:4] + _p(("suspend", "Suspendre / reprendre"), ("terminate", "Terminer"),
                                                       ("generate", "Générer"), ("finalize", "Rendre définitive")), "Abonnements"),
        _f("point_de_vente", "Point de vente", _p(("sell", "Vendre"), ("credit", "Vente à crédit"), ("reprint", "Rééditer un ticket"),
                                                  ("close_day", "Fermer la journée")), "Point de vente"),
        _f("operations_diverses", "Opérations diverses", CRUD[:4] + _p(("validate", "Valider"), ("invalidate", "Invalider"),
                                                                       ("config", "Configuration")), "Opérations diverses"),
        _f("reglements", "Règlements", _p(("read", "Consulter"), ("create", "Encaisser / payer"), ("remit", "Remettre"),
                                          ("cancel", "Annuler"), ("print", "Imprimer")), "Règlements"),
        _f("statistiques", "Statistiques", _p(("read", "Consulter"), ("partenaires", "Partenaires"), ("tresorerie", "Trésorerie"),
                                              ("articles", "Articles"), ("stock", "Stock"), ("achats", "Achats"),
                                              ("ventes", "Ventes"), ("reglements", "Règlements"), ("od", "Opérations diverses"),
                                              ("export", "Exporter")), "Statistiques"),
    ],
    "document_types": ["FACTURE", "DEVIS", "BONLIVRAISON", "RECU", "TICKET", "CONTRAT"],
    "audit_actions": {"ventes": ["create", "edit", "status", "lock", "unlock"], "achats": ["create", "edit", "status"],
                      "reglements": ["create", "cancel"], "inventaire": ["entry", "exit", "count", "transform"]},
    "backup_apps": ["business"], "backup_exclude": ["business.poscheckout"], "files_prefixes": ["business/"], "importable_tables": {},
    "seed_triggers": [],
}
