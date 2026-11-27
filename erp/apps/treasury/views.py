"""G-Booking › Trésorerie › Ma caisse : ouverture et fermeture de session avec billetage (§13.5)."""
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
                raw = request.POST.get("float", "").replace(" ", "")
                s = svc.open_cash_session(t, request.user, int(raw) if raw.isdigit() else None)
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
    ctx = {"desks": desks, "desk": desk, "session": mine, "denoms": DENOMINATIONS, "others": OTHER_VALUES}
    if mine:
        ctx.update(totals=svc.totals(mine),
                   payments=Payment.objects.filter(session=mine).select_related("ticket", "baggage", "parcel").order_by("-at")[:12],
                   targets=Treasury.objects.filter(company=request.company, active=True).exclude(pk=mine.treasury_id)
                   .exclude(nature="COUNTER"))
    elif desk:
        ctx["suggested"] = max(0, svc.balance(desk))
        ctx["last"] = CashSession.objects.filter(treasury=desk).exclude(status=CashSession.OPEN).first()
    return render(request, "treasury/till.html", ctx)
