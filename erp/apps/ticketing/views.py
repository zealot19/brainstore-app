"""G-Booking › Billetterie › Vente de billets (guichet), verrous de siège, recherche client."""
from datetime import timedelta, date as Date

from django.core.exceptions import ValidationError
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.ticketing import services as svc
from apps.ticketing.models import ID_TYPES, Ticket
from apps.transport.models import FareClass, Route, Station
from apps.transport.services import fare_amount, resolve_fare, settings_for
from apps.transport.scope import scope, trip_scope
from apps.treasury.models import Treasury
from apps.treasury.services import open_session, totals, user_desks
from apps.trips.models import Trip
from apps.trips.screens import seat_rows
from apps.trips.services import free_seats, live_tickets, remaining_on_sale
from apps.ui.crud import done, fail, uid

DAYS = ["Aujourd'hui", "Demain", "Après-demain"]


@require_priv("BOOKING.vente.sell")
def sale(request):
    c, g = request.company, request.GET
    st = settings_for(c)
    from apps.transport.scope import departure_stations, destinations_from, routes_from
    departures = departure_stations(request)
    asked = next((r for r in Route.objects.filter(company=c, active=True, pk=uid(g.get("route")))), None) if g.get("route") else None
    departure = next((s for s in departures if str(s.pk) == g.get("dep")), None) or \
        next((s for s in departures if asked and s.pk == asked.from_station_id), None) or (departures[0] if departures else None)
    routes = routes_from(request, departure)
    classes = list(FareClass.objects.filter(company=c, active=True))
    route = routes[0] if routes else None
    cls = next((x for x in classes if str(x.pk) == g.get("cls")), classes[0] if classes else None)
    tt = g.get("tt", "ONE_WAY") if g.get("tt") in ("ONE_WAY", "RETURN") else "ONE_WAY"
    day = int(g.get("day", 0)) if g.get("day", "0").isdigit() and int(g.get("day", 0)) < 3 else 0
    try:
        travel_date = Date.fromisoformat(g.get('date',''))
    except ValueError:
        travel_date = timezone.localdate() + timedelta(days=day)
    desks = list(user_desks(request.user))
    desk = next((d for d in desks if str(d.pk) == g.get("desk")), None) or \
        next((d for d in desks if open_session(d) and open_session(d).cashier_id == request.user.pk), None) or \
        (desks[0] if desks else None)
    ctx = {"routes": routes, "classes": classes, "route": route, "cls": cls, "tt": tt, "day": day, "days": DAYS,
           "departures": departures, "departure": departure,
           "desks": desks, "desk": desk, "id_types": ID_TYPES, "settings": st}
    from apps.treasury.services import payment_choices, payment_method, requires_payment
    ctx['payment_methods'] = [{'code':code,'label':label,'required':requires_payment(c,code),
                             'mode':getattr(payment_method(c,code),'mode',code)} for code,label in payment_choices(c)]
    ctx['date'] = travel_date
    if route is None or cls is None:
        if g.get('format') == 'json':
            return JsonResponse({'trip':'','trips':[],'seats':[],'destinations':[],'price':0,
                                 'error':'Aucun trajet ne part de votre agence' if departure is None or route is None else 'Configuration incomplète'})
        return render(request, "ticketing/sale.html", ctx)
    dests = destinations_from(routes)
    dest = next((s for s in dests if str(s.pk) == g.get("dest")), None) or \
        (asked.to_station if asked and any(s.pk == asked.to_station_id for s in dests) else dests[0])
    serving = [r for r in routes if r.serves(dest)]
    date = travel_date
    trips = list(trip_scope(Trip.objects.filter(company=c, route__in=serving, fare_class=cls, departs_at__date=date), request)
                 .select_related("vehicle", "route").order_by("departs_at"))
    for t in trips:
        t.free_n = min(len(free_seats(t, request.user)), remaining_on_sale(t))
        t.sellable = t.status == Trip.SCHEDULED and t.free_n > 0
    trip = next((t for t in trips if str(t.pk) == g.get("trip")), None) or next((t for t in trips if t.sellable), None)
    route = trip.route if trip else (serving[0] if serving else route)
    ctx["route"] = route
    fare, price, transit, fare_error = None, 0, 0, ""
    try:
        fare = resolve_fare(route, dest, cls, tt, on=date)
        price, transit = fare_amount(fare, route, dest)
    except BusinessError as e:
        fare_error = e.message
    # Return chosen now (dated) or later (open return, valid N days in Transvia settings).
    rmode = "DATED" if g.get("rmode") == "DATED" else "OPEN"
    try:
        rdate = Date.fromisoformat(g.get("rdate", ""))
    except ValueError:
        rdate = date
    return_trips, return_trip = [], None
    if tt == "RETURN" and rmode == "DATED" and trip:
        back = trip_scope(Trip.objects.filter(company=c, status=Trip.SCHEDULED, fare_class=cls, departs_at__date=rdate,
                                              departs_at__gte=trip.arrives_at, route__from_station=dest), request)
        return_trips = [x for x in back.select_related("vehicle", "route").order_by("departs_at")
                        if x.route.serves(trip.route.from_station) and remaining_on_sale(x) > 0 and free_seats(x, request.user)]
        return_trip = next((x for x in return_trips if str(x.pk) == g.get("rtrip")), return_trips[0] if return_trips else None)
    session = open_session(desk) if desk else None
    t_tot = totals(session) if session else None
    ctx.update(dests=dests, dest=dest, date=date, trips=trips, trip=trip, fare=fare, price=price, transit=transit,
               fare_error=fare_error, session=session, totals=t_tot,
               rows=seat_rows(trip, request.user) if trip else None,
               sold=live_tickets(trip).count() if trip else 0,
               reserved=live_tickets(trip).filter(status="RESERVED").count() if trip else 0,
               printed=scope(Ticket.objects.filter(company=c), request).filter(pk=uid(g.get("printed"))).first() if g.get("printed") else None,
               change=g.get("change"))
    from apps.documents.models import PrintSettings
    ctx['appearance'] = PrintSettings.objects.filter(company=c).first()
    data = {'trip':str(trip.pk) if trip else '',
            'trips':[{'id':str(t.pk),'label':f'{t.hour} · {t.route.code} · {t.vehicle.plate if t.vehicle_id else "Véhicule à affecter"} · {t.number} · {t.free_n} places',
                      'disabled':not t.sellable} for t in trips],
            'destinations':[{'id':str(s.pk),'label':s.short} for s in dests],
            'destination':str(dest.pk),'seats':free_seats(trip,request.user)[:max(0,remaining_on_sale(trip))] if trip else [],
            'price':price,'error':fare_error,'session':session.number if session else '',
            'auto':bool(trip and trip.seat_assignment == 'AUTO'),
            'return_trips':[{'id':str(x.pk),'label':f'{x.hour} · {x.route.code} · {x.number}'} for x in return_trips],
            'return_trip':str(return_trip.pk) if return_trip else '','rdate':rdate.isoformat(),
            'return_validity':st.return_validity_days,
            'hold_url':reverse('ticketing:hold',args=[trip.pk]) if trip else ''}
    ctx['sale_data'] = data
    if g.get('format') == 'json':
        return JsonResponse(data)
    return render(request, "ticketing/sale.html", ctx)


def _return_trip(request, p):
    if p.get("rmode") != "DATED":
        return None
    back = trip_scope(Trip.objects.filter(company=request.company), request).filter(pk=uid(p.get("rtrip"))).first()
    if back is None:
        raise BusinessError("NO_TARGET_TRIP")
    return back


@require_POST
@require_priv("BOOKING.vente.sell")
def sell(request):
    c, p = request.company, request.POST
    trip = get_object_or_404(trip_scope(Trip.objects.filter(company=c), request), pk=uid(p.get("trip")))
    dest = get_object_or_404(Station, company=c, pk=uid(p.get("dest")))
    desk = Treasury.objects.filter(company=c, pk=uid(p.get("desk"))).first()
    reserve = p.get("reserve") == "1"
    def amount(value):
        if not value:
            return None
        parsed = int("".join(value.split()))
        if parsed < 0:
            raise ValueError("negative amount")
        return parsed
    if reserve and not request.user.has_priv("BOOKING.vente.reserve"):
        return fail(request, "Vous n'avez pas le droit de réserver sans paiement")
    from apps.transport.scope import departure_stations
    if trip.route.from_station_id not in {s.pk for s in departure_stations(request)}:
        return fail(request, "Ce voyage part d'une autre agence : vendez-le depuis l'agence de départ", status=403)
    try:
        t, change = svc.sell(user=request.user, trip=trip, seat=p.get("seat"), to_station=dest, trip_type=p.get("tt", "ONE_WAY"),
                             passenger={"name": p.get("name", ""), "phone": p.get("phone", ""), "id_type": p.get("id_type", "CNI"),
                                        "id_number": p.get("id_number", "")},
                             payment_mode=p.get("mode", "CASH"), treasury=desk,
                             amount_received=amount(p.get("received")), reserve=reserve,
                             advance=amount(p.get("advance")) or 0,
                             payment_ref=p.get("ref", ""), branch=getattr(request, "branch", None),
                             return_trip=_return_trip(request, p) if p.get("tt") == "RETURN" else None)
    except BusinessError as e:
        return JsonResponse({"error": e.message, "field": e.field}, status=409)
    except ValidationError as error:
        return JsonResponse({"error": "; ".join(error.messages), "field": "phone"}, status=422)
    except (ValueError, TypeError, OverflowError):
        return JsonResponse({"error": "Siège ou montant invalide"}, status=409)
    back = request.META.get("HTTP_REFERER") or reverse("ticketing:sale")
    from urllib.parse import urlencode, urlparse, parse_qsl, urlunparse
    u = urlparse(back)
    q = dict(parse_qsl(u.query))
    q.pop("route", None)
    q.update(trip=str(trip.pk), desk=str(desk.pk) if desk else "", dep=str(trip.route.from_station_id),
             cls=str(trip.fare_class_id), dest=str(t.to_station_id), tt=t.trip_type,
             date=trip.local_departure.date().isoformat())
    q.pop("change", None)
    q.pop("printed", None)
    if p.get("print") == "on":
        q["printed"] = str(t.pk)
    if change is not None and change > 0:
        q["change"] = str(change)
    text = f"{'Réservé' if t.status == 'RESERVED' else 'Vendu'} · {t.number} · siège {t.seat_number}"
    if change:
        text += f" · monnaie {change:,} XAF".replace(",", " ")
    return done(request, urlunparse(u._replace(query=urlencode(q))), text, "ticket")


@require_POST
@require_priv("BOOKING.vente.sell")
def hold(request, trip_id):
    trip = get_object_or_404(trip_scope(Trip.objects.filter(company=request.company), request), pk=trip_id)
    seat = request.POST.get("seat")
    try:
        if request.POST.get("release"):
            svc.release_hold(trip, int(seat), request.user)
            return JsonResponse({"ok": True})
        h = svc.hold_seat(trip, int(seat), request.user)
    except (BusinessError, ValueError, TypeError, OverflowError) as e:
        return JsonResponse({"ok": False, "error": getattr(e, "message", "Siège invalide")}, status=409)
    return JsonResponse({"ok": True, "expires": h.expires_at.isoformat()})


@require_priv("BOOKING.vente.sell", "BOOKING.bagages.create", "BOOKING.colis.create", any_of=True)
def customer_search(request):
    """Clients existants pour la saisie : fiches clients (points de fidélité), puis
    voyageurs, expéditeurs et destinataires déjà enregistrés dans le périmètre."""
    import re
    from django.db.models import Q
    from apps.courier.models import Baggage, Parcel
    from apps.ticketing.models import Customer
    from apps.transport.scope import arrival_scope, baggage_scope
    q = " ".join(request.GET.get("q", "").split())[:60]
    digits = re.sub(r"\D", "", q)
    if len(q.replace(" ", "")) < 2:
        return JsonResponse({"results": []})
    limit, rows, seen = 8, [], set()

    def match(name, phone):
        cond = Q(**{f"{name}__icontains": q})
        return cond | Q(**{f"{phone}__contains": digits}) if len(digits) >= 3 else cond

    def add(name, phone, **extra):
        key = re.sub(r"\D", "", phone or "")[-9:] or name.upper()
        if not name or key in seen or len(rows) >= limit:
            return
        seen.add(key)
        rows.append({"name": name, "phone": phone or "", "id_type": "", "id_number": "", "code": "", "points": None,
                     "gift": False, **extra})

    st = settings_for(request.company)
    from apps.transport.services import loyalty_for
    gift_at = loyalty_for(request.company).points_for_gift if st.loyalty_enabled else None
    for c in Customer.objects.filter(company=request.company).filter(match("name", "phone")).order_by("name")[:limit]:
        add(c.name, c.phone, id_type=c.id_type, id_number=c.id_number, code=c.code,
            points=c.points if st.loyalty_enabled else None, gift=bool(gift_at and c.points >= gift_at))
    parcels = arrival_scope(Parcel.objects.filter(company=request.company), request).order_by("-created_at")
    for p in parcels.filter(match("sender_name", "sender_phone")).values("sender_name", "sender_phone", "sender_id_type", "sender_id_number")[:20]:
        add(p["sender_name"], p["sender_phone"], id_type=p["sender_id_type"], id_number=p["sender_id_number"])
    for p in parcels.filter(match("recipient_name", "recipient_phone")).values("recipient_name", "recipient_phone", "recipient_id_number")[:20]:
        add(p["recipient_name"], p["recipient_phone"], id_number=p["recipient_id_number"])
    bags = baggage_scope(Baggage.objects.filter(company=request.company), request).order_by("-created_at")
    for b in bags.filter(match("owner_name", "phone")).values("owner_name", "phone")[:20]:
        add(b["owner_name"], b["phone"])
    return JsonResponse({"results": rows})


@require_priv("BOOKING.vente.sell")
def customer_lookup(request):
    cu = svc.lookup_customer(request.company, request.GET.get("phone", ""))
    if cu is None:
        return JsonResponse({"found": False})
    st = settings_for(request.company)
    return JsonResponse({"found": True, "name": cu.name, "code": cu.code, "points": cu.points, "id_type": cu.id_type,
                         "id_number": cu.id_number, "gift": cu.points >= st.points_for_gift})


def ticket_print(request, pk):
    if not (request.user.has_priv("BOOKING.billets.reprint") or request.user.has_priv("BOOKING.vente.sell")):
        raise Http404
    t = get_object_or_404(scope(Ticket.objects.select_related("trip", "trip__vehicle", "from_station", "to_station", "fare_class"), request),
                          company=request.company, pk=pk)
    from apps.documents.printing import print_settings
    session = t.payments.order_by("at").first()
    return render(request, "ticketing/ticket_print.html", {"t": t, "settings": request.company.settings,
                                                           "bk": settings_for(request.company), "appearance": print_settings(request.company),
                                                           "session": session.session if session else None,
                                                           "duplicate": request.GET.get("dup") == "1"})


@require_priv("BOOKING.billets.read")
def returns(request):
    """Billetterie › Retours : retours ouverts à planifier, planifiés, effectués, expirés ou annulés."""
    from django.db.models import Q
    from apps.transport.scope import ticket_scope
    now = timezone.now()
    base = ticket_scope(Ticket.objects.filter(company=request.company, is_return_leg=True), request)
    live = list(Ticket.LIVE)
    states = {
        "OPEN": Q(trip__isnull=True, status__in=live) & (Q(expires_at__isnull=True) | Q(expires_at__gt=now)),
        "BOOKED": Q(trip__isnull=False, status__in=[Ticket.RESERVED, Ticket.PAID, Ticket.NO_SHOW],
                    trip__status__in=[Trip.SCHEDULED, Trip.SUSPENDED]),
        "DONE": Q(trip__isnull=False) & (Q(status=Ticket.BOARDED) | Q(status__in=live, trip__status__in=[Trip.DEPARTED, Trip.ARRIVED])),
        "EXPIRED": Q(trip__isnull=True, status__in=live, expires_at__lte=now),
        "CANCELLED": Q(status__in=[Ticket.CANCELLED, Ticket.REFUNDED]),
    }
    current = request.GET.get("etat") if request.GET.get("etat") in states else "OPEN"
    q = request.GET.get("q", "").strip()
    qs = base.filter(states[current])
    if q:
        qs = qs.filter(Q(number__icontains=q) | Q(passenger_name__icontains=q) | Q(phone__icontains=q) | Q(return_of__number__icontains=q))
    rows = list(qs.select_related("trip", "trip__vehicle", "return_of", "return_of__trip", "from_station", "to_station", "fare_class")
                .order_by("trip__departs_at" if current == "BOOKED" else "expires_at" if current == "OPEN" else "-sold_at")[:200])
    tabs = [{"v": k, "label": label, "n": base.filter(states[k]).count(), "on": k == current} for k, label in svc.RETURN_STATES]
    return render(request, "ticketing/returns.html", {"rows": rows, "tabs": tabs, "state": current, "q": q,
                                                      "fee": settings_for(request.company).return_change_fee,
                                                      "validity": settings_for(request.company).return_validity_days})
