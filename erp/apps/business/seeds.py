"""Données de référence G-Business (§17.4) : paramètres fiscaux du Cameroun, numérotation, unités, familles,
natures d'opérations, client comptoir, articles système (recettes G-Booking), magasin principal.
Idempotent ; rien de propre à une société cliente (aucun client, fournisseur ni article commercial)."""
from apps.business.models import NUMBERING_KEYS, Article, Family, Numbering, OperationNature, Unit, Warehouse
from apps.business.services import counter_customer, settings_for

UNITS = [("p", "Pièce"), ("l", "Litre"), ("kg", "Kilogramme"), ("j", "Jour"), ("mois", "Mois"), ("pl", "Place"), ("fut", "Fût"),
         ("km", "Kilomètre")]
FAMILIES = [("PIECES", "Pièces détachées"), ("LUB", "Lubrifiants et fluides"), ("PNEU", "Pneumatiques"),
            ("LOC", "Location de véhicules"), ("SERV", "Services de transport"),
            ("RECBUS", "Recettes réservations, bagages et colis"), ("REPAIR", "Réparation et maintenance")]
NATURES = [("EXPENSE", "DEPENSE", "Facture électricité", "6052"), ("EXPENSE", "DEPENSE", "Fournitures d'entretien", "6054"),
           ("EXPENSE", "DEPENSE", "Fournitures de bureau", "6055"),
           ("EXPENSE", "DEPENSE", "Études et prestations de service reçues", "6324"),
           ("EXPENSE", "DEPENSE", "Travaux, matériels et équipements", "6241"), ("EXPENSE", "DEPENSE", "Sous-traitance générale", "621"),
           ("EXPENSE", "DEPENSE", "Location de bâtiment", "6222"), ("EXPENSE", "DEPENSE", "Manquant de caisse", "6588"),
           ("INCOME", "RECETTE", "Ports, emballages perdus et autres frais facturés", "7071"),
           ("INCOME", "RECETTE", "Commissions et courtages", "7072"), ("INCOME", "RECETTE", "Locations", "7073"),
           ("INCOME", "RECETTE", "Bonis sur reprises d'emballages", "7074"), ("INCOME", "RECETTE", "Mise à disposition de personnel", "7075"),
           ("INCOME", "RECETTE", "Excédent de caisse", "7588"), ("EXPENSE", "BUSOPEVEH", "Lavage", "6155"),
           ("INCOME", "BUSOPEMES", "Autres recettes messagerie", "7068"), ("INCOME", "BUSOPEAGC", "Autres produits accessoires", "7078")]
SYSTEM_ARTICLES = [("RESART", "Recettes de billetterie", "7061"), ("BAGART", "Recettes de bagages", "7062"),
                   ("COLART", "Recettes de messagerie (colis)", "7063")]


def seed_company(company):
    settings_for(company)
    for key, _l, fmt, size, mode in NUMBERING_KEYS:
        Numbering.objects.get_or_create(company=company, key=key, defaults={"format": fmt, "size": size, "mode": mode})
    units = {}
    for code, name in UNITS:
        units[code], _ = Unit.objects.get_or_create(company=company, code=code, defaults={"name": name})
    fams = {}
    for code, name in FAMILIES:
        fams[code], _ = Family.objects.get_or_create(company=company, code=code, defaults={"name": name})
    for kind, group, label, acc in NATURES:
        OperationNature.objects.get_or_create(company=company, group=group, label=label,
                                              defaults={"kind": kind, "account_code": acc})
    counter_customer(company)
    for ref, name, acc in SYSTEM_ARTICLES:
        Article.objects.get_or_create(company=company, ref=ref, defaults={
            "kind": Article.SERVICE, "name": name, "family": fams["RECBUS"], "unit": units["p"], "account_sale": acc,
            "is_system": True})
    if not Warehouse.objects.filter(company=company).exists():
        from apps.core.models import Branch
        Warehouse.objects.create(company=company, code="MAG1", name="Magasin principal",
                                 branch=Branch.objects.filter(company=company).order_by("created_at").first())
