"""Libellés lisibles pour l'Historique et les Déclencheurs (codes techniques → libellés des manifestes)."""
from functools import lru_cache

from django import template
from django.apps import apps as django_apps

register = template.Library()

# Verbes tracés hors catalogue des privilèges
VERBS = {"login": "Connexion", "login_failed": "Échec de connexion", "logout": "Déconnexion", "valid": "Validation",
         "invalid": "Invalidation", "validate": "Validation", "lock": "Verrouillage", "unlock": "Déverrouillage",
         "attrib": "Attribution des droits", "open": "Ouverture", "close": "Fermeture", "create": "Création",
         "edit": "Modification", "delete": "Suppression", "export": "Export", "print": "Impression", "restore": "Restauration",
         "cancel": "Annulation", "simulate": "Simulation", "deliver": "Livraison", "suspend": "Suspension", "stop": "Arrêt",
         "update": "Mise à jour", "sell": "Vente", "openclose": "Ouverture / fermeture", "invalidate": "Invalidation",
         "reverse": "Contre-passation", "reopen": "Réouverture", "finalize": "Facturation définitive", "generate": "Génération",
         "count": "Comptage", "entry": "Entrée en stock", "exit": "Sortie de stock", "transform": "Transformation",
         "cash": "Encaissement", "remit": "Remise à l'encaissement", "send": "Envoi", "topup": "Recharge", "reject": "Refus",
         "pay": "Paiement", "settle": "Solde", "apply": "Application", "deactivate": "Désactivation",
         "reactivate": "Réactivation", "download": "Téléchargement", "password_change": "Changement de mot de passe",
         "password_reset": "Réinitialisation du mot de passe", "privileges_change": "Modification des privilèges",
         "privilege_change": "Modification des privilèges", "mfa_enabled": "Vérification en deux étapes activée",
         "mfa_verified": "Vérification en deux étapes réussie", "mfa_failed": "Échec de la vérification en deux étapes"}


@register.filter
def event_label(label):
    """Libellé d'un événement ; les anciens « MFA · mfa_enabled » affichent leur verbe lisible."""
    if label and label.startswith("MFA · ") and label[6:] in VERBS:
        return VERBS[label[6:]]
    return label


@lru_cache(maxsize=1)
def _catalog():
    from apps.plateforme.manifests import all_manifests
    screens, privs = {}, {}
    for code, m in all_manifests().items():
        for f in m.get("functions", []):
            screens[(code, f["code"])] = f["label"]
            screens.setdefault((None, f["code"]), f["label"])
            for p in f.get("privileges", []):
                privs.setdefault(p["code"], p["label"])
    return screens, privs


@register.filter
def screen_label(code, module=None):
    """Code d'écran (« utilisateurs ») → libellé de la fonction (« Utilisateurs »)."""
    screens, _ = _catalog()
    return screens.get((module, code)) or screens.get((None, code)) or code


@register.filter
def verb_label(code):
    """Verbe tracé (« create », « login_failed ») → libellé."""
    if not code:
        return "—"
    return VERBS.get(code) or _catalog()[1].get(code) or code


@register.filter
def verbs_label(codes):
    return ", ".join(verb_label(c) for c in (codes or []))


@register.filter
def object_label(object_type):
    """« iam.user » → « Utilisateur » (nom du modèle)."""
    try:
        return str(django_apps.get_model(object_type)._meta.verbose_name).capitalize()
    except (LookupError, ValueError):
        return object_type
