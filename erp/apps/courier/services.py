"""Bagages (§13.3, §14.10) et colis (§13.4, §14.11)."""
from decimal import Decimal

from apps.tenancy import db as transaction
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.tenancy.phones import clean_model_phones
from apps.courier.models import Baggage, Parcel, ParcelEvent, ParcelHandover
from apps.transport.services import (baggage_price, bk_emit, check_price_in_range, next_number, parcel_price,
                                     settings_for)
from apps.trips.models import Trip


def parcel_event(p, kind, note="", user=None, trip=None, branch=None):
    return ParcelEvent.objects.create(parcel=p, kind=kind, note=note, user=user, trip=trip or p.trip, branch=branch)


# ─── Bagages ────────────────────────────────────────────────────────────────
@transaction.atomic
def register_baggage(b: Baggage, user, branch=None, price=None):
    clean_model_phones(b, b.company)
    from apps.treasury.services import record_payment, require_session
    if b.trip.status != Trip.SCHEDULED:
        raise BusinessError("TRIP_NOT_OPEN", statut=b.trip.display_status_label.lower())
    if b.ticket_id and (b.ticket.trip_id != b.trip_id or b.ticket.status not in ("RESERVED", "PAID", "BOARDED")):
        raise BusinessError("TICKET_TRIP_MISMATCH", field="ticket")
    validate_limits(b, b.weight_kg)
    proposed = baggage_price(b.company, b.type, b.count, bool(b.ticket_id))
    from apps.treasury.services import requires_payment
    if not requires_payment(b.company, b.payment_mode):
        b.price = 0
    elif price is not None and price != proposed and b.type.price_editable:
        b.price = check_price_in_range(b.type, price) if price else 0
    else:
        b.price = proposed
    session = require_session(user, b.treasury) if b.price > 0 else None
    b.branch = branch
    b.number = next_number(b.company, "baggage", branch)
    b.owner_name = b.owner_name.upper()
    b.save()
    record_payment(b.company, "BAGGAGE", b, b.price, b.payment_mode, b.treasury, user, session)
    bk_emit("bagages", "create", obj=b, label=f"Bagage enregistré · {b.count} pièce(s) · {b.price}")
    from apps.sms.services import queue_event
    queue_event(b.company, "NEW_BAGGAGE", b.owner_name, b.phone, {"ticket": b.number, "voyage": b.trip.number,
                                                                  "destination": b.trip.route.to_station.short}, b.number)
    return b


def _bag_step(b, frm, to, label, user, **extra):
    if b.status not in frm:
        raise BusinessError("STATUS_INCOMPATIBLE")
    b.status = to
    for k, v in extra.items():
        setattr(b, k, v)
    b.save(update_fields=["status"] + list(extra))
    bk_emit("bagages", "update", obj=b, label=label)


def load_baggage(b, note="", user=None):
    _bag_step(b, [Baggage.REGISTERED], Baggage.LOADED, "Chargé", user)


def arrive_baggage(b, note="", user=None):
    _bag_step(b, [Baggage.LOADED], Baggage.ARRIVED, "Arrivé", user)


def withdraw_baggage(b, id_number, user=None):
    if not (id_number or "").strip():
        raise BusinessError("ID_REQUIRED")
    _bag_step(b, [Baggage.ARRIVED], Baggage.WITHDRAWN, f"Remis au voyageur · pièce {id_number}", user,
              withdrawn_at=timezone.now(), withdrawn_by_id_number=id_number.strip())


@transaction.atomic
def baggage_refunded(b):
    from apps.treasury.models import Operation
    return Operation.objects.filter(company=b.company, source="REFUND", source_ref=b.number,
                                    status=Operation.VALIDATED).exists()


def baggage_refund_due(b):
    """Frais à rendre : bagage payé, annulé (ou à annuler) et pas encore remboursé."""
    from apps.treasury.services import policy_amount
    if b.status not in (Baggage.REGISTERED, Baggage.CANCELLED) or not b.price or b.payment_mode == "ON_ARRIVAL":
        return 0
    if b.status == Baggage.CANCELLED and baggage_refunded(b):
        return 0
    return policy_amount(b.company, "BAGGAGE", b.price)


def cancel_baggage(b, user, refund_now=True, treasury=None):
    """Annule le bagage et rend ses frais. Un bagage déjà annulé avec son billet (sans remboursement)
    peut encore être remboursé une fois."""
    from apps.treasury.services import refund
    b.refresh_from_db(from_queryset=Baggage.objects.select_for_update())
    if b.status == Baggage.CANCELLED:
        if not refund_now or not baggage_refund_due(b):
            raise BusinessError("STATUS_INCOMPATIBLE")
    elif b.status != Baggage.REGISTERED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    else:
        b.status = Baggage.CANCELLED
        b.save(update_fields=["status"])
        bk_emit("bagages", "cancel", obj=b, label="Annulé")
    amount = baggage_refund_due(b) if refund_now else 0
    if amount:
        refund(b.company, treasury=treasury or b.treasury, user=user, amount=amount, label=f"Remboursement bagage {b.number}",
               source_ref=b.number, code="REMBBAG", trip=b.trip)
    return amount


# ─── Colis ──────────────────────────────────────────────────────────────────
def weight_in_kg(weight, unit):
    w = Decimal(weight or 0)
    return w / 1000 if unit == "g" else w


@transaction.atomic
def register_parcel(p: Parcel, user, branch=None, price=None):
    clean_model_phones(p, p.company)
    from apps.treasury.services import record_payment, require_session
    if p.to_station_id not in {s.pk for s in p.route.destinations()}:
        raise BusinessError("FARE_DESTINATION", field="to_station")
    p.weight_kg = weight_in_kg(p.weight, p.weight_unit)
    validate_limits(p, p.weight_kg)
    proposed = parcel_price(p.company, p.type, p.route, p.weight_kg, p.declared_value)
    from apps.treasury.services import requires_payment
    if not requires_payment(p.company, p.payment_mode):
        p.price = 0
    elif price:
        p.price = check_price_in_range(p.type, price)
    else:
        p.price = proposed
    pay_now = p.price > 0 and p.payment_mode != "ON_ARRIVAL"
    session = require_session(user, p.treasury) if pay_now else None
    p.branch = branch
    p.number = next_number(p.company, "parcel", branch)
    p.sender_name, p.recipient_name = p.sender_name.upper(), p.recipient_name.upper()
    p.save()
    if pay_now:
        record_payment(p.company, "PARCEL", p, p.price, p.payment_mode, p.treasury, user, session)
    parcel_event(p, "REGISTERED", f"Agence {getattr(branch, 'name', '')}", user, branch=branch)
    bk_emit("colis", "create", obj=p, label=f"Colis enregistré · {p.price} · {p.get_payment_mode_display()}")
    from apps.sms.services import queue_event
    queue_event(p.company, "NEW_PARCEL", p.sender_name, p.sender_phone, {"ticket": p.number, "destinataire": p.recipient_name,
                                                                        "destination": p.to_station.short}, p.number)
    return p


def shippable(trip):
    dests = {s.pk for s in trip.route.destinations()}
    return Parcel.objects.filter(company=trip.company, status=Parcel.REGISTERED, to_station_id__in=dests,
                                 route__from_station=trip.route.from_station)


@transaction.atomic
def ship(parcels, trip, user):
    if trip.status != Trip.SCHEDULED:
        raise BusinessError("TRIP_NOT_OPEN", statut=trip.display_status_label.lower())
    dests = {s.pk for s in trip.route.destinations()}
    n = 0
    for p in parcels:
        if p.status != Parcel.REGISTERED:
            continue
        if p.to_station_id not in dests:
            raise BusinessError("PARCEL_TRIP_ROUTE")
        p.status, p.trip = Parcel.SHIPPED, trip
        p.save(update_fields=["status", "trip"])
        parcel_event(p, "SHIPPED", f"Voyage {trip.number}", user, trip=trip)
        bk_emit("colis", "attrib", obj=p, label=f"Expédié · {trip.number}")
        n += 1
    return n


@transaction.atomic
def unship(p, user):
    p.refresh_from_db(from_queryset=Parcel.objects.select_for_update())
    if p.status != Parcel.SHIPPED or (p.trip and p.trip.status != Trip.SCHEDULED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    trip = p.trip
    p.status, p.trip = Parcel.REGISTERED, None
    p.save(update_fields=["status", "trip"])
    parcel_event(p, "UNLOADED", f"Déchargé de {trip.number}", user, trip=trip)
    bk_emit("colis", "update", obj=p, label=f"Déchargé de {trip.number}")


def pending_pieces(p):
    """Pieces of a shipped parcel not yet received, lost or found damaged."""
    return max(0, p.count - p.received_count - p.lost_count - p.damaged_count)


def awaiting_receipt():
    """Parcels with pieces still expected at the destination."""
    from django.db.models import F, Q
    return Q(status=Parcel.SHIPPED) | Q(status=Parcel.RECEIVED,
                                        count__gt=F("received_count") + F("lost_count") + F("damaged_count"))


@transaction.atomic
def receive(p, received, lost, damaged, user, branch=None):
    p.refresh_from_db(from_queryset=Parcel.objects.select_for_update())
    if p.status == Parcel.SHIPPED and (p.received_count or p.lost_count or p.damaged_count):
        pass  # A part already arrived as lost or damaged; the rest is still expected.
    elif p.status == Parcel.SHIPPED:
        p.received_count = p.lost_count = p.damaged_count = 0
    elif p.status != Parcel.RECEIVED or not pending_pieces(p):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if not p.trip or p.trip.status != Trip.ARRIVED:
        raise BusinessError("PARCEL_NOT_READY")
    expected = pending_pieces(p)
    try:
        received, lost, damaged = int(received or 0), int(lost or 0), int(damaged or 0)
    except (ValueError, TypeError, OverflowError):
        raise BusinessError("RECEIVE_PARTIAL", n=expected)
    # The remaining pieces stay expected until a later receipt accounts for them.
    if min(received, lost, damaged) < 0 or not 0 < received + lost + damaged <= expected:
        raise BusinessError("RECEIVE_PARTIAL", n=expected)
    first = p.status == Parcel.SHIPPED and not p.received_count
    p.received_count += received
    p.lost_count += lost
    p.damaged_count += damaged
    if pending_pieces(p):
        p.status = Parcel.RECEIVED if p.received_count else Parcel.SHIPPED
    elif p.lost_count == p.count:
        p.status = Parcel.LOST
    elif p.received_count == 0:
        p.status = Parcel.DAMAGED
    elif p.delivered_count and p.delivered_count == p.received_count:
        p.status = Parcel.DELIVERED
        p.delivered_at = timezone.now()
    else:
        p.status = Parcel.RECEIVED
    p.received_at = p.received_at or timezone.now()
    p.save(update_fields=["received_count", "lost_count", "damaged_count", "status", "received_at", "delivered_at"])
    rest = pending_pieces(p)
    parcel_event(p, "RECEIVED", f"{received} reçu(s), {lost} perdu(s), {damaged} endommagé(s)"
                 + (f" · {rest} pièce(s) encore attendue(s)" if rest else ""), user, branch=branch)
    bk_emit("colis", "update", obj=p, label=f"Réceptionné · {received}/{lost}/{damaged}")
    if p.status == Parcel.RECEIVED and first and received:
        from apps.sms.services import queue_event
        queue_event(p.company, "PARCEL_RECEIVED", p.recipient_name, p.recipient_phone,
                    {"ticket": p.number, "destinataire": p.recipient_name, "destination": p.to_station.short,
                     "agence": getattr(branch, "name", "")}, p.number)


@transaction.atomic
def deliver(p, id_number, user, treasury=None, home_address="", home_fee=0, name="", quantity=None, collector="RECIPIENT",
            phone="", id_type="", relationship=""):
    from apps.treasury.services import record_payment, require_session
    p.refresh_from_db(from_queryset=Parcel.objects.select_for_update())
    if p.status == Parcel.DELIVERED:
        raise BusinessError("PARCEL_DELIVERED")
    if p.status != Parcel.RECEIVED:
        raise BusinessError("PARCEL_NOT_READY")
    if user.company_id != p.company_id:
        raise BusinessError('FORBIDDEN')
    if not (id_number or "").strip():
        raise BusinessError("ID_REQUIRED")
    mandated = collector == ParcelHandover.MANDATED
    name = " ".join((name or "").split())
    if mandated:
        # Someone sent by the recipient: their own identity is recorded before the handover.
        if not name:
            raise BusinessError("MANDATE_NAME", field="name")
        if not (phone or "").strip():
            raise BusinessError("MANDATE_PHONE", field="phone")
    else:
        name = p.recipient_name
    from apps.treasury.models import TreasurySettings
    if p.received_count == 0:
        p.received_count = p.count - p.lost_count - p.damaged_count
    remaining = p.received_count - p.delivered_count
    try:
        quantity = remaining if quantity is None or quantity == '' else int(quantity)
    except (ValueError, TypeError, OverflowError):
        raise BusinessError('RECEIVE_COUNTS', n=remaining)
    config = TreasurySettings.objects.filter(company=p.company).first()
    if quantity <= 0 or quantity > remaining:
        raise BusinessError('DELIVER_COUNT', n=remaining)
    if quantity != remaining and not (config and config.partial_withdrawal):
        raise BusinessError('PARTIAL_WITHDRAWAL_OFF', n=remaining)
    try:
        home_fee = int(home_fee or 0)
    except (ValueError, TypeError, OverflowError):
        raise BusinessError("AMOUNT_POSITIVE")
    if home_fee < 0:
        raise BusinessError("AMOUNT_POSITIVE")
    home_address = (home_address or "").strip()
    if home_fee and not home_address:
        raise BusinessError("HOME_ADDRESS_REQUIRED")
    if p.payment_mode == "ON_ARRIVAL" or home_fee:
        session = require_session(user, treasury)
        if p.payment_mode == "ON_ARRIVAL" and p.price and p.delivered_count == 0:
            record_payment(p.company, "PARCEL", p, p.price, "CASH", treasury, user, session)
        if home_fee:
            from apps.treasury.models import Payment
            Payment.objects.create(company=p.company, source="DELIVERY", parcel=p, session=session, treasury=treasury,
                                   amount=home_fee, mode="CASH", user=user)
    p.delivered_count += quantity
    complete = p.delivered_count == p.received_count and not pending_pieces(p)
    p.status = Parcel.DELIVERED if complete else Parcel.RECEIVED
    p.delivered_at = timezone.now() if p.status == Parcel.DELIVERED else None
    ParcelHandover.objects.create(parcel=p, quantity=quantity, collector=ParcelHandover.MANDATED if mandated else ParcelHandover.RECIPIENT,
        recipient_name=name.upper(), phone=(phone or "").strip()[:20] if mandated else p.recipient_phone,
        id_type=(id_type or "")[:12], id_number=id_number.strip(), relationship=(relationship or "").strip()[:80] if mandated else "",
        home_address=home_address, home_fee=home_fee, user=user)
    p.delivered_to_id_number, p.delivered_to_name = id_number.strip(), name.upper()
    p.home_delivery_address = home_address or p.home_delivery_address
    p.home_delivery_fee += home_fee
    p.save(update_fields=["received_count", "delivered_count", "status", "delivered_at", "delivered_to_id_number", "delivered_to_name",
                          "home_delivery_address", "home_delivery_fee"])
    who = f" · mandataire {name.upper()} ({phone}" + (f", {relationship}" if relationship else "") + ")" if mandated else ""
    parcel_event(p, "DELIVERED", (f"{quantity} pièce(s) · " + ("Livré à domicile · " + home_address if home_address else "Remis"))
                 + who + f" · pièce {id_number}", user)
    bk_emit("colis", "deliver", obj=p, label=f"Livré · pièce {id_number}")


@transaction.atomic
def cancel_parcel(p, note, user, treasury=None):
    from apps.treasury.services import refund, policy_amount
    p.refresh_from_db(from_queryset=Parcel.objects.select_for_update())
    if p.status != Parcel.REGISTERED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    p.status = Parcel.CANCELLED
    p.save(update_fields=["status"])
    if p.price and p.payment_mode != "ON_ARRIVAL":
        refund(p.company, treasury=treasury or p.treasury, user=user, amount=policy_amount(p.company, "PARCEL", p.price), label=f"Remboursement colis {p.number}",
               source_ref=p.number, code="REMBCOL")
    parcel_event(p, "CANCELLED", note, user)
    bk_emit("colis", "cancel", obj=p, label="Annulé")


@transaction.atomic
def declare(p, kind, note, user):
    allowed = {"LOST": (Parcel.SHIPPED, Parcel.RECEIVED), "DAMAGED": (Parcel.RECEIVED,)}[kind]
    if p.status not in allowed:
        raise BusinessError("STATUS_INCOMPATIBLE")
    p.status = kind
    p.save(update_fields=["status"])
    parcel_event(p, "INCIDENT", f"Déclaré {'perdu' if kind == 'LOST' else 'endommagé'} · {note}", user)
    bk_emit("colis", "update", obj=p, label=f"Déclaré {'perdu' if kind == 'LOST' else 'endommagé'} · {note}")


def lookup(company, model, q, ready_status, fields):
    from django.db.models import Q
    qs = model.objects.filter(company=company)
    q = (q or "").strip()
    if not q:
        return list(qs.filter(status=ready_status)[:12])
    cond = Q()
    for f in fields:
        cond |= Q(**{f"{f}__icontains": q})
    return list(qs.filter(cond)[:12])


def validate_limits(obj, weight):
    errors = {}
    if obj.count <= 0:
        errors['count'] = 'Le nombre doit être positif.'
    for field, value, maximum in [('weight_kg', weight, getattr(obj.type, 'max_weight_kg', None)),
                                   ('volume_m3', obj.volume_m3, getattr(obj.type, 'max_volume_m3', None))]:
        if value is not None and (value < 0 or (maximum is not None and value > maximum)):
            errors[field] = 'Valeur négative ou limite du type dépassée.'
    if obj.type.company_id != obj.company_id:
        raise BusinessError('FORBIDDEN')
    if errors:
        field = next(iter(errors))
        raise BusinessError(errors[field], field=field)
