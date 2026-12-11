"""Données de référence système du module (pas de données fictives) : types
d'opération système, modèles des SMS automatiques (inactifs), plan de bus 2+2."""
from apps.transport.models import FareClass, OperationType, SeatMap, Settings, VoyageType

SYSTEM_TYPES = [
    ("EXPENSE", "TRIP", "CARBU", "Carburant"), ("EXPENSE", "TRIP", "RATION", "Ration équipage"),
    ("EXPENSE", "TRIP", "RABAT", "Rabatteur"), ("EXPENSE", "TRIP", "PEAGE", "Péage"),
    ("EXPENSE", "TRIP", "AUTRE", "Autres frais de route"),
    ("EXPENSE", "REFUND", "REMBRES", "Remboursement réservation"), ("EXPENSE", "REFUND", "REMBCOL", "Remboursement colis"),
    ("EXPENSE", "REFUND", "REMBBAG", "Remboursement bagage"),
    ("EXPENSE", "VEHICLE", "REVERS", "Reversement partenaire"),
]
SMS_TEMPLATES = [
    ("ADDRES", "Nouvelle réservation", "NEW_TICKET",
     "Bonjour {client}, votre billet {ticket} pour {destination} le {date} à {heure}, siège {siege}. Bon voyage."),
    ("ADDBAG", "Nouveau bagage", "NEW_BAGGAGE", "Bonjour {client}, votre bagage {ticket} est enregistré sur le voyage {voyage}."),
    ("ADDCOL", "Nouveau colis", "NEW_PARCEL", "Bonjour {client}, votre colis {ticket} pour {destinataire} ({destination}) est enregistré."),
    ("COLARR", "Colis reçu", "PARCEL_RECEIVED",
     "Bonjour {destinataire}, votre colis {ticket} est disponible à l'agence de {destination}. Munissez-vous de votre CNI."),
    ("RETARD", "Retard voyage", "TRIP_LATE", "Bonjour {client}, le voyage {voyage} de {heure} est retardé d'environ {minutes} min."),
    ("ANNUL", "Annulation voyage", "TRIP_CANCELLED", "Bonjour {client}, le voyage {voyage} du {date} est annulé. Contactez l'agence."),
]


def seed_company(company):
    from apps.sms.models import SmsTemplate
    from apps.sms.services import account_for
    Settings.objects.get_or_create(company=company)
    has_default = VoyageType.objects.filter(company=company, is_default=True).exists()
    for code, label in [("DEPART", "Départ"), ("COMPLEMENT", "Complément"), ("ADDITIF", "Additif")]:
        VoyageType.objects.get_or_create(company=company, code=code,
            defaults={"label": label, "is_default": code == "DEPART" and not has_default})
    account_for(company)
    for kind, group, code, label in SYSTEM_TYPES:
        OperationType.objects.get_or_create(company=company, group=group, code=code,
                                            defaults={"kind": kind, "label": label, "is_system": True})
    for code, label, event, body in SMS_TEMPLATES:
        SmsTemplate.objects.get_or_create(company=company, code=code,
                                          defaults={"label": label, "auto_event": event, "body": body})
    FareClass.objects.get_or_create(company=company, code="CLASS", defaults={"label": "Classique"})
