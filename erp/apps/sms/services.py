"""SMS (§14.16) : segments, modèles, événements automatiques, campagnes, envoi.

Aucun envoi simulé : sans fournisseur configuré, les messages restent « En file »
avec la raison, et le crédit n'est débité qu'à l'envoi effectif."""
import json
import math
import re
import urllib.request

from apps.tenancy import db as transaction
from django.db.models import F
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.sms.models import VARIABLES, SmsAccount, SmsCampaign, SmsList, SmsMessage, SmsTemplate, SmsTopup

GSM7 = set("@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿"
           "abcdefghijklmnopqrstuvwxyzäöñüà^{}\\[~]|€")
VAR_RE = re.compile(r"\{(\w+)\}")
GSM7_EXT = set("\f^{}\\[~]|€")


def account_for(company):
    a, _ = SmsAccount.objects.get_or_create(company=company)
    return a


def segments(text):
    text = text or ""
    if not text:
        return 0
    if all(c in GSM7 or c in GSM7_EXT for c in text):
        length = sum(2 if c in GSM7_EXT else 1 for c in text)
        return 1 if length <= 160 else math.ceil(length / 153)
    length = sum(2 if ord(c) > 0xFFFF else 1 for c in text)
    return 1 if length <= 70 else math.ceil(length / 67)


def check_variables(body):
    unknown = sorted(set(VAR_RE.findall(body or "")) - set(VARIABLES))
    if unknown:
        raise BusinessError("SMS_UNKNOWN_VARIABLE", field="body", variables=", ".join("{" + u + "}" for u in unknown))


def render(body, variables):
    return VAR_RE.sub(lambda m: str(variables.get(m.group(1), m.group(0))), body or "")


def normalize_phone(p):
    digits = re.sub(r"\D", "", p or "")
    if not digits:
        return ""
    if len(digits) == 9:
        digits = "237" + digits
    return "+" + digits


def queue_event(company, event, name, phone, variables, source_ref=""):
    """SMS automatique (si l'interrupteur du paramétrage et un modèle actif existent)."""
    from apps.transport.services import settings_for
    if not settings_for(company).auto_sms or not phone:
        return None
    tpl = SmsTemplate.objects.filter(company=company, auto_event=event, status="ACTIVE").first()
    if tpl is None:
        return None
    body = render(tpl.body, dict(variables, client=name))
    m = SmsMessage.objects.create(company=company, to_phone=normalize_phone(phone), to_name=name, body=body,
                                  segments=segments(body), auto_event=event, source_ref=source_ref)
    transaction.on_commit(lambda: dispatch([m.pk]))
    return m


def list_contacts(lst: SmsList):
    from apps.fleet.models import CrewMember
    from apps.ticketing.models import Customer, Ticket
    from apps.courier.models import Parcel
    c = lst.company
    out = []

    def period(qs, created="created_at", departure=None, arrival=None):
        field = {"CREATED": created, "DEPARTURE": departure, "ARRIVAL": arrival}.get(lst.period_field)
        if field and lst.date_from:
            qs = qs.filter(**{f"{field}__date__gte": lst.date_from})
        if field and lst.date_to:
            qs = qs.filter(**{f"{field}__date__lte": lst.date_to})
        return qs
    if lst.type == "CREW":
        out = [(m.name, m.phone) for m in CrewMember.objects.filter(company=c, status="ACTIVE")]
    elif lst.type == "CUSTOMERS":
        out = [(x.name, x.phone) for x in period(Customer.objects.filter(company=c, sms_opt_out=False,
                                                                        points__gte=lst.min_points))]
    elif lst.type == "TICKETS":
        out = [(t.passenger_name, t.phone) for t in period(Ticket.objects.filter(company=c, status__in=Ticket.LIVE),
                                                           "sold_at", "trip__departs_at", "trip__arrives_at")]
    elif lst.type == "SENDERS":
        out = [(p.sender_name, p.sender_phone) for p in period(Parcel.objects.filter(company=c))]
    elif lst.type == "RECIPIENTS":
        out = [(p.recipient_name, p.recipient_phone) for p in period(Parcel.objects.filter(company=c))]
    else:
        for line in (lst.contacts_text or "").splitlines():
            if ";" in line:
                n, p = line.split(";", 1)
                out.append((n.strip(), p.strip()))
    seen, res = set(), []
    for n, p in out:
        p = normalize_phone(p)
        if p and p not in seen:
            seen.add(p)
            res.append((n, p))
    return res


@transaction.atomic
def send(company, user, recipients, body, sms_list=None, name=""):
    if not (body or "").strip():
        raise BusinessError("REQUIRED", field="body")
    check_variables(body)
    if not recipients:
        raise BusinessError("SMS_NO_RECIPIENT")
    acc = account_for(company)
    seg = segments(body)
    need = seg * len(recipients)
    if need > acc.balance:
        raise BusinessError("SMS_CREDIT", n=need, solde=acc.balance)
    camp = SmsCampaign.objects.create(company=company, sms_list=sms_list, name=name or f"Envoi du {timezone.localtime():%d/%m/%Y %H:%M}",
                                      body=body, total=len(recipients), segments=seg, user=user)
    ids = []
    for n, p in recipients:
        text = render(body, {"client": n, "destinataire": n})
        m = SmsMessage.objects.create(company=company, campaign=camp, to_phone=normalize_phone(p), to_name=n, body=text,
                                      segments=segments(text))
        ids.append(m.pk)
    transaction.on_commit(lambda: dispatch(ids))
    return camp


def _provider_send(acc, m):
    if acc.provider != "HTTP" or not acc.endpoint:
        return False, "Aucun fournisseur SMS configuré (Communication › Compte SMS)"
    data = json.dumps({"to": m.to_phone, "from": acc.sender_id, "text": m.body}).encode()
    req = urllib.request.Request(acc.endpoint, data=data, method="POST", headers={
        "Content-Type": "application/json", "Authorization": f"Bearer {acc.get_token()}"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            payload = json.loads(r.read().decode() or "{}")
        return True, str(payload.get("id", ""))
    except Exception as e:
        return False, str(getattr(e, "reason", e))[:255]


def dispatch(ids):
    for m in SmsMessage.objects.filter(pk__in=ids, status=SmsMessage.QUEUED).select_related("campaign"):
        acc = account_for(m.company)
        if acc.provider == "NONE":
            m.error = "Aucun fournisseur SMS configuré (Communication › Compte SMS)"
            m.save(update_fields=["error"])
            continue
        if acc.balance < m.segments:
            m.error = "Crédit SMS insuffisant"
            m.save(update_fields=["error"])
            continue
        ok, info = _provider_send(acc, m)
        if ok:
            m.status, m.sent_at, m.provider_message_id, m.error = SmsMessage.SENT, timezone.now(), info, ""
            SmsAccount.objects.filter(pk=acc.pk).update(balance=F("balance") - m.segments)
        else:
            m.status, m.error = SmsMessage.FAILED, info
        m.save(update_fields=["status", "sent_at", "provider_message_id", "error"])
        if m.campaign_id:
            c = m.campaign
            c.sent = c.messages.filter(status=SmsMessage.SENT).count()
            c.failed = c.messages.filter(status=SmsMessage.FAILED).count()
            c.save(update_fields=["sent", "failed"])


def retry(m):
    if m.status != SmsMessage.FAILED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    m.status, m.error = SmsMessage.QUEUED, ""
    m.save(update_fields=["status", "error"])
    dispatch([m.pk])


@transaction.atomic
def topup(company, user, quantity, amount_paid=0, reference=""):
    if quantity <= 0:
        raise BusinessError("AMOUNT_POSITIVE")
    acc = SmsAccount.objects.select_for_update().get(pk=account_for(company).pk)
    t = SmsTopup.objects.create(account=acc, balance_before=acc.balance, quantity=quantity,
                                balance_after=acc.balance + quantity, amount_paid=amount_paid, reference=reference, user=user)
    acc.balance += quantity
    acc.save(update_fields=["balance"])
    return t
