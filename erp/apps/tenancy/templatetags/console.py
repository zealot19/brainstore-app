from django import template
from django.utils.dateparse import parse_datetime

from apps.core.module_names import module_label

register = template.Library()
register.filter("module_label", module_label)

_LABELS = {
    "READY": "Prêt", "PROVISIONING": "En préparation", "SUSPENDED": "Suspendu",
    "FAILED": "Échec", "QUEUED": "En attente", "RUNNING": "En cours",
    "COMPLETE": "Terminé", "DATABASE": "Base de données", "SCHEMA": "Schéma",
    "DATA": "Données initiales", "VERIFY": "Vérification", "AUTH": "Autorisation",
    "PREPARING": "En préparation",
}


@register.filter
def console_status(code):
    return _LABELS.get(code, code)


@register.filter
def capture_datetime(value):
    try:
        return parse_datetime(value) if isinstance(value, str) else value
    except ValueError:
        return None
