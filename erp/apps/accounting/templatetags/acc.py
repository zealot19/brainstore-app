"""Filtres des états comptables."""
from django import template

from apps.ui.templatetags.ui import smart

register = template.Library()


@register.filter
def amt(v):
    """Cellule d'état : montant entier sans « 0 » (case vide), texte tel quel."""
    if isinstance(v, int) and not isinstance(v, bool) and v == 0:
        return ""
    return smart(v)
