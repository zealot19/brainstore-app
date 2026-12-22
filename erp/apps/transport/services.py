"""G-Booking — services de configuration : paramétrage, numérotation, tarifs,
prix des colis et bagages, plans de bus."""
from datetime import date
from decimal import Decimal, ROUND_HALF_UP

from apps.tenancy import db as transaction
from django.db.models import Q, F
from django.utils import timezone

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.core.models import NumberSequence
from apps.transport.models import Fare, ParcelType, Route, Settings, parse_layout


def bk_emit(action, function, obj=None, label="", **kw):
    """Trace G-Booking : toutes les écritures alimentent l'historique de l'enregistrement."""
    return emit("BOOKING", action, function, obj=obj, label=label, force=True, **kw)


def settings_for(company) -> Settings:
    s, _ = Settings.objects.get_or_create(company=company)
    return s


# ─── Numérotation (annexe C : %a agence, %n numéro, %y année 2 chiffres, %Y, %m) ──
KEYS = {"ticket": ("ticket_format", "ticket_size"), "baggage": ("baggage_format", "baggage_size"),
        "parcel": ("parcel_format", "parcel_size"), "trip": ("trip_format", "trip_size"),
        "customer": ("customer_format", "customer_size"), "session": ("session_format", "session_size"),
        "explanation": ("explanation_format", "explanation_size")}


def _seq_key(key, fmt, branch, today):
    parts = ["BK", key]
    if "%a" in fmt:
        parts.append(getattr(branch, "code", "") or "-")
    if "%y" in fmt or "%Y" in fmt:
        parts.append(str(today.year))
    return ":".join(parts)


def format_number(fmt, n, size, branch, today):
    return (fmt.replace("%a", getattr(branch, "code", "") or "").replace("%n", str(n).zfill(size))
            .replace("%Y", str(today.year)).replace("%y", f"{today.year % 100:02d}").replace("%m", f"{today.month:02d}"))


@transaction.atomic
def next_number(company, key, branch=None):
    s = settings_for(company)
    fattr, sattr = KEYS[key]
    fmt, size = getattr(s, fattr), getattr(s, sattr)
    today = timezone.localdate()
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key=_seq_key(key, fmt, branch, today), defaults={"prefix": "", "padding": size, "next_value": 1})
    n = seq.next_value
    seq.next_value = n + 1
    seq.save(update_fields=["next_value", "updated_at"])
    reference = format_number(fmt, n, size, branch, today)
    from apps.agency.authority import agency_mode, require_branch_authority, format_agency_reference
    if agency_mode():
        installation = require_branch_authority(company, branch)
        reference = format_agency_reference(installation.reference_namespace, reference, max_length=20 if key == "customer" else 30)
    return reference


def last_number(company, key, branch=None):
    s = settings_for(company)
    fmt = getattr(s, KEYS[key][0])
    seq = NumberSequence.objects.filter(company=company, key=_seq_key(key, fmt, branch, timezone.localdate())).first()
    return (seq.next_value - 1) if seq else 0


@transaction.atomic
def set_last_number(company, key, branch, value):
    """Reprise de numérotation après une panne : en avant seulement."""
    s = settings_for(company)
    fmt = getattr(s, KEYS[key][0])
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key=_seq_key(key, fmt, branch, timezone.localdate()), defaults={"next_value": 1})
    if value + 1 < seq.next_value:
        raise BusinessError("PACKAGE_INVALID", detail=f"le dernier n° ne peut pas reculer (actuel : {seq.next_value - 1})")
    seq.next_value = value + 1
    seq.save(update_fields=["next_value", "updated_at"])


# ─── Tarifs (§14.1) ─────────────────────────────────────────────────────────
def resolve_fare(route, to_station, fare_class, trip_type="ONE_WAY", from_station=None, on=None):
    on = on or timezone.localdate()
    from_station = from_station or route.from_station
    qs = Fare.objects.filter(company=route.company, route=route, from_station=from_station, to_station=to_station,
                             fare_class=fare_class, trip_type=trip_type, active=True)
    for f in qs.order_by(F("valid_from").desc(nulls_last=True), "id"):
        if (f.valid_from is None or f.valid_from <= on) and (f.valid_to is None or f.valid_to >= on):
            return f
    raise BusinessError("FARE_NOT_FOUND")


def fare_exchange_rate(fare, at=None):
    from apps.core.models import Currency
    local = getattr(getattr(fare.company, "settings", None), "local_currency_code", "XAF") or "XAF"
    if fare.currency == local:
        return Decimal(1)
    currency = Currency.objects.filter(company=fare.company, code=fare.currency, is_active=True).first()
    rate = currency.rates.filter(valid_from__lte=at or timezone.now()).order_by("-valid_from").first() if currency else None
    if not rate or rate.rate <= 0:
        raise BusinessError("PACKAGE_INVALID", detail=f"Taux de change manquant pour {fare.currency}")
    return rate.rate


def fare_amount(fare, route, to_station, rate=None):
    rate = fare_exchange_rate(fare) if rate is None else rate
    transit = fare.transit_fee if to_station.pk != route.to_station_id else 0
    convert = lambda n: int((Decimal(n) * rate).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    return convert(fare.price + transit), convert(transit)


def loyalty_for(company, on=None):
    from apps.transport.models import LoyaltyRule
    on = on or timezone.localdate()
    return LoyaltyRule.objects.filter(company=company, active=True).filter(
        Q(valid_from__isnull=True) | Q(valid_from__lte=on)).filter(
        Q(valid_to__isnull=True) | Q(valid_to__gte=on)).order_by(
        "priority", F("valid_from").desc(nulls_last=True), "id").first() or settings_for(company)


def check_fare(fare):
    if fare.to_station_id not in {s.pk for s in fare.route.destinations()}:
        raise BusinessError("FARE_DESTINATION", field="to_station")
    if fare.valid_from and fare.valid_to and fare.valid_to < fare.valid_from:
        raise BusinessError("PACKAGE_INVALID", detail="La fin doit suivre le début", field="valid_to")
    if fare.active:

        dup = Fare.objects.filter(company=fare.company, route=fare.route, from_station=fare.from_station,
                                  to_station=fare.to_station, fare_class=fare.fare_class, trip_type=fare.trip_type,
                                  active=True).exclude(pk=fare.pk)
        if fare.valid_from:
            dup = dup.filter(Q(valid_to__isnull=True) | Q(valid_to__gte=fare.valid_from))
        if fare.valid_to:
            dup = dup.filter(Q(valid_from__isnull=True) | Q(valid_from__lte=fare.valid_to))
        if dup.exists():
            raise BusinessError("FARE_DUPLICATE")


# ─── Prix des colis et bagages (§14.10, §14.11) ─────────────────────────────
def round_500(x):
    return int((x + 250) // 500 * 500)


def parcel_price(company, ptype: ParcelType, route: Route, weight_kg, declared_value):
    s = settings_for(company)
    p = ptype.min_price + max(0, float(weight_kg or 0) - 1) * s.parcel_price_per_kg + \
        float(declared_value or 0) * float(s.parcel_value_rate) / 100
    if route and route.distance_km > s.parcel_long_distance_km:
        p *= float(s.parcel_long_distance_factor)
    price = round_500(p)
    lo = ptype.min_price
    hi = ptype.max_price or max(price, lo)
    return max(lo, min(hi, price))


def check_price_in_range(ptype, price, field="price"):
    if not ptype.price_editable:
        return ptype.min_price
    if price < ptype.min_price or (ptype.max_price and price > ptype.max_price):
        raise BusinessError("PRICE_OUT_OF_RANGE", field=field, min=ptype.min_price, max=ptype.max_price or "∞")
    return price


def baggage_price(company, ptype: ParcelType, count, with_ticket):
    s = settings_for(company)
    unit = max(ptype.min_price, s.baggage_extra_piece_price)
    if ptype.code.upper() == "BAGS" or ptype.is_default:
        pieces = max(0, int(count) - (1 if with_ticket else 0))
        price = pieces * unit
    else:
        price = unit * int(count)
    if ptype.max_price:
        price = min(price, ptype.max_price * int(count))
    return price


# ─── Plans de bus ───────────────────────────────────────────────────────────
def save_layout(seat_map, layout):
    rows, n = parse_layout(layout)
    if n == 0:
        raise BusinessError("SEATMAP_EMPTY")
    if len(rows) > 20 or max(len(r) for r in rows) > 8:
        raise BusinessError("PACKAGE_INVALID", detail="grille limitée à 20 rangées × 8 colonnes")
    seat_map.layout, seat_map.seats_count = rows, n
    seat_map.save()
    bk_emit("plans", "edit", obj=seat_map, label=f"Plan redessiné · {n} sièges")
    return seat_map


def default_layout(seats):
    """Disposition 2 + 2 (allée centrale) pour n sièges."""
    rows = [["C", "_", "_", "P"]]
    n = 0
    while n < seats:
        row = []
        for col in range(5):
            if col == 2:
                row.append("_")
            elif n < seats:
                n += 1
                row.append(str(n))
            else:
                row.append(".")
        rows.append(row)
    rows[0] = ["C", ".", "_", ".", "P"]
    return rows
