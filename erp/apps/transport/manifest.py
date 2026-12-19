"""Manifeste du module G-Booking (catalogue des fonctions et privilèges, §16.1)."""
from apps.core.module_names import MODULE_LABELS

CRUD = [("read", "Consulter", True), ("create", "Créer", False), ("edit", "Modifier", False),
        ("delete", "Supprimer", False), ("export", "Exporter", False)]


def _f(code, label, privs, menu):
    return {"code": code, "label": label, "menu": menu,
            "privileges": [{"code": c, "label": l, "is_read": r} for c, l, r in privs]}


def _p(*pairs):
    return [(c, l, c == "read") for c, l in pairs]


REFS = [("plans", "Plans des bus"), ("stations", "Stations"), ("partenaires", "Partenaires"), ("vehicules", "Véhicules"),
        ("flotte-config", "Référentiels de flotte"), ("plages", "Plages horaires"),
        ("typesvoyage", "Types de voyage"), ("reglesfidelite", "Règles de fidélité"),
        ("documents", "Documents"), ("pannes", "Pannes"), ("personnels", "Personnels navigants"),
        ("categories", "Catégories tarifaires"), ("natures", "Natures des colis"), ("typescolis", "Types de colis et bagages"),
        ("trajets", "Trajets"), ("tarifs", "Tarification"), ("commissions", "Commissions"), ("fraisroute", "Frais de route"),
        ("typesop", "Types d'opération")]

MANIFEST = {
    "code": "BOOKING", "name": MODULE_LABELS["BOOKING"], "version": "3.1.0", "system": False,
    "requires": {"ADMIN": ">=2.0.5"},
    "functions": [
        _f("parametrage", "Paramétrage", _p(("read", "Consulter"), ("edit", "Modifier")), "Configuration"),
    ] + [_f(c, l, CRUD, "Configuration") for c, l in REFS] + [
        _f("planification", "Planification", CRUD[:4] + [("generate", "Générer les voyages", False)], "Voyages"),
        _f("voyages", "Voyages", CRUD[:4] + _p(("delay", "Mettre en retard"), ("start", "Démarrer"), ("suspend", "Suspendre"),
                                              ("arrive", "Terminer"), ("cancel", "Annuler"), ("transfer", "Transborder"),
                                              ("release", "Libérer les sièges"), ("ledger", "Voir le bilan"),
                                              ("manifest", "Imprimer le manifeste")), "Voyages"),
        _f("controle", "Contrôle avant départ", _p(("read", "Consulter"), ("check", "Contrôler"),
                                                   ("force", "Forcer le départ")), "Voyages"),
        _f("vente", "Vente de billets", _p(("sell", "Vendre"), ("reserve", "Réserver sans paiement"),
                                           ("free", "Billet gratuit"), ("price", "Modifier le prix")), "Billetterie"),
        _f("billets", "Billets", _p(("read", "Consulter"), ("edit", "Modifier"), ("pay", "Encaisser"), ("board", "Embarquer"),
                                    ("noshow", "Non-partant"), ("cancel", "Annuler"), ("refund", "Rembourser"),
                                    ("change", "Changer de voyage"), ("reprint", "Réimprimer")), "Billetterie"),
        _f("fidelite", "Fidélité", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"),
                                      ("gift", "Offrir le cadeau"), ("reset", "Réinitialiser les points")), "Billetterie"),
        _f("bagages", "Bagages", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"), ("load", "Charger"),
                                    ("withdraw", "Remettre"), ("cancel", "Annuler")), "Bagages"),
        _f("colis", "Colis", _p(("read", "Consulter"), ("create", "Créer"), ("edit", "Modifier"), ("ship", "Expédier"),
                                ("receive", "Réceptionner"), ("deliver", "Livrer"), ("cancel", "Annuler"),
                                ("incident", "Déclarer perdu / endommagé")), "Colisage"),
        _f("mobilemoney", "Mobile Money", _p(("read", "Consulter"), ("validate", "Demander un paiement"), ("refund", "Rembourser")), "Trésorerie"),
        _f("macaisse", "Ma caisse", _p(("open", "Ouvrir"), ("close", "Fermer")), "Trésorerie"),
        _f("sessions", "Journaux de vente", _p(("read", "Consulter"), ("settle", "Clôturer"), ("reopen", "Rouvrir")),
           "Trésorerie"),
        _f("demandes", "Demandes d'explication", _p(("read", "Consulter"), ("create", "Créer"), ("answer", "Répondre"),
                                                    ("file", "Classer")), "Trésorerie"),
        _f("operations", "Opérations", CRUD[:4] + _p(("validate", "Valider"), ("invalidate", "Invalider")), "Trésorerie"),
        _f("tresoreries", "Caisses et banques", CRUD[:4] + _p(("managers", "Gestionnaires"), ("count", "Billetage")),
           "Trésorerie"),
        _f("sms", "Communication", _p(("read", "Consulter"), ("send", "Envoyer"), ("topup", "Recharger"),
                                      ("templates", "Modèles"), ("lists", "Listes")), "Communication"),
        _f("statistique", "Statistique", _p(("read", "Consulter"), ("export", "Exporter")), "Statistique"),
        _f("portee", "Portée", [("all_branches", "Toutes les agences", False)], "Configuration"),
    ],
    "document_types": ["BUSCOLFISC", "BUSLISTECOLISAGE", "BUSLISTESESSION", "BUSTRATRESOR", "BUSCTRLVOY", "BUSBAGTCK",
                       "BUSMANIFEST", "BUSRESFISC", "BUSALLTRESOR", "BUSRESTCK", "BUSANALYSE"],
    "audit_actions": {"openclose": ["open", "close"], "colis": ["create", "attrib", "update", "deliver"],
                      "reservations": ["create", "cancel"]},
    "backup_apps": ["transport", "fleet", "trips", "ticketing", "courier", "treasury", "sms"],
    "backup_exclude": [], "files_prefixes": [], "importable_tables": {},
    "seed_triggers": [{"action": "openclose", "functions": ["open", "close"], "label": "Ouverture / fermeture des caisses"},
                      {"action": "colis", "functions": ["create", "attrib", "update", "deliver"], "label": "Traçage des colis"},
                      {"action": "reservations", "functions": ["create", "cancel"], "label": "Traçage des réservations"}],
}
