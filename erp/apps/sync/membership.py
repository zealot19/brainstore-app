"""Quels modèles participent à la synchro — piloté par une petite DENY-LIST.

On synchronise TOUT sauf les internes Django, le moteur de sync lui-même et les
données propres à l'instance (journaux, compteurs, sessions, sauvegardes, cache
de messagerie). Les nouvelles tables métier sont incluses automatiquement.
"""
from django.apps import apps as django_apps

# Apps dont les données sont internes / propres à l'instance : jamais synchronisées.
BLOCKLIST_APPS = {
    "tenancy", "agency", # control authority, pairing approvals and device state never replicate

    "admin", "auth", "contenttypes", "sessions", "messages",   # internes Django
    "sync",                                                    # état du moteur de synchro
}

# Modèles précis exclus, dans des apps par ailleurs synchronisées.
BLOCKLIST_MODELS = {
    "core.companyownership", "core.owneractivationreceipt", "core.ownershiptransferreceipt", "core.supportaccess",
    "treasury.mobilemoneyaccount", "treasury.mobilemoneyintent", # central merchant credentials and payment authority
    "plateforme.backgroundjob", # worker leases are instance-local
    "audit.auditevent",            # journal d'audit propre à l'instance
    "core.numbersequence",         # compteurs de numérotation par instance
    "core.draft",                  # brouillons de formulaires (poste local)
    "core.notification",           # cloche de notifications (instance)
    "core.companysettingsversion", # historique local des enregistrements
    "iam.mfadevice",              # facteur local : jamais transmis à une agence
    "iam.loginattempt",
    "iam.usersession",
    "iam.passwordresettoken",
    "iam.passwordhistory",
    "plateforme.platformoperatorgrant", # autorité locale, jamais transmise entre sociétés
    "plateforme.commercialpackage",     # catalogue global : console opérateur locale
    "plateforme.institutioncommercialprofile", # affectations commerciales gérées au centre
    "plateforme.backup",           # points de restauration du site
    "plateforme.moduleupdatejob",
    "plateforme.maintenancerun",
    "business.poscheckout", # local checkout recovery identities
    "dataio.portabilityarchive", # encrypted inspection receipts are instance-local
    "dataio.importjob",
    "dataio.exportjob",
    "messagerie.mailmessage",      # cache IMAP (le serveur fait foi)
    "messagerie.mailattachment",
}


def is_syncable_model(model) -> bool:
    meta = model._meta
    if meta.app_label in BLOCKLIST_APPS:
        return False
    if meta.label_lower in BLOCKLIST_MODELS:
        return False
    if getattr(meta, "auto_created", False):   # table de liaison M2M : voie dédiée
        return False
    if meta.pk is None or meta.pk.get_internal_type() != "UUIDField":
        return False                            # sans PK UUID, pas de synchro sûre
    return True


def is_syncable_m2m(through) -> bool:
    """Table de liaison M2M synchronisable : non exclue par la deny-list ET ses
    deux extrémités (FK) sont elles-mêmes synchronisables."""
    from django.db.models import ForeignKey
    meta = through._meta
    if meta.app_label in BLOCKLIST_APPS or meta.label_lower in BLOCKLIST_MODELS:
        return False
    for f in meta.concrete_fields:
        if isinstance(f, ForeignKey) and not is_syncable_model(f.related_model):
            return False
    return True


def syncable_m2m_throughs():
    """Tables de liaison M2M auto-créées à synchroniser (une seule fois chacune)."""
    seen, out = set(), []
    for m in syncable_models():
        for field in m._meta.many_to_many:
            through = field.remote_field.through
            lbl = through._meta.label_lower
            if getattr(through._meta, "auto_created", False) and lbl not in seen \
                    and is_syncable_m2m(through):
                seen.add(lbl)
                out.append(through)
    return out


def is_syncable(label: str) -> bool:
    """Par libellé 'app.model' (insensible à la casse)."""
    try:
        model = django_apps.get_model(label)
    except Exception:
        return False
    return is_syncable_model(model)


def syncable_models():
    """Modèles concrets synchronisables (hors tables M2M auto : PK non-UUID, gérées à part)."""
    return [m for m in django_apps.get_models(include_auto_created=False)
            if is_syncable_model(m)]
