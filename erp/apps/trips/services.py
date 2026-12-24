"""Voyages (§13.1, §14.2–14.6) : création, règles, cycle de vie, génération,
bilan, transbordement, retardataires, contrôle avant départ."""
from datetime import datetime, timedelta

from apps.tenancy import db as transaction
from django.db.models import Q
from django.utils import timezone

from apps.core.errors import BusinessError, msg
from apps.transport.services import bk_emit, next_number, settings_for
from apps.trips.models import CommissionRule, PredepartureCheck, RoadFeeRule, ScheduleSlot, Trip, TripEvent


def event(trip, kind, note="", user=None, **payload):
    return TripEvent.objects.create(trip=trip, kind=kind, note=note, user=user, payload=payload)


# ─── Sièges ─────────────────────────────────────────────────────────────────
def live_tickets(trip):
    from apps.ticketing.models import Ticket
    return Ticket.objects.filter(trip=trip, status__in=Ticket.LIVE)


def blocked(trip):
    return {int(x) for x in (trip.blocked_seats or [])}


def seat_states(trip, user=None):
    """{n: {"state": free|sold|res|blk|held, "ticket": t}} pour chaque siège du plan."""
    from apps.ticketing.models import SeatHold
    occ = {t.seat_number: t for t in live_tickets(trip) if t.seat_number}
    holds = {h.seat_number: h for h in SeatHold.objects.filter(trip=trip, expires_at__gt=timezone.now())}
    out = {}
    blk = blocked(trip)
    for n in range(1, trip.seats_count + 1):
        t = occ.get(n)
        if t:
            out[n] = {"state": "res" if t.status == "RESERVED" else "sold", "ticket": t}
        elif n in blk:
            out[n] = {"state": "blk", "ticket": None}
        elif n in holds and (user is None or holds[n].user_id != user.pk):
            out[n] = {"state": "held", "ticket": None}
        else:
            out[n] = {"state": "free", "ticket": None}
    return out


def free_seats(trip, user=None):
    return [n for n, s in seat_states(trip, user).items() if s["state"] == "free"]


def next_seat(trip, user=None):
    """Automatic attribution: the lowest free seat, in ascending order."""
    free = free_seats(trip, user)
    return free[0] if free else None


def sold_count(trip):
    return live_tickets(trip).count()


def remaining_on_sale(trip):
    return max(0, trip.seats_on_sale - sold_count(trip))


def layout_rows(trip):
    return trip.seat_layout or (trip.seat_map.layout if trip.seat_map_id else [])


# ─── Règles par critères (§14.4) ────────────────────────────────────────────
def _matches(rule, trip):
    v = trip.vehicle
    values = {"route": trip.route_id, "from_station": trip.route.from_station_id, "to_station": trip.route.to_station_id,
              "fare_class": trip.fare_class_id, "partner": v.partner_id if v else None, "seat_map": trip.seat_map_id,
              "vehicle": trip.vehicle_id}
    for c in rule.CRITERIA:
        want = getattr(rule, c + "_id")
        if want and want != values[c]:
            return False
    return True


def _best(rules, trip):
    ms = [r for r in rules if r.active and _matches(r, trip)]
    ms.sort(key=lambda r: (r.priority, -r.specificity, r.created_at))
    return ms


def commission_rate(trip):
    v = trip.vehicle
    if v is None or v.partner.is_own_fleet:
        return 0
    m = _best(CommissionRule.objects.filter(company=trip.company), trip)
    if m:
        return float(m[0].rate)
    for r in (trip.retention_rate, v.retention_rate, v.partner.retention_rate):
        if r is not None:
            return float(r)
    return 0


def category_commission_rate(trip, kind):
    if kind in trip.revenue_rates:
        return float(trip.revenue_rates[kind])
    v = trip.vehicle
    if not v or v.partner.is_own_fleet:
        return 0
    rules = _best(CommissionRule.objects.filter(company=trip.company), trip)
    if rules:
        return float(rules[0].rate)
    if trip.retention_rate is not None:
        return float(trip.retention_rate)
    specific = getattr(v, {"TICKET": "ticket_retention_rate", "PARCEL": "parcel_retention_rate", "BAGGAGE": "baggage_retention_rate"}[kind], None)
    if specific is not None:
        return float(specific)
    return commission_rate(trip)


def road_fees(trip):
    out = {}
    for r in _best(RoadFeeRule.objects.filter(company=trip.company).select_related("fee_type"), trip):
        out.setdefault(r.fee_type, r.amount)
    return out


def seed_road_fees(trip, user=None):
    from apps.treasury.models import Operation
    from apps.treasury.services import make_operation
    if trip.road_fee_mode != "AUTO" or trip.road_fee_treasury_id is None:
        return []
    Operation.objects.filter(trip=trip, source="ROAD_FEE_AUTO", status=Operation.DRAFT).delete()
    ops = []
    for ftype, amount in road_fees(trip).items():
        ops.append(make_operation(trip.company, kind="EXPENSE", group="TRIP", treasury=trip.road_fee_treasury, amount=amount,
                                  label=f"{ftype.label} · {trip.number}", user=user, source="ROAD_FEE_AUTO",
                                  source_ref=trip.number, trip=trip, vehicle=trip.vehicle, type=ftype,
                                  status=Operation.DRAFT))
    return ops


# ─── Véhicule ───────────────────────────────────────────────────────────────
def check_vehicle(trip, vehicle):
    if vehicle.status != vehicle.IN_SERVICE:
        raise BusinessError("VEHICLE_OUT_OF_SERVICE", field="vehicle")
    if vehicle.has_open_breakdown():
        raise BusinessError("VEHICLE_BROKEN_DOWN", field="vehicle", plaque=vehicle.plate)
    expired = vehicle.expired_documents(timezone.localtime(trip.departs_at).date())
    if expired:
        raise BusinessError("VEHICLE_DOC_EXPIRED", field="vehicle", documents=", ".join(d.get_kind_display() for d in expired))
    clash = Trip.objects.filter(vehicle=vehicle, departs_at__lt=trip.arrives_at, arrives_at__gt=trip.departs_at).exclude(
        status__in=[Trip.CANCELLED, Trip.ARRIVED]).exclude(pk=trip.pk).first()
    if clash:
        raise BusinessError("VEHICLE_OVERLAP", field="vehicle", numero=clash.number, heure=clash.hour)
    # le même jour, le car part de la gare où son voyage précédent l'a amené
    day = timezone.localtime(trip.departs_at).date()
    before = Trip.objects.filter(vehicle=vehicle, arrives_at__lte=trip.departs_at).exclude(status=Trip.CANCELLED) \
        .exclude(pk=trip.pk).select_related("route__to_station").order_by("-arrives_at").first()
    if (before is not None and timezone.localtime(before.arrives_at).date() == day
            and before.route.to_station_id != trip.route.from_station_id):
        raise BusinessError("VEHICLE_ELSEWHERE", field="vehicle", numero=before.number, gare=before.route.to_station.label,
                            heure=timezone.localtime(before.arrives_at).strftime("%H:%M"))


def default_arrival(route, departs_at):
    minutes = max(15, round((route.distance_km or 0) / 58 * 60 / 15) * 15)
    return departs_at + timedelta(minutes=minutes)


def make_code(trip):
    d = timezone.localtime(trip.departs_at)
    vip = "VIP" if trip.fare_class.code.upper() == "VIP" else ""
    return f"{d:%H}H{d:%M}{trip.route.to_station.code}{d:%d%m%y}{vip}"


@transaction.atomic
def save_trip(trip: Trip, is_new, user=None, crew=None, branch=None):
    if trip.arrives_at <= trip.departs_at:
        raise BusinessError("ARRIVAL_BEFORE_DEPARTURE", field="arrives_at")
    sold = 0 if is_new else sold_count(trip)
    plan_changed = is_new or Trip.objects.filter(pk=trip.pk).exclude(seat_map=trip.seat_map).exists()
    if plan_changed:
        if sold and max([t.seat_number or 0 for t in live_tickets(trip)] + [0]) > trip.seat_map.seats_count:
            raise BusinessError("SEATS_BELOW_SOLD", field="seat_map", n=sold)
        trip.seat_layout, trip.seats_count = trip.seat_map.layout, trip.seat_map.seats_count
    blk = {int(x) for x in trip.blocked_seats or [] if str(x).isdigit() and 0 < int(x) <= trip.seats_count}
    taken = sorted(blk & {t.seat_number for t in live_tickets(trip) if t.seat_number}) if not is_new else []
    if taken:
        raise BusinessError("SEAT_BLOCK_SOLD", field="blocked", sieges=", ".join(map(str, taken)))
    trip.blocked_seats = sorted(blk)
    cap = trip.seats_count - len(blk)
    if not is_new:
        before = Trip.objects.filter(pk=trip.pk).values("seats_on_sale", "seats_count", "blocked_seats").first()
        # A trip selling all its places keeps doing so when seats are blocked or unblocked.
        if before and trip.seats_on_sale == before["seats_on_sale"] == before["seats_count"] - len(before["blocked_seats"] or []):
            trip.seats_on_sale = cap
    if not trip.seats_on_sale:
        trip.seats_on_sale = cap
    if trip.seats_on_sale > cap:
        raise BusinessError("SEATS_ON_SALE_MAX", field="seats_on_sale", n=cap)
    if trip.seats_on_sale < sold:
        raise BusinessError("SEATS_BELOW_SOLD", field="seats_on_sale", n=sold)
    vehicle_first_assigned = False
    if trip.vehicle_id:
        prev = None if is_new else Trip.objects.filter(pk=trip.pk).values_list("vehicle_id", flat=True).first()
        vehicle_first_assigned = prev is None and not trip.revenue_rates
        if prev != trip.vehicle_id:
            check_vehicle(trip, trip.vehicle)
    if trip.road_fee_mode == "AUTO" and not trip.road_fee_treasury_id:
        raise BusinessError("REQUIRED", field="road_fee_treasury")
    for field in ("time_band", "voyage_type"):
        value = getattr(trip, field)
        if value and value.company_id != trip.company_id:
            raise BusinessError("PACKAGE_INVALID", detail="Configuration d'une autre société")
    if not trip.voyage_type_id:
        from apps.transport.models import VoyageType
        trip.voyage_type = VoyageType.objects.filter(company=trip.company, active=True, is_default=True).first()
    retention_changed = (not is_new and Trip.objects.filter(pk=trip.pk).exclude(retention_rate=trip.retention_rate).exists())
    if retention_changed:
        trip.revenue_rates = {}
    if (is_new or retention_changed or vehicle_first_assigned) and trip.vehicle_id:
        trip.revenue_rates = {kind: str(category_commission_rate(trip, kind)) for kind in ("TICKET", "PARCEL", "BAGGAGE")}
    if trip.vehicle_id and trip.retention_rate is None:
        trip.retention_rate = trip.vehicle.retention_rate
    if is_new:
        trip.branch = branch or trip.route.from_station.branch
        trip.number = next_number(trip.company, "trip", trip.branch)
    if not trip.code:
        trip.code = make_code(trip)
    trip.save()
    if crew is not None:
        trip.crew.set(crew)
    if is_new or trip.road_fee_mode == "AUTO":
        seed_road_fees(trip, user)
    bk_emit("voyages", "create" if is_new else "edit", obj=trip, label=f"Voyage {trip.number}")
    return trip


def deletable(trip):
    from apps.courier.models import Baggage, Parcel
    from apps.treasury.models import Operation
    if trip.tickets.exists() or Baggage.objects.filter(trip=trip).exists() or Parcel.objects.filter(trip=trip).exists() \
            or Operation.objects.filter(trip=trip).exclude(status=Operation.DRAFT).exists() or trip.checks.exists():
        return False, msg("TRIP_HAS_ACTIVITY")
    return True, ""


# ─── Cycle de vie (§13.1) ───────────────────────────────────────────────────
def _need(trip, *states):
    if trip.status not in states:
        raise BusinessError("TRIP_NOT_OPEN", statut=trip.display_status_label.lower())


def _sms_passengers(trip, event_code, extra):
    from apps.sms.services import queue_event
    for t in live_tickets(trip).filter(status__in=["PAID", "RESERVED"]):
        queue_event(trip.company, event_code, t.passenger_name, t.phone,
                    dict(extra, ticket=t.number, voyage=trip.number, destination=t.to_station.short,
                         date=f"{trip.local_departure:%d/%m/%Y}", heure=trip.hour, siege=t.seat_number or ""), t.number)


@transaction.atomic
def delay(trip, note, user=None):
    _need(trip, Trip.SCHEDULED)
    import re
    m = re.search(r"\d+", note or "")
    trip.delay_minutes = int(m.group()) if m else 15
    trip.delay_reason = note
    trip.save(update_fields=["delay_minutes", "delay_reason"])
    event(trip, "LATE", note, user)
    _sms_passengers(trip, "TRIP_LATE", {"minutes": trip.delay_minutes})
    bk_emit("voyages", "update", obj=trip, label=f"Mis en retard · {note}")


@transaction.atomic
def on_time(trip, note="", user=None):
    if trip.status == Trip.SUSPENDED:
        trip.status = Trip.SCHEDULED
    elif not trip.is_delayed:
        raise BusinessError("STATUS_INCOMPATIBLE")
    trip.delay_minutes, trip.delay_reason = None, ""
    trip.save(update_fields=["status", "delay_minutes", "delay_reason"])
    bk_emit("voyages", "update", obj=trip, label="Remis en attente")


def start_guards(trip):
    st = settings_for(trip.company)
    if not trip.vehicle_id:
        raise BusinessError("NO_VEHICLE")
    if trip.vehicle.status != trip.vehicle.IN_SERVICE:
        raise BusinessError("VEHICLE_OUT_OF_SERVICE")
    if trip.vehicle.has_open_breakdown():
        raise BusinessError("VEHICLE_BROKEN_DOWN", plaque=trip.vehicle.plate)
    if st.driver_required and not any(c.is_driver for c in trip.crew.filter(status="ACTIVE").select_related("crew_type")):
        raise BusinessError("NO_DRIVER")
    expired = trip.vehicle.expired_documents()
    if expired:
        raise BusinessError("VEHICLE_DOC_EXPIRED", documents=", ".join(d.get_kind_display() for d in expired))
    last = trip.checks.first()
    if last is None and st.predeparture_check_required:
        raise BusinessError("CHECK_MISSING")
    if last is not None and last.verdict != PredepartureCheck.COMPLIANT and not last.forced:
        raise BusinessError("CHECK_NON_COMPLIANT", items=", ".join(last.blocking_items))


@transaction.atomic
def start(trip, note="", user=None):
    from apps.courier.models import Baggage
    from apps.treasury.models import Operation
    from apps.treasury.services import validate_operation
    _need(trip, Trip.SCHEDULED)
    start_guards(trip)
    from apps.ticketing.services import require_valid_ticket
    for ticket in live_tickets(trip).filter(status="PAID"):
        require_valid_ticket(ticket)
    boarded = live_tickets(trip).filter(status="PAID").update(status="BOARDED")
    no_show = 0
    for t in live_tickets(trip).filter(status="RESERVED"):
        t.status = "NO_SHOW"
        t.save(update_fields=["status"])
        no_show += 1
    for b in Baggage.objects.filter(trip=trip, status=Baggage.REGISTERED):
        b.status = Baggage.LOADED
        b.save(update_fields=["status"])
    for op in Operation.objects.filter(trip=trip, status=Operation.DRAFT, source="ROAD_FEE_AUTO"):
        try:
            validate_operation(op, user, check_manager=False)
        except BusinessError as e:
            event(trip, "ROAD_FEE_PENDING", f"{op.label} : {e.message}", user)
    trip.status, trip.started_at = Trip.DEPARTED, timezone.now()
    trip.save(update_fields=["status", "started_at"])
    from apps.ticketing.models import Ticket
    Ticket.objects.filter(trip=trip, status="BOARDED").update(updated_at=timezone.now())
    event(trip, "STARTED", f"{boarded} embarqué(s), {no_show} non-partant(s)", user)
    bk_emit("voyages", "open", obj=trip, label=f"Démarré · {boarded} embarqué(s), {no_show} non-partant(s)")


@transaction.atomic
def suspend(trip, note, user=None):
    _need(trip, Trip.SCHEDULED, Trip.DEPARTED)
    trip.status, trip.suspension_reason = Trip.SUSPENDED, note
    trip.save(update_fields=["status", "suspension_reason"])
    event(trip, "SUSPENDED", note, user)
    bk_emit("voyages", "suspend", obj=trip, label=f"Suspendu · {note}")


@transaction.atomic
def arrive(trip, note="", user=None):
    from apps.courier.models import Baggage
    _need(trip, Trip.DEPARTED)
    for b in Baggage.objects.filter(trip=trip, status=Baggage.LOADED):
        b.status = Baggage.ARRIVED
        b.save(update_fields=["status"])
    trip.status, trip.arrived_at = Trip.ARRIVED, timezone.now()
    trip.save(update_fields=["status", "arrived_at"])
    event(trip, "ARRIVED", note, user)
    bk_emit("voyages", "close", obj=trip, label="Arrivé")


@transaction.atomic
def cancel(trip, note, user=None):
    from apps.courier.models import Baggage, Parcel
    from apps.courier.services import parcel_event
    from apps.treasury.models import Operation
    _need(trip, Trip.SCHEDULED, Trip.SUSPENDED)
    _sms_passengers(trip, "TRIP_CANCELLED", {})
    for t in live_tickets(trip):
        t.status, t.cancellation_reason, t.penalty_amount = "CANCELLED", "Voyage annulé", 0
        t.save(update_fields=["status", "cancellation_reason", "penalty_amount"])
        from apps.ticketing.services import reverse_points
        reverse_points(t, user)
        from apps.ticketing.models import Ticket
        Ticket.objects.filter(return_of=t, status__in=Ticket.LIVE).update(
            status=Ticket.CANCELLED, cancellation_reason="Annulation de l'aller", penalty_amount=0)
    Baggage.objects.filter(trip=trip, status__in=[Baggage.REGISTERED, Baggage.LOADED]).update(status=Baggage.CANCELLED)
    for p in Parcel.objects.filter(trip=trip, status=Parcel.SHIPPED):
        p.status, p.trip = Parcel.REGISTERED, None
        p.save(update_fields=["status", "trip"])
        parcel_event(p, "UNLOADED", f"Voyage {trip.number} annulé", user)
    Operation.objects.filter(trip=trip, status=Operation.DRAFT).update(status=Operation.INVALIDATED,
                                                                       invalidation_reason="Voyage annulé")
    trip.status, trip.cancellation_reason, trip.cancelled_at = Trip.CANCELLED, note, timezone.now()
    trip.save(update_fields=["status", "cancellation_reason", "cancelled_at"])
    event(trip, "CANCELLED", note, user)
    bk_emit("voyages", "cancel", obj=trip, label=f"Annulé · {note}")


# ─── Génération (§14.2) ─────────────────────────────────────────────────────
def generation_plan(company, date_from, date_to, route=None, fare_class=None):
    if date_to < date_from:
        raise BusinessError("ARRIVAL_BEFORE_DEPARTURE")
    if (date_to - date_from).days > 62:
        raise BusinessError("PACKAGE_INVALID", detail="période limitée à 62 jours")
    slots = ScheduleSlot.objects.filter(company=company, status="ACTIVE").select_related("route", "fare_class", "seat_map")
    if route:
        slots = slots.filter(route=route)
    if fare_class:
        slots = slots.filter(fare_class=fare_class)
    tz = timezone.get_current_timezone()
    out, skipped = [], 0
    d = date_from
    while d <= date_to:
        for s in slots:
            if (s.valid_from and d < s.valid_from) or (s.valid_to and d > s.valid_to):
                continue
            if d.isoweekday() not in [int(x) for x in s.weekdays or []]:
                continue
            dep = timezone.make_aware(datetime.combine(d, s.departs_at), tz)
            exists = Trip.objects.filter(company=company, route=s.route, fare_class=s.fare_class, departs_at=dep).exclude(
                status=Trip.CANCELLED).exists()
            if exists:
                skipped += 1
            else:
                arr_day = d + timedelta(days=1) if s.arrives_at <= s.departs_at else d
                out.append((s, dep, timezone.make_aware(datetime.combine(arr_day, s.arrives_at), tz)))
        d += timedelta(days=1)
    return out, skipped


@transaction.atomic
def generate(company, date_from, date_to, user, route=None, fare_class=None, status_mode="MANUAL"):
    plan, skipped = generation_plan(company, date_from, date_to, route, fare_class)
    st = settings_for(company)
    created, warnings = [], []
    for s, dep, arr in plan:
        t = Trip(company=company, route=s.route, fare_class=s.fare_class, schedule_slot=s, seat_map=s.seat_map,
                 departs_at=dep, arrives_at=arr, time_band=s.time_band, voyage_type=s.voyage_type, status_mode=status_mode,
                 reservations_allowed=st.unpaid_reservations_per_trip)
        if s.vehicle_id:
            try:
                t.vehicle = s.vehicle
                check_vehicle(t, s.vehicle)
            except BusinessError as e:
                t.vehicle = None
                warnings.append(f"{s} {dep:%d/%m} : {e.message}")
        save_trip(t, True, user, crew=list(s.crew.all()))
        event(t, "GENERATED", "Généré depuis la planification", user)
        created.append(t)
    return created, skipped, warnings


# ─── Bilan du voyage (§14.5) et partenaires (§14.13) ────────────────────────
def ledger(trip):
    from apps.courier.models import Baggage, Parcel
    from apps.treasury.models import Operation, Payment
    tickets = sum(t.paid_amount - t.refunded_amount for t in trip.tickets.all())
    baggage = sum(Payment.objects.filter(baggage__trip=trip).values_list("amount", flat=True))
    parcels = sum(Payment.objects.filter(parcel__trip=trip).values_list("amount", flat=True))
    ops = list(Operation.objects.filter(trip=trip).exclude(source="REVERSAL").select_related("treasury").order_by("date"))
    other = sum(o.amount for o in ops if o.kind == "RECEIPT" and o.status == "VALIDATED")
    baggage -= sum(o.amount for o in ops if o.source == "REFUND" and o.status == "VALIDATED"
                   and o.type_id and o.type.code == "REMBBAG")
    fees = sum(o.amount for o in ops if o.kind == "EXPENSE" and o.group != "REFUND"
               and o.status in ("VALIDATED", "DRAFT"))
    gross = tickets + baggage + parcels + other
    rate = commission_rate(trip)
    commission = round((tickets * category_commission_rate(trip, "TICKET") +
                        baggage * category_commission_rate(trip, "BAGGAGE") +
                        parcels * category_commission_rate(trip, "PARCEL") + other * rate) / 100)
    own = trip.vehicle is None or trip.vehicle.partner.is_own_fleet
    return {"tickets": tickets, "baggage": baggage, "parcels": parcels, "other": other, "gross": gross, "fees": fees,
            "rate": rate, "category_rates": {kind: category_commission_rate(trip, kind) for kind in ("TICKET", "BAGGAGE", "PARCEL")}, "commission": commission, "own_fleet": own,
            "partner_net": 0 if own else gross - commission - fees, "result": gross - fees if own else commission,
            "ops": ops}


def partner_balance(partner):
    from apps.treasury.models import Operation
    total = 0
    for t in Trip.objects.filter(vehicle__partner=partner, status=Trip.ARRIVED):
        total += ledger(t)["partner_net"]
    vehicle_exp = Operation.objects.filter(vehicle__partner=partner, group="VEHICLE", kind="EXPENSE", status="VALIDATED") \
        .exclude(source="REVERSAL")
    payouts = Operation.objects.filter(partner=partner, status="VALIDATED").exclude(source="REVERSAL")
    return total - sum(o.amount for o in vehicle_exp) - sum(o.amount for o in payouts)


# ─── Transbordement, retardataires, libération (§13.2, §14.8) ──────────────
@transaction.atomic
def transfer(src, tgt, ticket_ids, move_bags, user):
    from apps.courier.models import Baggage, Parcel
    from apps.courier.services import parcel_event
    if src.status not in (Trip.SCHEDULED, Trip.SUSPENDED, Trip.DEPARTED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if tgt.pk == src.pk or tgt.route_id != src.route_id or tgt.status != Trip.SCHEDULED:
        raise BusinessError("NO_TARGET_TRIP")
    tickets = list(live_tickets(src).filter(pk__in=ticket_ids).exclude(status="NO_SHOW"))
    free = free_seats(tgt)[:max(0, remaining_on_sale(tgt))]
    if len(tickets) > len(free):
        raise BusinessError("NOT_ENOUGH_SEATS", n=len(free))
    # chaque passager garde son siège s'il est libre sur le voyage cible ; les autres prennent les sièges restants
    keep = {t.pk: t.seat_number for t in tickets if t.seat_number in free}
    if len(set(keep.values())) != len(keep):
        keep = {}
    rest = [x for x in free if x not in keep.values()]
    seats = [keep[t.pk] if t.pk in keep else rest.pop(0) for t in tickets]
    for t, seat in zip(tickets, seats):
        note = f"Transbordé de {src.number} (siège {t.seat_number}) vers {tgt.number} (siège {seat})"
        t.trip, t.seat_number = tgt, seat
        if t.status == "BOARDED":
            t.status = "PAID"
        t.save(update_fields=["trip", "seat_number", "status"])
        bk_emit("billets", "update", obj=t, label=note)
        if move_bags:
            Baggage.objects.filter(ticket=t).exclude(status__in=["WITHDRAWN", "CANCELLED"]).update(trip=tgt)
    if move_bags:
        for p in Parcel.objects.filter(trip=src, status=Parcel.SHIPPED):
            p.trip = tgt
            p.save(update_fields=["trip"])
            parcel_event(p, "TRANSFERRED", f"Transbordé vers {tgt.number}", user, trip=tgt)
    event(src, "TRANSFER_OUT", f"{len(tickets)} passager(s) vers {tgt.number}", user)
    event(tgt, "TRANSFER_IN", f"{len(tickets)} passager(s) de {src.number}", user)
    return len(tickets)


@transaction.atomic
def latecomers(trip, ticket_ids, action, user):
    n = 0
    for t in live_tickets(trip).filter(pk__in=ticket_ids, status__in=["PAID", "RESERVED"]):
        if action == "no_show":
            t.status = "NO_SHOW"
            t.save(update_fields=["status"])
            bk_emit("billets", "update", obj=t, label="Déclaré non-partant")
        else:
            t.is_late = True
            t.save(update_fields=["is_late"])
            bk_emit("billets", "update", obj=t, label="Marqué retardataire")
        n += 1
    event(trip, "LATECOMERS", f"{n} billet(s) · {action}", user)
    return n


@transaction.atomic
def release_unpaid(trip, user=None):
    from apps.ticketing.models import Ticket
    n = 0
    for t in live_tickets(trip).filter(status=Ticket.RESERVED):
        if t.paid_amount < t.amount:
            t.status, t.cancellation_reason = "CANCELLED", "Libération automatique"
            t.save(update_fields=["status", "cancellation_reason"])
            bk_emit("billets", "cancel", obj=t, label="Siège libéré (réservation non payée)", user=user)
            n += 1
    if n:
        event(trip, "SEATS_RELEASED", f"{n} siège(s) libéré(s)", user)
    return n


# ─── Contrôle avant départ (§14.6) ──────────────────────────────────────────
CHECK_SECTIONS = [
    ("Équipage", "user", [("alcool", "Consommation d'alcool", "yn"), ("tabac", "Tabac pendant le service", "yn"),
                          ("stup", "Stupéfiants", "yn"), ("medic", "Médicaments incompatibles avec la conduite", "yn")]),
    ("Documents de bord", "doc", [("REGISTRATION", "Carte grise", "doc"), ("INSURANCE", "Assurance", "doc"),
                                  ("INSPECTION", "Visite technique", "doc"), ("BLUE_CARD", "Carte bleue", "doc")]),
    ("Freins", "stop", [("fstat", "Frein de stationnement", "bmb"), ("fprin", "Frein principal", "bmb"),
                        ("fsec", "Frein de secours", "bmb")]),
    ("Roues et outillage", "wheel", [("roues", "Roues montées", "bmb"), ("rsec", "Roue de secours", "bm"),
                                     ("cle", "Clé de roue", "pa"), ("cric", "Cric et manivelle", "pa"),
                                     ("cale", "Cale métallique", "pa")]),
    ("Équipements", "case", [("pharma", "Boîte à pharmacie complète", "pa"), ("outils", "Caisse à outils", "pa"),
                             ("triangle", "Triangle de signalisation", "pa")]),
    ("Feux", "sun", [("fpos", "Feux de position", "bm"), ("froute", "Feux de route", "bmb"), ("fdir", "Clignotants", "bmb"),
                     ("fgab", "Feux de gabarit", "bm")]),
    ("Habitacle", "bus", [("sieges", "Salubrité des sièges", "bm"), ("ceint", "Ceintures de sécurité", "bmb"),
                          ("pb", "Pare-brise avant", "bmb"), ("lun", "Lunette arrière", "bm"),
                          ("retro", "Rétroviseurs latéraux", "bmb"), ("chev", "Chevrons avant et arrière", "bm")]),
]
CHECK_OPTIONS = {"yn": ["Non", "Oui"], "doc": ["Valide", "Expiré"], "bm": ["Bon", "Mauvais"], "bmb": ["Bon", "Mauvais"],
                 "pa": ["Présent", "Absent"]}
BLOCKING_KINDS = ("yn", "doc", "bmb")


def document_states(trip):
    """État de chaque document de bord selon le registre (le registre l'emporte)."""
    out = {}
    if not trip.vehicle_id:
        return out
    day = timezone.localtime(trip.departs_at).date()
    for d in trip.vehicle.documents.all():
        out[d.kind] = {"ok": not d.expires_on or d.expires_on >= day, "expires": d.expires_on}
    return out


def default_items(trip):
    docs = document_states(trip)
    items = {}
    for _t, _i, rows in CHECK_SECTIONS:
        for k, _l, kind in rows:
            if kind == "doc":
                items[k] = "Valide" if docs.get(k, {}).get("ok") else "Expiré"
            else:
                items[k] = CHECK_OPTIONS[kind][0]
    return items


def evaluate(trip, items):
    docs = document_states(trip)
    blocking, warnings, clean = [], [], {}
    for _t, _i, rows in CHECK_SECTIONS:
        for k, label, kind in rows:
            v = items.get(k, CHECK_OPTIONS[kind][0])
            if v not in CHECK_OPTIONS[kind]:
                v = CHECK_OPTIONS[kind][0]
            if kind == "doc" and not docs.get(k, {}).get("ok"):
                v = "Expiré"  # le registre l'emporte
            clean[k] = v
            if v != CHECK_OPTIONS[kind][0]:
                (blocking if kind in BLOCKING_KINDS else warnings).append(label)
    if not trip.vehicle_id:
        blocking.insert(0, "Aucun véhicule affecté")
    return clean, blocking, warnings


@transaction.atomic
def save_check(trip, items, user, then_start=False):
    clean, blocking, warnings = evaluate(trip, items)
    c = PredepartureCheck.objects.create(trip=trip, items=clean, blocking_items=blocking, warning_items=warnings,
                                         verdict=PredepartureCheck.NON_COMPLIANT if blocking else PredepartureCheck.COMPLIANT,
                                         checked_by=user)
    bk_emit("controle", "valid", obj=trip, label=f"Contrôle avant départ : {c.get_verdict_display()}"
            + (f" ({', '.join(blocking)})" if blocking else ""))
    if then_start and not blocking:
        start(trip, user=user)
    return c


# ─── Automatismes (tâche planifiée) ─────────────────────────────────────────
def run_auto_transitions(now=None):
    now = now or timezone.now()
    done = []
    for t in Trip.objects.filter(status_mode="AUTO", status=Trip.SCHEDULED, departs_at__lte=now):
        st = settings_for(t.company)
        delay = timedelta(minutes=st.late_tolerance_minutes) if st.departure_delay_hours is None else timedelta(hours=float(st.departure_delay_hours))
        if t.departs_at + delay <= now:
            try:
                start(t)
                done.append((t, "start"))
            except BusinessError as e:
                if not t.is_delayed:
                    t.delay_minutes, t.delay_reason = st.late_tolerance_minutes, e.message
                    t.save(update_fields=["delay_minutes", "delay_reason"])
                    done.append((t, "late"))
    for t in Trip.objects.filter(status_mode="AUTO", status=Trip.DEPARTED, arrives_at__lte=now):
        st = settings_for(t.company)
        if t.arrives_at + timedelta(hours=float(st.arrival_delay_hours)) > now:
            continue
        arrive(t)
        done.append((t, "arrive"))
    for t in Trip.objects.filter(status=Trip.SCHEDULED, departs_at__gt=now):
        st = settings_for(t.company)
        if t.departs_at - timedelta(minutes=st.release_unpaid_minutes) <= now:
            release_unpaid(t)
    return done
