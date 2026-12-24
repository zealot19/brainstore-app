"""Billetterie (§13.2, §14.7–14.9) : vente, réservation, encaissement du solde,
embarquement, annulation (pénalité), remboursement, changement de voyage,
retour ouvert, fidélité, verrous de siège."""
from datetime import timedelta

from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.sync.guard import require_financial_write
from apps.core.errors import BusinessError
from apps.tenancy.phones import normalize_company_phone
from apps.ticketing.models import Customer, LoyaltyMove, SeatHold, Ticket
from apps.transport.services import bk_emit, fare_amount, next_number, resolve_fare, settings_for, loyalty_for, fare_exchange_rate
from apps.trips.models import Trip

HOLD_SECONDS = 120


# ─── Verrous de siège ───────────────────────────────────────────────────────
def hold_seat(trip, seat, user):
    from apps.trips.services import seat_states
    SeatHold.objects.filter(expires_at__lte=timezone.now()).delete()
    st = seat_states(trip, user).get(int(seat))
    if st is None or st["state"] != "free":
        raise BusinessError("SEAT_TAKEN", n=seat)
    SeatHold.objects.filter(user=user).exclude(trip=trip, seat_number=seat).delete()
    h, _ = SeatHold.objects.update_or_create(trip=trip, seat_number=int(seat), defaults={
        "user": user, "expires_at": timezone.now() + timedelta(seconds=HOLD_SECONDS)})
    return h


def release_hold(trip, seat, user):
    SeatHold.objects.filter(trip=trip, seat_number=seat, user=user).delete()


# ─── Clients et fidélité ────────────────────────────────────────────────────
def lookup_customer(company, phone):
    from apps.sms.services import normalize_phone
    p = normalize_phone(phone)
    return Customer.objects.filter(company=company, phone=p).first() if p else None


def upsert_customer(company, name, phone, id_type="CNI", id_number="", branch=None):
    from apps.sms.services import normalize_phone
    p = normalize_phone(normalize_company_phone(phone, company))
    if not p:
        return None
    c = Customer.objects.filter(company=company, phone=p).first()
    if c is None:
        c = Customer.objects.create(company=company, phone=p, name=name.upper(), id_type=id_type, id_number=id_number,
                                    code=next_number(company, "customer", branch))
    return c


@transaction.atomic
def add_points(customer, points, reason, user=None, ticket=None, note=""):
    if not customer or not points:
        return
    require_financial_write("ticketing.customer")
    customer.refresh_from_db(from_queryset=Customer.objects.select_for_update())
    LoyaltyMove.objects.create(customer=customer, ticket=ticket, points=points, reason=reason, note=note, user=user)
    Customer.objects.filter(pk=customer.pk).update(points=max(0, customer.points + points))
    customer.refresh_from_db()


def earn_points(t, user=None):
    st = loyalty_for(t.company, timezone.localtime(t.created_at).date())
    from apps.treasury.services import requires_payment
    if not settings_for(t.company).loyalty_enabled or t.customer_id is None or not requires_payment(t.company, t.payment_mode) or t.is_return_leg or t.points:
        return
    t.points = st.points_return if t.trip_type == "RETURN" else st.points_one_way
    t.save(update_fields=["points"])
    add_points(t.customer, t.points, "TICKET", user, t)


def reverse_points(t, user=None):
    if t.customer_id and t.points:
        add_points(t.customer, -t.points, "TICKET_CANCELLED", user, t)
        t.points = 0
        t.save(update_fields=["points"])


@transaction.atomic
def give_gift(customer, user):
    customer.refresh_from_db(from_queryset=Customer.objects.select_for_update())
    st = loyalty_for(customer.company)
    if customer.points < st.points_for_gift:
        raise BusinessError("GIFT_NOT_REACHED", nom=customer.name, points=customer.points, requis=st.points_for_gift)
    add_points(customer, -st.points_for_gift, "GIFT", user, note=st.gift_label)
    customer.last_gift_on = timezone.localdate()
    customer.save(update_fields=["last_gift_on"])
    bk_emit("fidelite", "attrib", obj=customer, label=f"Cadeau offert · −{st.points_for_gift} points")


@transaction.atomic
def reset_points(customer, reason, user):
    customer.refresh_from_db(from_queryset=Customer.objects.select_for_update())
    if customer.points:
        add_points(customer, -customer.points, "RESET", user, note=reason)
    bk_emit("fidelite", "edit", obj=customer, label=f"Points remis à zéro · {reason}")


# ─── Vente (§14.7) ──────────────────────────────────────────────────────────
@transaction.atomic
def sell(*, user, trip, seat, to_station, trip_type, passenger, payment_mode, treasury, amount_received=None,
         reserve=False, advance=0, payment_ref="", branch=None, return_trip=None):
    from apps.treasury.services import record_payment, require_session, requires_payment, payment_method
    from apps.trips.services import free_seats, live_tickets, remaining_on_sale
    from apps.agency.authority import require_branch_authority
    require_branch_authority(trip.company, trip.branch)
    company = trip.company
    st = settings_for(company)
    collect_payment = requires_payment(company, payment_mode)
    method = payment_method(company, payment_mode)
    cash_payment = (method.mode if method else payment_mode) == "CASH"
    trip = Trip.objects.select_for_update().get(pk=trip.pk)
    if trip.status != Trip.SCHEDULED or trip.departs_at < timezone.now() - timedelta(minutes=st.late_tolerance_minutes):
        raise BusinessError("TRIP_NOT_OPEN", statut=trip.display_status_label.lower())
    if not seat and trip.seat_assignment == "AUTO":
        from apps.trips.services import next_seat
        seat = next_seat(trip, user)
        if seat is None:
            raise BusinessError("TRIP_FULL")
    if not seat:
        raise BusinessError("SEAT_REQUIRED")
    seat = int(seat)
    if seat not in free_seats(trip, user):
        if 1 <= seat <= trip.seats_count and seat not in {int(x) for x in trip.blocked_seats}:
            if SeatHold.objects.filter(trip=trip, seat_number=seat, expires_at__gt=timezone.now()).exclude(user=user).exists():
                raise BusinessError("SEAT_HELD", n=seat)
            raise BusinessError("SEAT_TAKEN", n=seat)
        raise BusinessError("SEAT_INVALID", n=seat)
    if remaining_on_sale(trip) <= 0:
        raise BusinessError("TRIP_FULL")
    if to_station.pk not in {s.pk for s in trip.route.destinations()}:
        raise BusinessError("FARE_DESTINATION")
    fare = resolve_fare(trip.route, to_station, trip.fare_class, trip_type, on=trip.local_departure.date())
    exchange_rate = fare_exchange_rate(fare)
    price, transit = fare_amount(fare, trip.route, to_station, rate=exchange_rate)
    loyalty = loyalty_for(company)
    name = (passenger.get("name") or "").strip().upper()
    if not name:
        raise BusinessError("REQUIRED", field="name")
    customer = None
    if st.loyalty_enabled and passenger.get("phone"):
        customer = upsert_customer(company, name, passenger["phone"], passenger.get("id_type", "CNI"),
                                   passenger.get("id_number", ""), branch)
    if payment_mode == "GIFT" and not collect_payment:
        if customer is None or customer.points < loyalty.points_for_gift:
            if not user.has_priv("BOOKING.vente.free"):
                raise BusinessError("GIFT_NEEDS_CUSTOMER")
        else:
            give_gift(customer, user)
        amount = 0
    else:
        if not collect_payment and not user.has_priv("BOOKING.vente.free"):
            raise BusinessError("GIFT_NEEDS_CUSTOMER")
        amount = price if collect_payment else 0
    if reserve:
        n_res = live_tickets(trip).filter(status=Ticket.RESERVED).count()
        if n_res >= trip.reservations_allowed:
            raise BusinessError("RESERVATION_QUOTA", n=trip.reservations_allowed)
        paid = min(max(0, int(advance or 0)), amount)
    else:
        paid = amount
    session = None
    if paid > 0:
        session = require_session(user, treasury)
        if cash_payment and amount_received not in (None, "") and int(amount_received) < paid:
            raise BusinessError("AMOUNT_RECEIVED_LOW", field="amount_received")
    from apps.sms.services import normalize_phone
    t = Ticket(company=company, branch=branch, number=next_number(company, "ticket", branch), trip=trip, seat_number=seat,
               customer=customer, passenger_name=name, phone=normalize_phone(normalize_company_phone(passenger.get("phone", ""), company)),
               id_type=passenger.get("id_type", "CNI"), id_number=passenger.get("id_number", ""), route=trip.route,
               from_station=trip.route.from_station, to_station=to_station, fare_class=trip.fare_class, trip_type=trip_type,
               fare=fare, fare_amount=price-transit, transit_fee=transit,
               fare_currency=fare.currency, fare_exchange_rate=exchange_rate,
               expires_at=(trip.departs_at + timedelta(days=st.ticket_expiry_days)) if st.ticket_expiry_days else None, amount=amount, vat_rate=fare.vat_rate,
               paid_amount=paid, payment_mode=payment_mode, payment_ref=payment_ref, treasury=treasury,
               status=Ticket.RESERVED if (reserve and paid < amount) else Ticket.PAID)
    try:
        with transaction.atomic():
            t.save()
    except IntegrityError:
        raise BusinessError("SEAT_TAKEN", n=seat)
    SeatHold.objects.filter(trip=trip, seat_number=seat).delete()
    if paid:
        record_payment(company, "TICKET", t, paid, payment_mode, treasury, user, session, payment_ref)
    if t.status == Ticket.PAID:
        earn_points(t, user)
    if trip_type == "RETURN":  # retour daté maintenant, ou ouvert (planifié plus tard depuis Billetterie › Retours)
        valid_until = trip.departs_at + timedelta(days=st.return_validity_days) if st.return_validity_days else t.expires_at
        leg = Ticket.objects.create(company=company, branch=branch, number=next_number(company, "ticket", branch), trip=None,
                              customer=customer, passenger_name=name, phone=t.phone, id_type=t.id_type, id_number=t.id_number,
                              route=trip.route, from_station=to_station, to_station=trip.route.from_station,
                              fare_class=trip.fare_class, trip_type="RETURN", is_return_leg=True, return_of=t, amount=0,
                              paid_amount=0, payment_mode=payment_mode, treasury=treasury, status=t.status,
                              expires_at=valid_until, fare_currency=t.fare_currency, fare_exchange_rate=t.fare_exchange_rate)
        if return_trip is not None:
            assign_return(leg, return_trip, user)
    bk_emit("vente", "create", obj=t, label=("Réservé" if t.status == Ticket.RESERVED else "Vendu") +
            f" au guichet · siège {seat} · {payment_mode}")
    from apps.sms.services import queue_event
    queue_event(company, "NEW_TICKET", name, t.phone, {"ticket": t.number, "destination": to_station.short,
                                                       "date": f"{trip.local_departure:%d/%m/%Y}", "heure": trip.hour,
                                                       "siege": seat, "voyage": trip.number,
                                                       "agence": getattr(branch, "name", "")}, t.number)
    change = None
    if cash_payment and amount_received not in (None, ""):
        change = int(amount_received) - paid
    return t, change


# ─── Transitions du billet (§13.2) ──────────────────────────────────────────
def require_valid_ticket(t, at=None):
    if t.expires_at and (at or timezone.now()) > t.expires_at:
        raise BusinessError("PACKAGE_INVALID", detail="Ce billet a expiré")


def _need(t, *states):
    if t.status not in states:
        raise BusinessError("STATUS_INCOMPATIBLE")


@transaction.atomic
def pay_balance(t, user, treasury=None, mode="CASH"):
    from apps.treasury.services import own_open_till, record_payment, require_session
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    _need(t, Ticket.RESERVED)
    require_valid_ticket(t)
    # le solde est encaissé sur la caisse ouverte de l'agent qui encaisse (réservation prise sans caisse,
    # ou par un collègue), à défaut sur celle de la réservation
    treasury = treasury or own_open_till(user) or t.treasury
    session = require_session(user, treasury)
    due = t.amount - t.paid_amount
    if due > 0:
        record_payment(t.company, "TICKET", t, due, mode, treasury, user, session)
    t.paid_amount, t.status, t.treasury = t.amount, Ticket.PAID, treasury
    t.save(update_fields=["paid_amount", "status", "treasury"])
    Ticket.objects.filter(return_of=t, status=Ticket.RESERVED).update(status=Ticket.PAID)
    earn_points(t, user)
    bk_emit("billets", "update", obj=t, label=f"Solde encaissé · {due}")


@transaction.atomic
def board(t, user):
    _need(t, Ticket.PAID)
    require_valid_ticket(t)
    if t.trip is None or t.trip.status not in (Trip.SCHEDULED, Trip.DEPARTED):
        raise BusinessError("TRIP_NOT_OPEN", statut=t.trip.display_status_label.lower() if t.trip else "non affecté")
    t.status = Ticket.BOARDED
    t.save(update_fields=["status"])
    bk_emit("billets", "update", obj=t, label="Embarqué")


@transaction.atomic
def no_show(t, user):
    _need(t, Ticket.PAID, Ticket.RESERVED)
    t.status = Ticket.NO_SHOW
    t.save(update_fields=["status"])
    bk_emit("billets", "update", obj=t, label="Déclaré non-partant")


def penalty_for(t, reason):
    st = settings_for(t.company)
    if reason == "Voyage annulé" or t.trip is None:
        return 0
    if t.status == Ticket.NO_SHOW or t.trip.status != Trip.SCHEDULED:
        rate = st.penalty_after_departure
    elif t.trip.departs_at - timezone.now() >= timedelta(hours=24):
        rate = st.penalty_over_24h
    else:
        rate = st.penalty_under_24h
    from apps.treasury.services import policy_amount
    legacy_penalty = round(t.paid_amount * float(rate) / 100)
    return t.paid_amount - policy_amount(t.company, "TICKET", t.paid_amount, default=t.paid_amount - legacy_penalty)


@transaction.atomic
def cancel(t, reason, user):
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    _need(t, Ticket.RESERVED, Ticket.PAID, Ticket.NO_SHOW)
    reason = reason or "Demande du voyageur"
    t.penalty_amount = penalty_for(t, reason)
    t.status, t.cancellation_reason = Ticket.CANCELLED, reason[:60]
    t.save(update_fields=["status", "cancellation_reason", "penalty_amount"])
    reverse_points(t, user)
    from apps.courier.models import Baggage
    for b in Baggage.objects.filter(ticket=t, status=Baggage.REGISTERED):
        from apps.courier.services import cancel_baggage
        cancel_baggage(b, user, refund_now=False)
    if hasattr(t, "return_leg") and t.return_leg and t.return_leg.status in Ticket.LIVE:
        r = t.return_leg
        r.status, r.cancellation_reason = Ticket.CANCELLED, "Annulation de l'aller"
        r.save(update_fields=["status", "cancellation_reason"])
    bk_emit("billets", "cancel", obj=t, label=f"Annulé · {reason} · pénalité {t.penalty_amount}")


@transaction.atomic
def refund(t, user, treasury=None):
    from apps.treasury.services import refund as treasury_refund
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    from apps.agency.authority import require_branch_authority
    require_branch_authority(t.company, t.branch)
    _need(t, Ticket.CANCELLED)
    amount = max(0, t.paid_amount - t.penalty_amount - t.refunded_amount)
    treasury = treasury or t.treasury
    if amount > 0:
        treasury_refund(t.company, treasury=treasury, user=user, amount=amount, label=f"Remboursement billet {t.number}",
                        source_ref=t.number, code="REMBRES", trip=t.trip)
    t.refunded_amount += amount
    t.status = Ticket.REFUNDED
    t.save(update_fields=["refunded_amount", "status"])
    bk_emit("billets", "update", obj=t, label=f"Remboursé · {amount}")
    # les bagages annulés avec le billet sont remboursés en même temps, depuis la même caisse
    from apps.courier.models import Baggage
    from apps.courier.services import baggage_refund_due, cancel_baggage
    for b in Baggage.objects.filter(ticket=t, status=Baggage.CANCELLED):
        if baggage_refund_due(b):
            amount += cancel_baggage(b, user, treasury=treasury)
    return amount


def change_targets(t):
    from apps.trips.services import free_seats, remaining_on_sale
    qs = Trip.objects.filter(company=t.company, route=t.route, fare_class=t.fare_class, status=Trip.SCHEDULED,
                             departs_at__gt=timezone.now()).exclude(pk=t.trip_id).order_by("departs_at")
    return [x for x in qs[:60] if remaining_on_sale(x) > 0 and free_seats(x)]


@transaction.atomic
def change_trip(t, target, user, seat=None):
    from apps.trips.services import free_seats, remaining_on_sale
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    target = Trip.objects.select_for_update().get(pk=target.pk)
    require_valid_ticket(t, max(timezone.now(), target.departs_at))
    if t.status not in (Ticket.RESERVED, Ticket.PAID, Ticket.NO_SHOW):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if t.trip and t.trip.status != Trip.SCHEDULED:
        raise BusinessError("CHANGE_NOT_ALLOWED")
    if (target.company_id != t.company_id or target.route_id != t.route_id or target.fare_class_id != t.fare_class_id
            or target.status != Trip.SCHEDULED or target.departs_at <= timezone.now()):
        raise BusinessError("NO_TARGET_TRIP")
    free = free_seats(target, user)
    if not free or remaining_on_sale(target) <= 0:
        raise BusinessError("NO_TARGET_TRIP")
    seat = int(seat) if seat and int(seat) in free else free[0]
    old = t.trip.number if t.trip else "retour ouvert"
    t.trip, t.seat_number = target, seat
    if t.status == Ticket.NO_SHOW:
        t.status = Ticket.PAID
    t.save(update_fields=["trip", "seat_number", "status"])
    bk_emit("billets", "update", obj=t, label=f"Changé de {old} vers {target.number} · siège {seat}")
    return t


@transaction.atomic
def assign_return(t, target, user, seat=None):
    from apps.trips.services import free_seats, remaining_on_sale
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    target = Trip.objects.select_for_update().get(pk=target.pk)
    require_valid_ticket(t, max(timezone.now(), target.departs_at))
    if not t.is_open_return or t.status not in (Ticket.PAID, Ticket.RESERVED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if (target.company_id != t.company_id or target.fare_class_id != t.fare_class_id
            or target.route.from_station_id != t.from_station_id
            or not target.route.serves(t.to_station) or target.departs_at <= timezone.now()):
        raise BusinessError("NO_TARGET_TRIP")
    earliest = _return_earliest(t)
    if earliest and target.departs_at < earliest:
        raise BusinessError("RETURN_BEFORE_OUTBOUND", date=timezone.localtime(earliest).strftime("%d/%m/%Y %H:%M"))
    free = free_seats(target, user)
    if target.status != Trip.SCHEDULED or not free or remaining_on_sale(target) <= 0:
        raise BusinessError("NO_TARGET_TRIP")
    seat = int(seat) if seat and int(seat) in free else free[0]
    t.trip, t.seat_number, t.route = target, seat, target.route
    t.save(update_fields=["trip", "seat_number", "route"])
    bk_emit("billets", "update", obj=t, label=f"Retour affecté · {target.number} · siège {seat}")
    return t


@transaction.atomic
def change_return(t, target, user, treasury=None, mode="CASH"):
    """Change a scheduled return to another trip; the configured change fee is collected first."""
    from apps.treasury.services import own_open_till, record_payment, requires_payment
    t.refresh_from_db(from_queryset=Ticket.objects.select_for_update())
    if not t.is_return_leg or t.trip_id is None:
        raise BusinessError("STATUS_INCOMPATIBLE")
    fee = settings_for(t.company).return_change_fee
    if fee:
        if not requires_payment(t.company, mode):
            raise BusinessError("STATUS_INCOMPATIBLE")
        desk = treasury or own_open_till(user)
        record_payment(t.company, "TICKET", t, fee, mode, desk, user)
        Ticket.objects.filter(pk=t.pk).update(change_fees=t.change_fees + fee)
    earliest = _return_earliest(t)
    if earliest and target.departs_at < earliest:
        raise BusinessError("RETURN_BEFORE_OUTBOUND", date=timezone.localtime(earliest).strftime("%d/%m/%Y %H:%M"))
    changed = change_trip(t, target, user)
    if fee:
        bk_emit("billets", "update", obj=t, label=f"Frais de changement du retour · {fee} XAF")
    return changed


RETURN_STATES = [("OPEN", "À planifier"), ("BOOKED", "Planifié"), ("DONE", "Effectué"), ("EXPIRED", "Expiré"),
                 ("CANCELLED", "Annulé")]


def return_state(t):
    """State of a return leg as the Returns screen shows it."""
    if t.status in (Ticket.CANCELLED, Ticket.REFUNDED):
        return "CANCELLED"
    if t.trip_id is None:
        return "EXPIRED" if t.expires_at and t.expires_at < timezone.now() else "OPEN"
    if t.status == Ticket.BOARDED or t.trip.status in (Trip.DEPARTED, Trip.ARRIVED):
        return "DONE"
    return "BOOKED"


def _return_earliest(t):
    """Un retour part au plus tôt à l'arrivée prévue de l'aller."""
    out = t.return_of if t.return_of_id else None
    return out.trip.arrives_at if out is not None and out.trip_id else None


def return_targets(t):
    """Voyages du trajet retour (départ = destination de l'aller), après l'arrivée de l'aller."""
    from apps.trips.services import free_seats, remaining_on_sale
    qs = Trip.objects.filter(company=t.company, status=Trip.SCHEDULED, departs_at__gt=timezone.now(),
                             route__from_station=t.from_station, fare_class=t.fare_class).order_by("departs_at")
    earliest = _return_earliest(t)
    if earliest:
        qs = qs.filter(departs_at__gte=earliest)
    return [x for x in qs[:60] if x.route.serves(t.to_station) and remaining_on_sale(x) > 0 and free_seats(x)]
