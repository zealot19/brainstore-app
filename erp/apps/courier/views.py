"""G-Booking › Bagages (retrait) et Colisage (expédition, réception, livraison)."""
from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError
from apps.courier import services as svc
from apps.courier.models import Baggage, Parcel
from apps.iam.decorators import require_priv
from apps.transport.scope import arrival_scope, baggage_scope, baggage_withdrawal_scope, destination_scope, scope, trip_scope
from apps.treasury.models import Treasury
from apps.treasury.services import user_desks
from apps.trips.models import Trip
from apps.ui.crud import done, fail, uid


def _q(qs, q, fields):
    q = (q or "").strip()
    if not q:
        return qs
    cond = Q()
    for f in fields:
        cond |= Q(**{f"{f}__icontains": q})
    return qs.filter(cond)


@require_priv("BOOKING.bagages.read")
def bag_lookup(request):
    q = request.GET.get("q", "")
    qs = baggage_withdrawal_scope(Baggage.objects.filter(company=request.company), request).select_related("trip", "trip__route", "type")
    qs = _q(qs, q, ["number", "owner_name", "phone", "ticket__number"]) if q.strip() else qs.filter(status=Baggage.ARRIVED)
    return render(request, "courier/bag_lookup.html", {"rows": qs.order_by("-created_at")[:24], "q": q})


@require_POST
@require_priv("BOOKING.bagages.withdraw")
def bag_withdraw(request, pk):
    b = get_object_or_404(baggage_withdrawal_scope(Baggage.objects.filter(company=request.company), request), pk=pk)
    try:
        svc.withdraw_baggage(b, request.POST.get("id_number", ""), request.user)
    except BusinessError as e:
        return fail(request, e.message)
    return done(request, reverse("courier:bag_lookup"), f"Bagage {b.number} remis", "user")


@require_priv("BOOKING.colis.ship")
def ship(request):
    trips = list(trip_scope(Trip.objects.filter(company=request.company, status=Trip.SCHEDULED), request)
                 .select_related("route").order_by("departs_at")[:60])
    trip = next((t for t in trips if str(t.pk) == request.GET.get("trip")), trips[0] if trips else None)
    if request.method == "POST" and trip is not None:
        ids = request.POST.getlist("parcels")
        if not ids:
            return fail(request, "Sélectionnez au moins un colis")
        ids = [uid(value) for value in ids]
        if any(value is None for value in ids):
            return fail(request, "Sélection de colis invalide")
        parcels = list(scope(Parcel.objects.filter(company=request.company, pk__in=ids), request))
        if len(parcels) != len(set(ids)):
            return fail(request, "Sélection de colis invalide")
        try:
            if request.POST.get("op") == "unship":
                for p in parcels:
                    svc.unship(p, request.user)
                text = f"{len(parcels)} colis déchargé(s)"
            else:
                text = f"{svc.ship(parcels, trip, request.user)} colis chargé(s) sur {trip.number}"
        except BusinessError as e:
            return fail(request, e.message)
        return done(request, reverse("courier:ship") + f"?trip={trip.pk}", text, "box")
    ctx = {"trips": trips, "trip": trip}
    if trip:
        ctx.update(waiting=list(scope(svc.shippable(trip), request).select_related("to_station", "type")),
                   loaded=list(scope(trip.parcels.filter(status=Parcel.SHIPPED), request).select_related("to_station")))
    return render(request, "courier/ship.html", ctx)


@require_priv("BOOKING.colis.receive")
def receive(request):
    if request.method == "POST":
        p = get_object_or_404(destination_scope(Parcel.objects.filter(company=request.company), request), pk=uid(request.POST.get("parcel")))
        try:
            svc.receive(p, request.POST.get("received"), request.POST.get("lost"), request.POST.get("damaged"), request.user,
                        getattr(request, "branch", None))
        except BusinessError as e:
            return fail(request, e.message)
        return done(request, reverse("courier:receive"), f"Colis {p.number} réceptionné", "check")
    q = request.GET.get("q", "")
    qs = destination_scope(Parcel.objects.filter(svc.awaiting_receipt(), company=request.company, trip__status=Trip.ARRIVED), request) \
        .select_related("trip", "to_station")
    return render(request, "courier/receive.html", {"rows": list(_q(qs, q, ["number", "trip__number", "recipient_name"])[:100]),
                                                    "q": q})


@require_priv("BOOKING.colis.deliver")
def deliver(request):
    if request.method == "POST":
        p = get_object_or_404(destination_scope(Parcel.objects.filter(company=request.company), request), pk=uid(request.POST.get("parcel")))
        desk = Treasury.objects.filter(company=request.company, pk=uid(request.POST.get("desk"))).first()
        home = request.POST.get("home") == "on"
        if home and not request.POST.get("home_address", "").strip():
            return fail(request, "Indiquez une adresse de livraison")
        try:
            svc.deliver(p, request.POST.get("id_number", ""), request.user, desk,
                        request.POST.get("home_address", "") if home else "",
                        (request.POST.get("home_fee") or 0) if home else 0, request.POST.get("name", ""), quantity=request.POST.get("quantity") or None,
                        collector=request.POST.get("collector", "RECIPIENT"), phone=request.POST.get("phone", ""),
                        id_type=request.POST.get("id_type", ""), relationship=request.POST.get("relationship", ""))
        except (BusinessError, ValueError) as e:
            return fail(request, getattr(e, "message", "Montant invalide"))
        return done(request, reverse("courier:deliver"), f"Colis {p.number} remis", "check")
    q = request.GET.get("q", "")
    qs = destination_scope(Parcel.objects.filter(company=request.company), request).select_related("to_station")
    qs = _q(qs, q, ["number", "recipient_name", "recipient_phone"]) if q.strip() else qs.filter(status=Parcel.RECEIVED)
    from apps.ticketing.models import ID_TYPES
    return render(request, "courier/deliver.html", {"rows": list(qs.prefetch_related("handovers").order_by("-created_at")[:24]), "q": q,
                                                    "desks": user_desks(request.user), "id_types": ID_TYPES})


@require_priv('BOOKING.colis.deliver')
def home_delivery(request):
    if request.method == 'POST' and request.POST.get('op') == 'schedule':
        from apps.tenancy import db as transaction
        with transaction.atomic():
            number = request.POST.get('number', '').strip()
            p = destination_scope(Parcel.objects.select_for_update().filter(company=request.company,
                status=Parcel.RECEIVED), request).filter(number=number).first()
            if p is None:
                return fail(request, f"Aucun colis reçu dans votre agence ne porte le numéro {number or '—'}")
            address = request.POST.get('address', '').strip()
            if not address:
                return fail(request, 'Indiquez une adresse de livraison')
            p.home_delivery_address = address[:200]
            p.save(update_fields=['home_delivery_address'])
            svc.parcel_event(p, 'RECEIVED', 'Livraison à domicile planifiée · ' + address[:150], request.user)
        return done(request, reverse('courier:home_delivery'), 'Colis ajouté à la file de livraison')
    rows = destination_scope(Parcel.objects.filter(company=request.company), request).exclude(home_delivery_address='')
    delivered = request.GET.get('status') == 'delivered'
    rows = rows.filter(status=Parcel.DELIVERED if delivered else Parcel.RECEIVED)
    if request.method == 'POST':
        p = get_object_or_404(rows, pk=uid(request.POST.get('parcel')))
        try:
            svc.deliver(p, request.POST.get('id_number', ''), request.user,
                Treasury.objects.filter(company=request.company, pk=uid(request.POST.get('desk'))).first(),
                p.home_delivery_address, request.POST.get('home_fee', 0), request.POST.get('name', ''),
                request.POST.get('quantity') or None)
        except BusinessError as e:
            return fail(request, e.message)
        return done(request, reverse('courier:home_delivery'), 'Livraison enregistrée')
    return render(request, 'courier/home_delivery.html', {'rows': rows.select_related('to_station').prefetch_related('handovers'),
        'delivered': delivered, 'desks': user_desks(request.user)})
