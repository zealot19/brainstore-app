"""Filtres G-Business pour les gabarits (valeurs d'entrée numériques, choix décimaux)."""
from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()


@register.filter
def inval(v):
    """Valeur d'un champ numérique : '' si vide, sans séparateur de milliers, sans zéros inutiles."""
    if v in (None, ""):
        return ""
    try:
        d = Decimal(str(v))
    except InvalidOperation:
        return v
    s = f"{d.normalize():f}"
    return s


@register.filter
def same(a, b):
    """Égalité numérique (19.25 == '19.250')."""
    try:
        return Decimal(str(a)) == Decimal(str(b))
    except (InvalidOperation, TypeError):
        return str(a) == str(b)


@register.filter
def csv_list(s):
    return [x.strip() for x in str(s).split(",")]


@register.filter
def biz_doc_url(doc):
    """Nom d'URL (avec argument) de la fiche d'un document, pour {% url doc|biz_doc_url %} : renvoie le chemin."""
    from apps.business.docscreens import doc_url
    return doc_url(doc)
