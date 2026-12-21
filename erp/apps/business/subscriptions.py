"""G-Business — abonnements (§13.12) et point de vente (§13.11)."""
import calendar
import hashlib
import json
import re
from datetime import date, timedelta
from decimal import Decimal

from apps.tenancy import db as transaction
from django.utils import timezone

from apps.business import documents as DOC
from apps.business.models import ContractEvent, Document, PosSession
from apps.business.services import D, biz_emit, money, next_number, settings_for, totals, unit_price
from apps.core.errors import BusinessError


# ─── Périodes ───────────────────────────────────────────────────────────────
def add_period(d, periodicity, n=1):
    if periodicity == "DAY":
        return d + timedelta(days=n)
    if periodicity == "WEEK":
        return d + timedelta(weeks=n)
    months = n * (12 if periodicity == "YEAR" else 1)
    m = d.month - 1 + months
    y, m = d.year + m // 12, m % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def periods(contract, until):
    """Périodes [début, fin] ancrées sur la date de référence, bornées par le contrat, jusqu'à `until`."""
    start, end = contract.period_start, contract.period_end
    anchor = contract.reference_date or start
    p = anchor
    while add_period(p, contract.periodicity) <= start:
        p = add_period(p, contract.periodicity)
    while p > start:
        p = add_period(p, contract.periodicity, -1)
    out = []
    while p <= until and (end is None or p <= end):
        nxt = add_period(p, contract.periodicity)
        full = (p, nxt - timedelta(days=1))
        s, e = max(full[0], start), min(full[1], end) if end else full[1]
        if s <= e:
            out.append((s, e, full))
        p = nxt
    return out


def suspended_ranges(contract):
    """Intervalles de suspension (événements SUSPENDED → RESUMED) et date de fin (TERMINATED)."""
    ranges, cur, stop = [], None, None
    for ev in contract.events.all():
        if ev.event == "SUSPENDED":
            cur = ev.date
        elif ev.event == "RESUMED" and cur:
            ranges.append((cur, ev.date - timedelta(days=1)))
            cur = None
        elif ev.event == "TERMINATED":
            stop = ev.date
    if cur:
        ranges.append((cur, date.max))
    return ranges, stop


@transaction.atomic
def generate(company, user, until=None, contracts=None):
    """Crée les factures temporaires des périodes échues (une par contrat et par période, idempotent)."""
    today = timezone.localdate()
    until = until or (date(today.year + (today.month == 12), today.month % 12 + 1, 1))
    qs = Document.objects.filter(company=company, kind="CONTRACT", is_deleted=False).exclude(status="TERMINATED")
    if contracts:
        qs = qs.filter(pk__in=[c.pk for c in contracts])
    created = []
    for c in qs.select_related("partner", "branch"):
        susp, stop = suspended_ranges(c)
        done = set(Document.objects.filter(contract=c, is_deleted=False).exclude(status="CANCELLED")
                   .values_list("period_start", flat=True))
        for s, e, full in periods(c, until):
            if s in done or (stop and s > stop) or any(a <= s and e <= b for a, b in susp):
                continue
            if c.status == "SUSPENDED" and any(a <= s for a, b in susp if b == date.max):
                continue
            ratio = Decimal((e - s).days + 1) / Decimal((full[1] - full[0]).days + 1)
            rows = []
            for l in c.lines.select_related("article"):
                qty = l.qty
                if l.article and l.article.prorata and ratio < 1:
                    qty = (qty * ratio).quantize(Decimal("0.001"))
                rows.append({"ref": l.article.ref if l.article else "", "label": f"{l.label} · {s:%d/%m/%Y} → {e:%d/%m/%Y}",
                             "qty": qty, "unit_price": l.unit_price, "rate": l.line_discount_rate})
            inv_date = (s if c.contract_type == "PREPAID" else e) + timedelta(days=c.invoice_offset_days or 0)
            header = {f: getattr(c, f) for f in ("branch", "partner", "discount_type", "discount", "rebate_rate",
                                                 "cash_discount_rate", "vat_rate", "precompte_rate", "excise_rate",
                                                 "abatement_rate", "payment_mode")}
            header.update(date=inv_date, period_start=s, period_end=e, payment_days=15, comment=f"Contrat {c.number}")
            doc = DOC.save_document(company, user, None, "SALE", "TEMP_INVOICE", header, rows,
                                    number=f"TMP-{c.number.replace('/', '')}-{s:%y%m%d}")
            Document.objects.filter(pk=doc.pk).update(contract=c, source=c)
            doc.contract, doc.source = c, c
            created.append(doc)
        if created:
            ContractEvent.objects.create(contract=c, event="INVOICES_GENERATED", user=user,
                                         reason=f"{sum(1 for d in created if d.partner_id == c.partner_id)} facture(s)")
    biz_emit("abonnements", "generate", label=f"Génération des factures d'abonnement · {len(created)} créée(s)")
    return created


@transaction.atomic
def finalize(company, user, doc, note=""):
    """Rendre définitive : la facture temporaire devient une facture avec un vrai numéro."""
    if doc.kind != "TEMP_INVOICE" or doc.status != "TO_VALIDATE":
        raise BusinessError("STATUS_INCOMPATIBLE")
    doc.number = next_number(company, "facture", doc.date, doc.branch, "SALE",
                             exists=lambda c: Document.all_objects.filter(company=company, direction="SALE", kind="INVOICE",
                                                                          number=c).exists())
    doc.kind, doc.status = "INVOICE", "UNPAID"
    doc.save(update_fields=["number", "kind", "status", "updated_at"])
    DOC.sync_paid(doc)
    biz_emit("abonnements", "finalize", obj=doc, label=f"Facture définitive {doc.number} · {doc.partner}")
    return doc


def contract_event(company, user, doc, event, status, note):
    ContractEvent.objects.create(contract=doc, event=event, reason=note[:200], user=user)
    doc.status = status
    doc.save(update_fields=["status", "updated_at"])
    biz_emit("abonnements", event.lower(), obj=doc, label=f"Contrat {doc.number} · {dict(ContractEvent._meta.get_field('event').choices)[event]}"
             + (f" · {note}" if note else ""))


# ─── Point de vente (§13.11) ────────────────────────────────────────────────
def pos_session(company, user, desk, on=None):
    on = on or timezone.localdate()
    s, _ = PosSession.objects.get_or_create(company=company, treasury=desk, date=on, defaults={"opened_by": user})
    return s


@transaction.atomic
def pos_sale(company, user, desk, partner, cart, mode, received=0, delivery=False, transport=0, branch=None, request_key=""):
    """Une validation : facture de vente + sortie de stock « Vente comptoir » + règlement encaissé sur la caisse
    pour la part payée + compteurs de la journée."""
    from apps.business.payments import check_treasury, create_settlement
    from apps.business.models import PosCheckout
    from apps.core.models import Company,Draft
    from apps.transport.scope import all_branches
    if not user.is_active or user.company_id!=company.pk or not user.has_priv('BUSINESS.point_de_vente.sell'):
        raise BusinessError('PAY_TREASURY')
    if (desk is None or desk.company_id!=company.pk or partner is None or partner.company_id!=company.pk
            or not desk.active or desk.kind!='CASH' or not desk.use_sale
            or (branch is not None and (branch.company_id!=company.pk or branch.pk!=desk.branch_id))
            or (not all_branches(user) and not user.branches.filter(pk=desk.branch_id).exists())):
        raise BusinessError('PAY_TREASURY')
    if mode not in {'CASH','PARTIAL','CREDIT'} or (mode!='CASH' and not user.has_priv('BUSINESS.point_de_vente.credit')):
        raise BusinessError('STATUS_INCOMPATIBLE')
    cart=list(cart)
    if any(D(q)<=0 for _,q in cart):raise BusinessError('POS_EMPTY')
    checkout=None
    if request_key:
        if not isinstance(request_key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,64}',request_key):raise BusinessError('PAY_REQUEST_REUSED')
        Company.objects.select_for_update(no_key=True).get(pk=company.pk)
        signature=[str(user.pk),str(desk.pk),str(partner.pk),[(ref,str(D(q).normalize())) for ref,q in cart],mode,int(received or 0),bool(delivery),int(transport or 0)]
        digest=hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest()
        checkout=PosCheckout.objects.filter(company=company,request_key=request_key).first()
        if checkout:
            if checkout.request_hash!=digest or checkout.document_id is None:raise BusinessError('PAY_REQUEST_REUSED')
            return checkout.document,checkout.change
        checkout=PosCheckout.objects.create(company=company,user=user,treasury=desk,request_key=request_key,request_hash=digest)
    if not cart:
        raise BusinessError("POS_EMPTY")
    if desk is None:
        raise BusinessError("PAY_TREASURY")
    if not desk.managers.filter(pk=user.pk).exists() and not user.is_superuser and desk.managers.exists():
        raise BusinessError("NOT_A_MANAGER", caisse=desk.code)
    check_treasury(desk, "SALE")
    session = pos_session(company, user, desk)
    session.refresh_from_db(from_queryset=PosSession.objects.select_for_update())
    if session.closed_at:
        raise BusinessError("POS_DAY_CLOSED", desk=desk.code)
    st = settings_for(company)
    rows = []
    for ref, qty in cart:
        item = DOC.resolve_item(company, ref)
        if item is None:
            raise BusinessError("LINE_UNKNOWN_ITEM")
        p = unit_price(item, qty, "SALE") if hasattr(item, "sale_price") else None
        rows.append({"ref": item.ref, "label": item.name, "qty": D(qty), "unit_price": p.unit_price if p else item.deposit_price,
                     "rate": p.discount if p else D(0)})
    header = {"date": timezone.localdate(), "branch": branch or desk.branch, "partner": partner, "vat_rate": st.vat_rate,
              "precompte_rate": D(0), "transport_fee": int(transport or 0) if delivery else 0, "payment_mode": "CASH",
              "payment_days": 0 if mode == "CASH" else partner.payment_days, "delivery_mode": "Livraison" if delivery else ""}
    probe = Document(discount_type="PERCENT", discount=0, rebate_rate=0, cash_discount_rate=0, vat_rate=st.vat_rate,
                     precompte_rate=0, excise_rate=0, abatement_rate=10, transport_fee=header["transport_fee"])
    ttc = totals([(r["qty"], r["unit_price"], r["rate"]) for r in rows], probe)["total_ttc"]
    received = int(received or 0)
    if mode == "CASH" and received and received < ttc:
        raise BusinessError("POS_RECEIVED_LOW")
    if mode == "PARTIAL" and not 0 < received < ttc:
        raise BusinessError("POS_PARTIAL")
    if mode != "CASH" and partner.counter_customer:
        raise BusinessError("POS_NEEDS_CUSTOMER")
    paid = ttc if mode == "CASH" else received if mode == "PARTIAL" else 0
    doc = DOC.save_document(company, user, None, "SALE", "INVOICE", header, rows, pos_session=session, prepaid=paid)
    if paid:
        create_settlement(company, user, "SALE", {"partner": partner, "kind": "INVOICES", "mode": "CASH", "date": doc.date,
                                                  "treasury": desk, "amount": paid, "branch": doc.branch, "pos_session": session},
                          [(Document.objects.get(pk=doc.pk), paid)])
    session.sales_count += 1
    session.sales_total += ttc
    session.cash_total += paid
    session.credit_total += ttc - paid
    session.save()
    doc.refresh_from_db()
    event=biz_emit("point_de_vente", "sell", obj=doc, label=f"Vente comptoir {doc.number} · {money(ttc)} XAF · "
             f"{dict(CASH='comptant', PARTIAL='partiel', CREDIT='crédit')[mode]}")
    if event is None:raise BusinessError('EXPORT_AUDIT')
    change=max(0, received-ttc) if mode=='CASH' else 0
    if checkout:
        checkout.document=doc;checkout.change=change;checkout.save(update_fields=['document','change'])
        draft=Draft.objects.filter(company=company,user=user,screen='business.pos',object_id=desk.pk).first()
        if draft and draft.data.get('_request_key')==request_key:
            draft.data['completed']=str(doc.pk);draft.data['number']=doc.number;draft.updated_at=timezone.now()
            draft.save(update_fields=['data','updated_at'])
    return doc,change


def close_day(company, user, desk):
    s = pos_session(company, user, desk)
    s.closed_by, s.closed_at = user, timezone.now()
    s.save(update_fields=["closed_by", "closed_at"])
    biz_emit("point_de_vente", "close", label=f"Journée close · caisse {desk.code} · {s.sales_count} vente(s) · {money(s.sales_total)} XAF")
    return s
