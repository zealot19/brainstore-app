"""G-Booking › Trésorerie › Ma caisse : ouverture et fermeture de session avec billetage (§13.5)."""
from apps.tenancy import db as transaction
from django.shortcuts import render
from django.urls import reverse

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.treasury import services as svc
from apps.treasury.models import DENOMINATIONS, OTHER_VALUES, CashSession, Payment, Treasury
from apps.ui.crud import done, fail, uid


@require_priv("BOOKING.macaisse.open", "BOOKING.macaisse.close", any_of=True)
def till(request):
    desks = list(svc.user_desks(request.user))
    mine = CashSession.objects.filter(cashier=request.user, status=CashSession.OPEN).select_related("treasury").first()
    desk = mine.treasury if mine else next((d for d in desks if str(d.pk) == request.GET.get("desk")), desks[0] if desks else None)
    if request.method == "POST":
        op = request.POST.get("op")
        try:
            if op == "open":
                if not request.user.has_priv("BOOKING.macaisse.open"):
                    return fail(request, "Vous n'avez pas le droit d'ouvrir une session")
                t = Treasury.objects.get(company=request.company, pk=uid(request.POST.get("desk")))
                raw = request.POST.get("float", "").replace(" ", "").replace("\u202f", "")
                s = svc.open_cash_session(t, request.user, int(raw) if raw else None, title=request.POST.get("title", "")[:120])
                return done(request, reverse("treasury:till"), f"Session {s.number} ouverte · {t.code}", "unlock")
            if op == "close" and mine:
                if not request.user.has_priv("BOOKING.macaisse.close"):
                    return fail(request, "Vous n'avez pas le droit de fermer la session")
                lines = {k[2:]: v.replace(" ", "") for k, v in request.POST.items() if k.startswith("q_") and v.strip()}
                to = Treasury.objects.filter(company=request.company, pk=uid(request.POST.get("transfer_to"))).first()
                s, _ops, expl = svc.close_cash_session(mine, request.user, lines, to, request.POST.get("observation", ""))
                text = f"Session {s.number} fermée · écart {s.gap:+,} XAF".replace(",", " ")
                if expl:
                    text += f" · demande d'explication {expl.number}"
                return done(request, reverse("treasury:till"), text, "lock")
        except (BusinessError, Treasury.DoesNotExist, ValueError) as e:
            return fail(request, getattr(e, "message", "Données invalides"))
        return fail(request, "Action impossible")
    ctx = {"desks": desks, "desk": desk, "session": mine, "denoms": [(k, v[0], v[1]) for k, v in svc.counting_catalog(request.company).items()], "others": []}
    if mine:
        from django.utils import timezone
        ctx.update(totals=svc.totals(mine), expired=mine.scheduled_end is not None and mine.scheduled_end < timezone.now(),
                   payments=Payment.objects.filter(session=mine).select_related("ticket", "baggage", "parcel").order_by("-at")[:12],
                   targets=Treasury.objects.filter(company=request.company, active=True).exclude(pk=mine.treasury_id)
                   .exclude(nature="COUNTER"))
    elif desk:
        ctx["suggested"] = max(0, svc.balance(desk))
        ctx["last"] = CashSession.objects.filter(treasury=desk).exclude(status=CashSession.OPEN).first()
    return render(request, "treasury/till.html", ctx)


@require_priv('BOOKING.sessions.read')
def planning(request):
    from django.utils.dateparse import parse_datetime
    from django.utils import timezone
    from django.shortcuts import get_object_or_404
    from apps.transport.scope import scope
    desks = scope(Treasury.objects.filter(company=request.company, active=True, kind='CASH'), request)
    if request.method == 'POST':
        if not request.user.has_priv('BOOKING.macaisse.open'):
            return fail(request, 'Ouverture de session non autorisée')
        try:
            if request.POST.get('op') == 'activate':
                session = get_object_or_404(scope(CashSession.objects.filter(company=request.company), request, 'treasury__branch'),
                    pk=uid(request.POST.get('session')))
                if session.cashier_id != request.user.pk and not request.user.is_superuser:
                    return fail(request, 'Cette session est affectée à un autre caissier')
                svc.activate_planned_session(session, request.user)
            else:
                desk = get_object_or_404(desks, pk=uid(request.POST.get('desk')))
                start = parse_datetime(request.POST.get('start', ''))
                end = parse_datetime(request.POST.get('end', '')) if request.POST.get('end') else None
                if start is None:
                    raise ValueError()
                start = timezone.make_aware(start) if timezone.is_naive(start) else start
                if end is not None and timezone.is_naive(end):
                    end = timezone.make_aware(end)
                svc.plan_session(desk, request.user, start, end, request.POST.get('title', ''))
        except (BusinessError, ValueError) as e:
            return fail(request, getattr(e, 'message', 'Dates invalides'))
        return done(request, reverse('treasury:planning'), 'Planification enregistrée')
    rows = scope(CashSession.objects.filter(company=request.company, status='PLANNED'), request, 'treasury__branch').select_related('treasury', 'cashier')
    return render(request, 'treasury/planning.html', {'rows': rows, 'desks': desks})


@require_priv('BOOKING.billets.read', 'BOOKING.bagages.read', 'BOOKING.colis.read', any_of=True)
def refund_lookup(request):
    from django.shortcuts import get_object_or_404
    from apps.courier.models import Baggage, Parcel
    from apps.ticketing.models import Ticket
    from apps.transport.scope import scope
    from apps.courier import services as courier
    from apps.ticketing import services as tickets
    classes = {'TICKET': (Ticket, 'billets'), 'BAGGAGE': (Baggage, 'bagages'), 'PARCEL': (Parcel, 'colis')}
    if request.method == 'POST':
        category = request.POST.get('category')
        if category not in classes:
            return fail(request, 'Référence invalide')
        model, function = classes[category]
        privilege = 'refund' if category == 'TICKET' else 'cancel'
        if not request.user.has_priv(f'BOOKING.{function}.{privilege}'):
            return fail(request, 'Remboursement non autorisé')
        obj = get_object_or_404(scope(model.objects.filter(company=request.company), request), pk=uid(request.POST.get('object')))
        # The refund is paid from the refunder's own open till; without one, from the selling till.
        desk = _refund_desk(request.user)
        try:
            with transaction.atomic():
                if category == 'TICKET':
                    if obj.status != 'CANCELLED':
                        if not request.user.has_priv('BOOKING.billets.cancel'):
                            return fail(request, "Annulation préalable requise")
                        tickets.cancel(obj, request.POST.get('reason', ''), request.user)
                    tickets.refund(obj, request.user, desk)
                elif category == 'BAGGAGE':
                    courier.cancel_baggage(obj, request.user, treasury=desk)
                else:
                    courier.cancel_parcel(obj, request.POST.get('reason', ''), request.user, treasury=desk)
        except BusinessError as e:
            # A missing collection session is a state conflict. Keep this outside
            # the atomic block so cancellation and any linked changes roll back.
            return fail(request, e.message, status=409 if e.code in ('NO_OPEN_SESSION', 'SESSION_EXPIRED') else 400)
        return done(request, reverse('treasury:refund_lookup'), 'Remboursement traité')
    q = request.GET.get('q', '').strip()
    rows = []
    if q:
        for category, (model, function) in classes.items():
            if request.user.has_priv(f'BOOKING.{function}.read'):
                rows += [{'category': category, 'kind': REFUND_KINDS[category], 'obj': obj, 'who': _refund_party(category, obj),
                          'amount': refundable(category, obj)} for obj in
                    scope(model.objects.filter(company=request.company, number__icontains=q), request)[:20]]
    return render(request, 'treasury/refunds.html', {'q': q, 'rows': rows, 'desk': _refund_desk(request.user)})


REFUND_KINDS = {'TICKET': 'Billet', 'BAGGAGE': 'Bagage', 'PARCEL': 'Colis'}


def _refund_desk(user):
    return svc.own_open_till(user)


def _refund_party(category, obj):
    return obj.passenger_name if category == 'TICKET' else obj.owner_name if category == 'BAGGAGE' else obj.recipient_name


def refundable(category, obj):
    """Amount the refund policy would pay back now, shown before the clerk confirms."""
    from apps.ticketing.services import penalty_for
    if category == 'TICKET':
        if obj.status == 'CANCELLED':
            return max(0, obj.paid_amount - obj.penalty_amount - obj.refunded_amount)
        if obj.status not in ('RESERVED', 'PAID', 'NO_SHOW'):
            return 0
        return max(0, obj.paid_amount - penalty_for(obj, 'Demande du voyageur') - obj.refunded_amount)
    if category == 'BAGGAGE':
        from apps.courier.services import baggage_refund_due
        return baggage_refund_due(obj)
    if obj.status != 'REGISTERED' or not obj.price or (category == 'PARCEL' and obj.payment_mode == 'ON_ARRIVAL'):
        return 0
    return svc.policy_amount(obj.company, category, obj.price)
