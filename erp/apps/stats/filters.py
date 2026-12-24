"""Filtres communs des rapports transport (agence, trajet, catégorie, véhicule, destination,
caisse, caissier, mode de paiement).

Chaque nature de données indique où se trouve chaque critère ; un critère sans chemin pour
un rapport ne s'y applique pas et n'est pas proposé pour lui."""
from django.db.models import Q

from apps.ui.crud import uid

FILTERS = [("agence", "Agence"), ("trajet", "Trajet"), ("categorie", "Catégorie tarifaire"), ("vehicule", "Véhicule"),
           ("destination", "Destination"), ("caisse", "Caisse"), ("caissier", "Caissier"), ("mode", "Mode de paiement")]

PATHS = {
    "trip": {"agence": ["branch"], "trajet": ["route"], "categorie": ["fare_class"], "vehicule": ["vehicle"],
             "destination": ["route__to_station"]},
    "ticket": {"agence": ["branch"], "trajet": ["route"], "categorie": ["fare_class"], "vehicule": ["trip__vehicle"],
               "destination": ["to_station"], "caisse": ["treasury"], "caissier": ["@ticket"], "mode": ["payment_mode"]},
    "baggage": {"agence": ["branch"], "trajet": ["trip__route"], "categorie": ["trip__fare_class"], "vehicule": ["trip__vehicle"],
                "destination": ["trip__route__to_station"], "caisse": ["treasury"], "caissier": ["@baggage"],
                "mode": ["payment_mode"]},
    "parcel": {"agence": ["branch"], "trajet": ["route"], "vehicule": ["trip__vehicle"], "destination": ["to_station"],
               "caisse": ["treasury"], "caissier": ["@parcel"], "mode": ["payment_mode"]},
    "payment": {"agence": ["treasury__branch"], "trajet": ["ticket__route", "baggage__trip__route", "parcel__route"],
                "categorie": ["ticket__fare_class", "baggage__trip__fare_class"],
                "vehicule": ["ticket__trip__vehicle", "baggage__trip__vehicle", "parcel__trip__vehicle"],
                "destination": ["ticket__to_station", "baggage__trip__route__to_station", "parcel__to_station"],
                "caisse": ["treasury"], "caissier": ["user"], "mode": ["mode"]},
    "operation": {"agence": ["treasury__branch"], "trajet": ["trip__route"], "categorie": ["trip__fare_class"],
                  "vehicule": ["vehicle", "trip__vehicle"], "caisse": ["treasury"], "caissier": ["created_by"]},
    "session": {"agence": ["treasury__branch"], "caisse": ["treasury"], "caissier": ["cashier"]},
    "treasury": {"agence": ["branch"], "caisse": ["pk"]},
}

# Natures de données lues par chaque rapport.
REPORT_KINDS = {"voyages": ["trip"], "billets": ["ticket"], "bagages": ["baggage"], "colis": ["parcel"],
                "recettes": ["payment", "operation"], "depenses": ["operation"], "flux": ["treasury"],
                "sessions": ["session"], "recap": ["payment"], "analyse": ["trip"], "fiscal": ["payment"],
                "production-agences": ["payment"]}


def report_filters(key):
    """Filtres proposés pour un rapport : ceux qui s'appliquent à toutes ses données."""
    kinds = REPORT_KINDS.get(key, [])
    keys = set.intersection(*(set(PATHS[k]) for k in kinds)) if kinds else set()
    return [name for name, _ in FILTERS if name in keys]


def _value(name, raw):
    if name == "mode":
        return raw.strip()[:20] or None
    return uid(raw)


def apply(qs, kind, request):
    for name, paths in PATHS[kind].items():
        value = _value(name, request.GET.get(name, ""))
        if not value:
            continue
        cond = Q()
        for path in paths:
            if path.startswith("@"):
                # Who collected the money: the cashier on its payments (a subquery, so counts are not doubled).
                from apps.treasury.models import Payment
                cond |= Q(pk__in=Payment.objects.filter(user=value).values(path[1:]))
            else:
                cond |= Q(**{path: value})
        qs = qs.filter(cond)
    return qs


def choices(request):
    """Valeurs proposées pour chaque filtre, dans le périmètre de l'utilisateur."""
    from apps.core.models import Branch
    from apps.fleet.models import Vehicle
    from apps.iam.models import User
    from apps.transport.models import FareClass, Route, Station
    from apps.transport.scope import all_branches
    from apps.treasury.models import Treasury
    from apps.treasury.services import payment_choices
    c = request.company
    branches = Branch.objects.filter(company=c)
    if not all_branches(request.user):
        branches = branches.filter(pk__in=request.user.branches.values("pk"))
    treasuries = Treasury.objects.filter(company=c, active=True)
    if not all_branches(request.user):
        treasuries = treasuries.filter(Q(branch__in=branches) | Q(branch__isnull=True))
    return {
        "agence": [(b.pk, f"{b.code} · {b.name}") for b in branches.order_by("code")],
        "trajet": [(r.pk, f"{r.code} · {r.label}") for r in Route.objects.filter(company=c).order_by("code")],
        "categorie": [(x.pk, x.label) for x in FareClass.objects.filter(company=c).order_by("label")],
        "vehicule": [(v.pk, f"{v.plate}{' · ' + v.name if v.name else ''}") for v in Vehicle.objects.filter(company=c).order_by("plate")],
        "destination": [(s.pk, s.short) for s in Station.objects.filter(company=c).order_by("label")],
        "caisse": [(t.pk, f"{t.code} · {t.label}") for t in treasuries.order_by("code")],
        "caissier": [(u.pk, f"{u.username} · {u.last_name}".strip(" ·")) for u in User.objects.filter(company=c).order_by("username")],
        "mode": list(payment_choices(c, include_arrival=True)),
    }


def describe(request, key):
    """Filtres effectivement appliqués, en clair, pour l'en-tête et les exports."""
    labels = dict(FILTERS)
    options = None
    out = []
    for name in report_filters(key):
        raw = request.GET.get(name, "")
        if not raw:
            continue
        options = options or choices(request)
        text = next((label for value, label in options[name] if str(value) == raw), None)
        if text:
            out.append(f"{labels[name]} : {text}")
    return out
