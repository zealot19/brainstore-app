"""G-Booking › Communication : envoi de SMS et compte SMS (fournisseur, crédit, recharges)."""
from django.shortcuts import render
from django.urls import reverse

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.sms import services as svc
from apps.sms.models import SmsList, SmsMessage, SmsTemplate
from apps.transport.services import bk_emit
from apps.ui.crud import done, fail, uid


def _manual(text):
    out = []
    for line in (text or "").splitlines():
        parts = [x.strip() for x in line.replace(",", ";").split(";") if x.strip()]
        if not parts:
            continue
        name, phone = (parts[0], parts[1]) if len(parts) > 1 else ("", parts[0])
        if svc.normalize_phone(phone):
            out.append((name, phone))
    return out


@require_priv("BOOKING.sms.send")
def send(request):
    c = request.company
    lists = SmsList.objects.filter(company=c, status="ACTIVE")
    templates = SmsTemplate.objects.filter(company=c, status="ACTIVE")
    acc = svc.account_for(c)
    if request.method == "POST":
        lst = lists.filter(pk=uid(request.POST.get("list"))).first()
        recipients = svc.list_contacts(lst) if lst else _manual(request.POST.get("to", ""))
        try:
            camp = svc.send(c, request.user, recipients, request.POST.get("body", ""), lst, request.POST.get("name", ""))
        except BusinessError as e:
            return fail(request, e.message)
        bk_emit("sms", "send", obj=camp, label=f"Envoi SMS · {camp.total} destinataire(s)")
        text = f"{camp.total} SMS mis en file"
        if acc.provider == "NONE":
            text += " · aucun fournisseur configuré : ils restent en file"
        return done(request, reverse("bk-sms-list"), text, "send")
    return render(request, "sms/send.html", {"lists": lists, "templates": templates, "acc": acc,
                                             "sel": request.GET.get("list", ""),
                                             "counts": {str(x.pk): len(svc.list_contacts(x)) for x in lists}})


@require_priv("BOOKING.sms.read")
def account(request):
    acc = svc.account_for(request.company)
    if request.method == "POST":
        op = request.POST.get("op")
        if op == "topup":
            if not request.user.has_priv("BOOKING.sms.topup"):
                return fail(request, "Vous n'avez pas le droit de recharger")
            try:
                q = int((request.POST.get("quantity") or "0").replace(" ", ""))
                paid = int((request.POST.get("amount_paid") or "0").replace(" ", ""))
                t = svc.topup(request.company, request.user, q, paid, request.POST.get("reference", ""))
            except (BusinessError, ValueError) as e:
                return fail(request, getattr(e, "message", "Quantité invalide"))
            bk_emit("sms", "topup", obj=acc, label=f"Recharge SMS +{t.quantity}")
            return done(request, reverse("sms:account"), f"Crédit rechargé · {t.balance_after} SMS", "plus")
        if op == "provider":
            if not request.user.has_priv("BOOKING.sms.topup"):
                return fail(request, "Vous n'avez pas le droit de configurer le fournisseur")
            acc.provider = "HTTP" if request.POST.get("provider") == "HTTP" else "NONE"
            acc.endpoint = request.POST.get("endpoint", "").strip()
            acc.sender_id = request.POST.get("sender_id", "").strip()[:11]
            if acc.provider == "HTTP" and not acc.endpoint.startswith(("http://", "https://")):
                return fail(request, "Adresse de passerelle invalide")
            if request.POST.get("token"):
                acc.set_token(request.POST["token"])
            acc.save()
            bk_emit("sms", "edit", obj=acc, label=f"Fournisseur SMS · {acc.get_provider_display()}")
            if acc.provider == "HTTP":
                ids = list(SmsMessage.objects.filter(company=request.company, status=SmsMessage.QUEUED).values_list("pk", flat=True))
                svc.dispatch(ids)
            return done(request, reverse("sms:account"), "Fournisseur enregistré", "check")
        return fail(request, "Action inconnue")
    return render(request, "sms/account.html", {
        "acc": acc, "topups": acc.topups.select_related("user")[:20],
        "queued": SmsMessage.objects.filter(company=request.company, status=SmsMessage.QUEUED).count(),
        "sent": SmsMessage.objects.filter(company=request.company, status=SmsMessage.SENT).count(),
        "failed": SmsMessage.objects.filter(company=request.company, status=SmsMessage.FAILED).count()})
