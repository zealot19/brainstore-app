"""G-Business — documents commerciaux (§12.1, §13.3, §13.4, §13.6, §13.9).

Une seule table pour tous les types, achats et ventes. Chaque document peut être transformé en
suivant (chaîne) ; les montants sont toujours recalculés côté serveur ; le stock bouge par les
livraisons, les retours et les factures directes ; le statut des factures découle des règlements."""
from datetime import timedelta
from decimal import Decimal

from apps.tenancy import db as transaction
from django.db.models import Q, Sum
from django.utils import timezone

from apps.business import stock as STK
from apps.business.models import (KIND_LABEL, NUMBER_KEY, STATUSES, Article, ContractEvent, Document, DocumentLine,
                                  Packaging, Partner, Settlement)
from apps.business.services import D, biz_emit, money, next_number, precompte_for, settings_for, totals, unit_price
from apps.core.errors import BusinessError, msg

NEXT = {"REQUEST": ["QUOTE"], "QUOTE": ["ORDER", "INVOICE"], "ORDER": ["DELIVERY", "INVOICE"],
        "DELIVERY": ["INVOICE", "RETURN"], "RETURN": ["CREDIT_NOTE"], "INVOICE": ["CREDIT_NOTE"], "CREDIT_NOTE": []}
CONVERT_LABEL = {"QUOTE": "Transformer en devis", "ORDER": "Transformer en commande", "DELIVERY": "Créer la livraison",
                 "INVOICE": "Créer la facture", "RETURN": "Créer un retour", "CREDIT_NOTE": "Créer l'avoir"}
NO_PRICE = ("REQUEST",)


def function_of(direction):
    return "ventes" if direction == "SALE" else "achats"


def initial_status(kind):
    return STATUSES[kind][0][0]


# ─── Soldes (§13.1) et statut des factures (§13.6) ──────────────────────────
def partner_balance(partner, until=None):
    """Client : ce qu'il nous doit ; fournisseur : ce que nous lui devons."""
    direction = "SALE" if partner.role == Partner.CUSTOMER else "PURCHASE"
    docs = Document.objects.filter(partner=partner, direction=direction, is_deleted=False).exclude(status="CANCELLED")
    sets = Settlement.objects.filter(partner=partner, direction=direction, is_deleted=False).exclude(status="CANCELLED")
    ops = partner.operations.filter(status="VALIDATED", is_deleted=False)
    if until:
        docs, sets, ops = docs.filter(date__lte=until), sets.filter(date__lte=until), ops.filter(date__lte=until)
    inv = docs.filter(kind="INVOICE").aggregate(t=Sum("total_ttc"), a=Sum("advance"))
    cn = docs.filter(kind="CREDIT_NOTE").aggregate(t=Sum("total_ttc"))["t"] or 0
    paid = sets.filter(kind__in=["INVOICES", "ACCOUNT_DEPOSIT"]).aggregate(a=Sum("amount"), w=Sum("withholding"))
    refunds = sets.filter(kind="REFUND").aggregate(a=Sum("amount"))["a"] or 0
    up = ops.filter(side="INCREASE").aggregate(a=Sum("amount"))["a"] or 0
    down = ops.filter(side="DECREASE").aggregate(a=Sum("amount"))["a"] or 0
    return ((inv["t"] or 0) - (inv["a"] or 0) - cn - (paid["a"] or 0) - (paid["w"] or 0) + refunds + up - down)


def sync_paid(doc):
    """Payé = avance + affectations des règlements non annulés (factures) ; remboursements et
    compensations (avoirs). Le statut des factures et avoirs en découle."""
    if doc.kind not in ("INVOICE", "CREDIT_NOTE"):
        return doc
    alloc = doc.allocations.filter(settlement__is_deleted=False).exclude(settlement__status="CANCELLED") \
        .aggregate(s=Sum("amount"))["s"] or 0
    paid = alloc + (doc.advance if doc.kind == "INVOICE" else 0)
    if doc.kind == "CREDIT_NOTE":
        paid += Settlement.objects.filter(credit_note=doc, kind="OFFSET", is_deleted=False).exclude(status="CANCELLED") \
            .aggregate(s=Sum("amount"))["s"] or 0
    doc.paid_amount = paid
    if doc.status != "CANCELLED":
        if doc.kind == "INVOICE":
            doc.status = "PAID" if paid >= doc.total_ttc and doc.total_ttc > 0 else "PARTIALLY_PAID" if paid > 0 else "UNPAID"
        else:
            doc.status = "PAID" if paid >= doc.total_ttc and doc.total_ttc > 0 else "UNPAID"
    Document.objects.filter(pk=doc.pk).update(paid_amount=doc.paid_amount, status=doc.status)
    return doc


def has_payments(doc):
    return doc.allocations.filter(settlement__is_deleted=False).exclude(settlement__status="CANCELLED").exists() or \
        Settlement.objects.filter(credit_note=doc, is_deleted=False).exclude(status="CANCELLED").exists()


def editable_reason(doc):
    """'' = modifiable ; sinon la raison (§13.3)."""
    if doc.locked:
        return msg("DOC_LOCKED")
    if doc.exported_at:
        return msg("DOC_EXPORTED")
    if doc.archived:
        return msg("DOC_ARCHIVED")
    if doc.kind == "CONTRACT":
        return "" if doc.status != "TERMINATED" else msg("DOC_NOT_EDITABLE", status=doc.status_label().lower())
    if not doc.is_first_status:
        return msg("DOC_NOT_EDITABLE", status=doc.status_label().lower())
    if has_payments(doc):
        return msg("INVOICE_HAS_PAYMENTS")
    if doc.children.filter(is_deleted=False).exclude(status="CANCELLED").exists() and doc.kind not in ("INVOICE",):
        return msg("DOC_HAS_CHILDREN")
    return ""


def deletable_reason(doc):
    r = editable_reason(doc)
    if r:
        return r
    if doc.children.filter(is_deleted=False).exists() or doc.stock_moves.exists():
        return msg("DOC_HAS_CHILDREN")
    if doc.kind == "CONTRACT" and doc.contract_invoices.filter(is_deleted=False).exists():
        return msg("DOC_HAS_CHILDREN")
    return ""


def has_delivery_ancestor(doc):
    """True when stock follows the delivery notes of the chain, not the invoice.

    An order is delivered through its own delivery notes, so an invoice made
    from an order (or from one of its deliveries) never moves stock itself.
    """
    s = doc.source
    while s is not None:
        if s.kind in ("DELIVERY", "ORDER"):
            return True
        s = s.source
    return False


# ─── Enregistrement d'un document ───────────────────────────────────────────
def resolve_item(company, ref):
    ref = (ref or "").strip()
    if not ref:
        return None
    a = Article.objects.filter(company=company, ref__iexact=ref).first()
    return a or Packaging.objects.filter(company=company, ref__iexact=ref).first()


class DocInvalid(BusinessError):
    def __init__(self, errors, line_errors=None):
        self.code, self.field = "DOC_INVALID", None
        self.errors, self.line_errors = errors, line_errors or {}
        self.message = errors[0] if errors else msg("ENTRY_LINES_ERR", n=len(self.line_errors))
        Exception.__init__(self, self.message)


HEADER_FIELDS = ["external_number", "date", "branch", "partner", "discount_type", "discount", "rebate_rate", "cash_discount_rate",
                 "vat_rate", "precompte_rate", "excise_rate", "abatement_rate", "transport_fee", "validity_days", "delivery_mode",
                 "delivery_name", "delivery_address", "delivery_phone", "packaging_mode", "deposit_days", "warehouse",
                 "payment_mode", "payment_days", "advance", "advance_treasury", "reason", "comment", "period_start", "period_end",
                 "contract_type", "periodicity", "period_count", "reference_date", "invoice_offset_days"]


def defaults(company, direction, kind, partner=None):
    """En-tête par défaut : taxes du Paramétrage, conditions du tiers (§13.3)."""
    st = settings_for(company)
    h = {"date": timezone.localdate(), "discount_type": "PERCENT", "discount": D(0), "rebate_rate": D(0),
         "cash_discount_rate": D(0), "vat_rate": D(0) if kind in NO_PRICE else st.vat_rate, "precompte_rate": D(0),
         "excise_rate": D(0), "abatement_rate": D(10), "transport_fee": 0, "validity_days": 30 if kind == "QUOTE" else None,
         "packaging_mode": "NONE", "payment_mode": "TRANSFER", "payment_days": st.default_payment_days if kind in ("INVOICE", "CONTRACT")
         else 0, "advance": 0, "reason": "RETURNED_GOODS" if kind == "CREDIT_NOTE" else "", "contract_type": "PREPAID",
         "periodicity": "MONTH", "invoice_offset_days": 0}
    if kind == "CONTRACT":
        today = timezone.localdate()
        h.update(period_start=today, period_end=today.replace(year=today.year + 1) - timedelta(days=1), reference_date=today,
                 period_count=12)
    if partner is not None:
        h.update(partner_defaults(company, partner, kind))
    return h


def partner_defaults(company, partner, kind):
    out = {"payment_mode": partner.payment_mode, "delivery_mode": partner.delivery_mode, "delivery_name": partner.delivery_name,
           "delivery_address": partner.delivery_address, "delivery_phone": partner.delivery_phone}
    if kind in ("INVOICE", "CONTRACT", "CREDIT_NOTE"):
        out["payment_days"] = partner.payment_days
    if kind not in NO_PRICE:
        out["precompte_rate"] = D(0) if partner.counter_customer else precompte_for(company, partner)
    return out


def check_credit_limit(company, user, doc, previous_ttc=0, force=False):
    """§13.9 : seuil d'endettement sur commande et facture de vente. Un utilisateur ayant le droit
    « Dépasser le seuil d'endettement » peut forcer explicitement (tracé) ; sinon c'est bloquant."""
    p = doc.partner
    if doc.direction != "SALE" or doc.kind not in ("ORDER", "INVOICE") or not p.credit_limit:
        return
    st = settings_for(company)
    if st.allow_over_limit:
        return
    bal = partner_balance(p)
    new = doc.total_ttc - previous_ttc - (doc.advance if doc.kind == "INVOICE" else 0)
    if doc.kind == "ORDER":  # une commande n'est pas encore une créance : on l'ajoute à l'encours
        new = doc.total_ttc - previous_ttc
    if bal + new > p.credit_limit:
        if force and user is not None and user.has_priv("BUSINESS.ventes.over_limit"):
            biz_emit("ventes", "over_limit", obj=p, label=f"Seuil d'endettement forcé · {p} · encours {money(bal)} + "
                     f"{money(new)} > {money(p.credit_limit)} XAF")
            return
        raise BusinessError("CREDIT_LIMIT", balance=money(bal), amount=money(new), limit=money(p.credit_limit))


def _check_against_source(doc, rows):
    src = doc.source
    if src is None:
        return []
    errs = []
    grouped = {}
    for row in rows:
        sl = row.get("source_line")
        key = getattr(sl, "pk", None)
        if key in grouped:
            grouped[key]["qty"] += row["qty"]
        else:
            grouped[key] = dict(row)
    rows = list(grouped.values())
    if doc.kind == "DELIVERY" and src.kind == "ORDER":
        for r in rows:
            sl = r.get("source_line")
            rest = sl.qty - sl.qty_delivered if sl is not None else D(0)
            if sl is None or r["qty"] > rest:
                errs.append(msg("DELIVERY_EXCEEDS_ORDER", article=r["label"], qty=_n(r["qty"]), rest=_n(rest)))
    if doc.kind == "RETURN" and src.kind == "DELIVERY":
        for r in rows:
            sl = r.get("source_line")
            if sl is None or r["qty"] > sl.qty - sl.qty_returned:
                errs.append(msg("RETURN_EXCEEDS_DELIVERY", article=r["label"]))
    return errs


def _n(v):
    return STK._q(v)


def _post_advance(company, user, doc, cancel=False):
    """Avance sur facture : encaissement (vente) / décaissement (achat) sur la trésorerie choisie."""
    from apps.treasury.services import invalidate_operation, make_operation
    if doc.advance_operation_id:
        invalidate_operation(doc.advance_operation, user, f"Avance {doc.number} modifiée ou annulée", check_manager=False)
        doc.advance_operation = None
    if not cancel and doc.advance and doc.advance_treasury_id:
        from apps.business.payments import check_treasury
        check_treasury(doc.advance_treasury, "SALE" if doc.direction == "SALE" else "PURCHASE",
                       outflow=doc.advance if doc.direction == "PURCHASE" else 0)
        doc.advance_operation = make_operation(
            company, kind="RECEIPT" if doc.direction == "SALE" else "EXPENSE", group="BUSINESS", treasury=doc.advance_treasury,
            amount=doc.advance, label=f"Avance sur facture {doc.number} · {doc.partner}"[:200], user=user, source="BUSINESS",
            source_ref=doc.number)
    Document.objects.filter(pk=doc.pk).update(advance_operation=doc.advance_operation)


def _stock_for_invoice(company, user, doc, redo=False):
    """Facture directe (sans livraison dans la chaîne) : le stock bouge à l'enregistrement (§12.1)."""
    if doc.kind != "INVOICE" or doc.contract_id or has_delivery_ancestor(doc):
        return
    if redo and doc.stock_moved:
        STK.reverse_moves(company, doc, user, "Facture modifiée")
    moved = False
    wh = doc.warehouse or STK.default_warehouse(company, doc.branch)
    for l in doc.lines.select_related("article", "packaging"):
        item = l.article or l.packaging
        if item is None or (l.article and not l.article.stocked):
            continue
        if wh is None:
            raise BusinessError("NO_WAREHOUSE")
        net = (D(l.line_total) / l.qty).quantize(Decimal("0.01")) if l.qty else D(0)
        origin = "POS" if doc.pos_session_id else "DIRECT_INVOICE"
        if doc.direction == "SALE":
            STK.exit_(company, item, l.qty, origin, warehouse=None, on=doc.date, unit_price=net, document=doc,
                      reference=doc.number, user=user)
        else:
            STK.entry(company, item, wh, l.qty, net, origin, on=doc.date, document=doc, reference=doc.number, user=user)
        moved = True
    if moved != doc.stock_moved:
        doc.stock_moved = moved
        Document.objects.filter(pk=doc.pk).update(stock_moved=moved)


RATE_FIELDS = [("rebate_rate", "Rabais"), ("cash_discount_rate", "Escompte"), ("vat_rate", "TVA"),
               ("precompte_rate", "Précompte"), ("excise_rate", "Droit d'accise"), ("abatement_rate", "Abattement")]
ARCHIVE_FIELDS = {"REQUEST": "archive_request", "QUOTE": "archive_quote", "ORDER": "archive_order",
                  "DELIVERY": "archive_delivery", "RETURN": "archive_return", "INVOICE": "archive_invoice",
                  "CREDIT_NOTE": "archive_credit_note"}


def _check_header(company, kind, header):
    """Taux d'en-tête entre 0 et 100 %, montants positifs, date dans un exercice ouvert et après l'archivage."""
    errs = []
    for f, label in RATE_FIELDS + ([("discount", "Remise")] if header.get("discount_type") == "PERCENT" else []):
        v = header.get(f)
        if v is not None and not 0 <= D(v) <= 100:
            errs.append(msg("DOC_RATE", field=label))
    for f, label in (("discount", "Remise"), ("transport_fee", "Frais de transport"), ("advance", "Avance")):
        v = header.get(f)
        if v is not None and D(v) < 0 and not (f == "discount" and header.get("discount_type") == "PERCENT"):
            errs.append(msg("DOC_NEGATIVE", field=label))
    on = header.get("date")
    if on is not None:
        from apps.accounting.models import FiscalYear
        years = FiscalYear.objects.filter(company=company).exclude(status=FiscalYear.CANCELLED)
        if years.exists() and not years.filter(status=FiscalYear.OPEN, start_date__lte=on, end_date__gte=on).exists():
            errs.append(msg("YEAR_NOT_OPEN"))
        limit = getattr(settings_for(company), ARCHIVE_FIELDS.get(kind, ""), None)
        if limit and on <= limit:
            errs.append(msg("DOC_ARCHIVED_DATE", date=limit.strftime("%d/%m/%Y")))
    return errs


@transaction.atomic
def save_document(company, user, doc, direction, kind, header, rows, source=None, number=None, pos_session=None, prepaid=0,
                  force_limit=False, force_price=False):
    """Crée ou met à jour un document et ses lignes.
    rows = [{ref, label, qty, unit_price, rate, source_line(id)}]."""
    is_new = doc is None
    st = settings_for(company)
    if source is not None:
        source = Document.objects.select_for_update().filter(company=company, pk=source.pk).first()
        if source is None or source.direction != direction or source.partner_id != getattr(header.get("partner"), "pk", None):
            raise BusinessError("STATUS_INCOMPATIBLE")
        if is_new:
            conversion_check(source, kind)
    elif not is_new:
        source = doc.source
    if not is_new:
        r = editable_reason(doc)
        if r:
            raise BusinessError("DOC_NOT_EDITABLE_RAW", text=r)
    errs, line_errs, resolved = [], {}, []
    partner = header.get("partner")
    if partner is None or partner.status == "TRASHED" or partner.role != (Partner.CUSTOMER if direction == "SALE" else Partner.SUPPLIER):
        errs.append(msg("DOC_PARTNER_SALE" if direction == "SALE" else "DOC_PARTNER_PURCHASE"))
    elif partner.counter_customer and not (direction == "SALE" and kind == "INVOICE"):
        errs.append(msg("COUNTER_ONLY_INVOICE"))
    if header.get("date") is None:
        errs.append(msg("REQUIRED") + " : date")
    if header.get("branch") is None:
        errs.append(msg("REQUIRED") + " : agence")
    errs += _check_header(company, kind, header)
    src_lines = {}
    if source is not None:
        src_lines = {str(l.pk): l for l in source.lines.all()}
    for i, r in enumerate(rows):
        if not (r.get("ref") or r.get("label")):
            continue
        item = resolve_item(company, r.get("ref"))
        qty, price, rate = D(r.get("qty")), D(r.get("unit_price")), D(r.get("rate"))
        label = (r.get("label") or (item.name if item else "")).strip()[:200]
        e = ""
        if r.get("ref") and item is None:
            e = msg("LINE_UNKNOWN_ITEM")
        elif item is not None and not item.active and is_new:
            e = msg("LINE_INACTIVE_ITEM")
        elif not qty > 0:
            e = msg("LINE_QTY")
        elif kind not in NO_PRICE and price < 0:
            e = msg("LINE_PRICE")
        elif not 0 <= rate <= 100:
            e = msg("LINE_RATE")
        elif kind == "CONTRACT" and not (isinstance(item, Article) and item.recurring):
            e = msg("LINE_NOT_RECURRING")
        elif (direction == "SALE" and kind not in NO_PRICE + ("CREDIT_NOTE",) and isinstance(item, Article) and item.min_price
              and price < item.min_price and not (force_price and user is not None and user.has_priv("BUSINESS.articles.under_min"))):
            e = msg("LINE_UNDER_MIN", min=money(item.min_price))
        if e:
            line_errs[len(resolved)] = e
        if kind in NO_PRICE:
            price, rate = D(0), D(0)
        resolved.append({"item": item, "label": label or "—", "qty": qty, "unit_price": price, "rate": rate,
                         "source_line": src_lines.get(str(r.get("source_line") or ""))})
    if not resolved:
        errs.append(msg("DOC_NO_LINES"))
    if line_errs:
        errs.append(msg("ENTRY_LINES_ERR", n=len(line_errs)))
    if kind == "CONTRACT" and header.get("period_end") and header.get("period_start") and header["period_end"] <= header["period_start"]:
        errs.append(msg("CONTRACT_DATES"))
    if errs:
        raise DocInvalid(errs, line_errs)
    if is_new:
        doc = Document(company=company, direction=direction, kind=kind, status=initial_status(kind), source=source,
                       pos_session=pos_session)
    # Only the previous customer's balance already includes the old invoice.
    previous_ttc = (doc.total_ttc - doc.advance
                    if not is_new and kind == "INVOICE" and doc.partner_id == partner.pk else 0)
    prev_advance = None if is_new else (doc.advance, doc.advance_treasury_id)
    for f in HEADER_FIELDS:
        if f in header:
            setattr(doc, f, header[f])
    if kind in NO_PRICE:
        doc.vat_rate = doc.precompte_rate = doc.excise_rate = D(0)
    if kind == "CONTRACT" and not doc.reference_date:
        doc.reference_date = doc.period_start
    # totaux
    t = totals([(r["qty"], r["unit_price"], r["rate"]) for r in resolved], doc)
    for k, v in t.items():
        setattr(doc, k, v)
    if kind == "INVOICE":
        if doc.advance > doc.total_ttc:
            raise DocInvalid([msg("ADVANCE_TOO_HIGH")])
        if doc.advance and not doc.advance_treasury_id:
            raise DocInvalid([msg("ADVANCE_TREASURY")])
        # une avance est un règlement : mêmes droits que la saisie d'un encaissement / paiement
        if (user is not None and prev_advance != (doc.advance, doc.advance_treasury_id) and (doc.advance or (prev_advance or (0,))[0])
                and not user.has_priv("BUSINESS.reglements.create")):
            raise DocInvalid([msg("ADVANCE_PRIV")])
    errs = _check_against_source(doc, resolved)
    if errs:
        raise DocInvalid(errs)
    check_credit_limit(company, user, doc, previous_ttc + prepaid, force=force_limit)
    if is_new:
        doc.save()
        if kind == "TEMP_INVOICE":
            doc.number = number or f"TMP-{doc.pk.hex[:6].upper()}"
        else:
            doc.number = number or next_number(company, NUMBER_KEY[kind], doc.date, doc.branch, direction,
                                               exists=lambda c: Document.all_objects.filter(company=company, direction=direction,
                                                                                            kind=kind, number=c).exists())
        doc.save(update_fields=["number"])
    else:
        doc.save()
        doc.lines.all().delete()
    DocumentLine.objects.bulk_create([DocumentLine(
        document=doc, position=i, article=r["item"] if isinstance(r["item"], Article) else None,
        packaging=r["item"] if isinstance(r["item"], Packaging) else None, label=r["label"], qty=r["qty"],
        unit_price=r["unit_price"], line_discount_rate=r["rate"],
        line_total=_lt(r), source_line=r["source_line"],
        promotion=(r["item"].promotion if isinstance(r["item"], Article) and r["item"].promotion_id and r["rate"]
                   and r["item"].promotion.rate == r["rate"] else None)) for i, r in enumerate(resolved)])
    if kind == "INVOICE":
        _stock_for_invoice(company, user, doc, redo=not is_new)
        if prev_advance != (doc.advance, doc.advance_treasury_id):
            _post_advance(company, user, doc)
        sync_paid(doc)
    if is_new and source is not None:
        _after_conversion(company, user, source, doc)
    if is_new and kind == "CONTRACT":
        ContractEvent.objects.create(contract=doc, event="CREATED", date=doc.date, user=user)
    biz_emit(function_of(direction), "create" if is_new else "edit", obj=doc,
             label=f"{'Création' if is_new else 'Modification'} · {KIND_LABEL[kind]} {doc.number} · {doc.partner}"
                   + (f" · depuis {source.number}" if is_new and source else ""))
    return doc


def _lt(r):
    from apps.business.services import line_total
    return line_total(r["qty"], r["unit_price"], r["rate"])


def _after_conversion(company, user, source, doc):
    if source.kind == "REQUEST" and source.status == "OPEN":
        Document.objects.filter(pk=source.pk).update(status="PROCESSED")
    if source.kind == "QUOTE" and source.status == "DRAFT":
        Document.objects.filter(pk=source.pk).update(status="VALIDATED")


# ─── Transformation (chaîne documentaire) ───────────────────────────────────
def quote_expiry(doc):
    return doc.date + timedelta(days=doc.validity_days or 30)


def conversion_check(doc, kind):
    if kind not in NEXT.get(doc.kind, []):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if doc.status == "CANCELLED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    if doc.kind == "QUOTE" and quote_expiry(doc) < timezone.localdate():
        raise BusinessError("QUOTE_EXPIRED", date=quote_expiry(doc).strftime("%d/%m/%Y"))
    if doc.kind == "ORDER" and kind == "DELIVERY" and all(l.qty_delivered >= l.qty for l in doc.lines.all()):
        raise BusinessError("ORDER_DELIVERED")
    if kind == "INVOICE" and doc.children.filter(kind="INVOICE", is_deleted=False).exclude(status="CANCELLED").exists():
        raise BusinessError("ALREADY_INVOICED", number=doc.number)
    if (doc.kind == "RETURN" and kind == "CREDIT_NOTE"
            and doc.children.filter(kind="CREDIT_NOTE", is_deleted=False).exclude(status="CANCELLED").exists()):
        raise BusinessError("ALREADY_CREDITED", number=doc.number)
    if doc.kind == "DELIVERY" and kind == "RETURN" and doc.status != "DELIVERED":
        raise BusinessError("RETURN_NEEDS_DELIVERY")
    if doc.kind == "RETURN" and doc.status != "RETURNED":
        raise BusinessError("CREDIT_NEEDS_RETURN")


def conversion_preset(company, doc, kind):
    """Brouillon prérempli du document suivant (rien n'est écrit) : en-tête et lignes reprises."""
    conversion_check(doc, kind)
    h = defaults(company, doc.direction, kind, doc.partner)
    for f in ("branch", "partner", "discount_type", "discount", "rebate_rate", "cash_discount_rate", "excise_rate", "abatement_rate",
              "transport_fee", "delivery_mode", "delivery_name", "delivery_address", "delivery_phone", "packaging_mode",
              "deposit_days", "warehouse", "payment_mode", "comment"):
        h[f] = getattr(doc, f)
    if doc.kind != "REQUEST":
        h["vat_rate"], h["precompte_rate"] = doc.vat_rate, doc.precompte_rate
    if kind == "CREDIT_NOTE":
        h["reason"] = "RETURNED_GOODS" if doc.kind == "RETURN" else "OFF_INVOICE_DISCOUNT"
    rows = []
    for l in doc.lines.select_related("article", "packaging"):
        qty = l.qty
        if doc.kind == "ORDER" and kind == "DELIVERY":
            qty = l.qty - l.qty_delivered
        if doc.kind == "DELIVERY" and kind == "RETURN":
            qty = l.qty - l.qty_returned
        if qty <= 0:
            continue
        price, rate = l.unit_price, l.line_discount_rate
        if doc.kind == "REQUEST" and l.article:
            p = unit_price(l.article, qty, doc.direction)
            price, rate = p.unit_price, p.discount
        rows.append({"ref": l.item.ref if l.item else "", "label": l.label, "qty": qty, "unit_price": price, "rate": rate,
                     "source_line": str(l.pk)})
    return h, rows


# ─── Transitions (§12.1) ────────────────────────────────────────────────────
def _set(doc, status, user, label, reason=""):
    doc.status = status
    if reason:
        doc.cancel_reason = reason[:200]
    doc.save(update_fields=["status", "cancel_reason", "updated_at"])
    biz_emit(function_of(doc.direction), "status", obj=doc, label=f"{label} · {doc.number}" + (f" · {reason}" if reason else ""))


def _guard_lock(doc):
    if doc.locked:
        raise BusinessError("DOC_LOCKED")


def treat(company, user, doc, note=""):
    _set(doc, "PROCESSED", user, "Demande traitée")


def reopen(company, user, doc, note=""):
    _set(doc, "OPEN", user, "Demande réouverte")


def validate_quote(company, user, doc, note=""):
    if quote_expiry(doc) < timezone.localdate():
        raise BusinessError("QUOTE_EXPIRED", date=quote_expiry(doc).strftime("%d/%m/%Y"))
    _set(doc, "VALIDATED", user, "Devis validé")


def invalidate_quote(company, user, doc, note=""):
    if doc.children.filter(is_deleted=False).exclude(status="CANCELLED").exists():
        raise BusinessError("DOC_HAS_CHILDREN")
    _set(doc, "DRAFT", user, "Devis invalidé")


def cancel(company, user, doc, note=""):
    """Annulation (motif) : libère les réservations, contre-passe le stock d'une facture directe, annule l'avance."""
    _guard_lock(doc)
    if doc.kind in ("INVOICE", "CREDIT_NOTE") and has_payments(doc):
        raise BusinessError("INVOICE_HAS_PAYMENTS")
    if doc.children.filter(is_deleted=False).exclude(status="CANCELLED").exists():
        raise BusinessError("DOC_HAS_CHILDREN")
    if doc.kind == "INVOICE":
        if doc.stock_moved:
            STK.reverse_moves(company, doc, user, f"Facture annulée · {note}")
        if doc.advance_operation_id:
            _post_advance(company, user, doc, cancel=True)
        doc.paid_amount = 0
        doc.save(update_fields=["paid_amount"])
    _set(doc, "CANCELLED", user, "Annulation", note)


def _order_status(order):
    lines = list(order.lines.all())
    if all(l.qty_delivered >= l.qty for l in lines):
        s = "DELIVERED"
    elif any(l.qty_delivered > 0 for l in lines):
        s = "PARTIALLY_DELIVERED"
    else:
        s = "NOT_DELIVERED"
    Document.objects.filter(pk=order.pk).update(status=s)


@transaction.atomic
def deliver(company, user, doc, note=""):
    """Valider la livraison : achat = entrée en stock ; vente = sortie FEFO (consigne d'emballages) ;
    quantités livrées reportées sur la commande d'origine."""
    Document.objects.select_for_update().get(company=company, pk=doc.pk)
    doc.refresh_from_db()
    if doc.kind != "DELIVERY" or doc.status != "NOT_DELIVERED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    order = Document.objects.select_for_update().get(pk=doc.source_id) if doc.source_id and doc.source.kind == "ORDER" else None
    lines = list(doc.lines.select_related("article", "packaging", "source_line"))
    errors = _check_against_source(doc, [{"source_line": l.source_line, "qty": l.qty, "label": l.label} for l in lines])
    if errors:
        raise DocInvalid(errors)
    wh = doc.warehouse or STK.default_warehouse(company, doc.branch)
    for l in lines:
        item = l.item
        if item is not None and not (l.article and not l.article.stocked):
            net = (D(l.line_total) / l.qty).quantize(Decimal("0.01"))
            if doc.direction == "SALE":
                origin = "DEPOSIT" if (l.packaging_id and doc.packaging_mode == "DEPOSIT") else "DELIVERY"
                STK.exit_(company, item, l.qty, origin, warehouse=doc.warehouse, on=doc.date, unit_price=net, document=doc,
                          reference=doc.number, user=user, exclude_order=order)
            else:
                if wh is None:
                    raise BusinessError("NO_WAREHOUSE")
                STK.entry(company, item, wh, l.qty, net, "DELIVERY", on=doc.date, document=doc, reference=doc.number, user=user)
        if l.source_line_id:
            sl = l.source_line
            sl.qty_delivered = sl.qty_delivered + l.qty
            sl.save(update_fields=["qty_delivered"])
    if order is not None:
        _order_status(order)
    _set(doc, "DELIVERED", user, "Livraison validée")


@transaction.atomic
def undeliver(company, user, doc, note=""):
    if doc.children.filter(is_deleted=False).exclude(status="CANCELLED").exists():
        raise BusinessError("DOC_HAS_CHILDREN")
    STK.reverse_moves(company, doc, user, f"Livraison invalidée · {note}")
    for l in doc.lines.select_related("source_line"):
        if l.source_line_id:
            sl = l.source_line
            sl.qty_delivered = max(D(0), sl.qty_delivered - l.qty)
            sl.save(update_fields=["qty_delivered"])
    if doc.source and doc.source.kind == "ORDER":
        _order_status(doc.source)
    _set(doc, "NOT_DELIVERED", user, "Livraison invalidée", note)


@transaction.atomic
def do_return(company, user, doc, note=""):
    """Valider le retour : vente = entrée en stock au coût (emplacement R1) ; achat = sortie."""
    Document.objects.select_for_update().get(company=company, pk=doc.pk)
    doc.refresh_from_db()
    if doc.kind != "RETURN" or doc.status != "NOT_RETURNED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    delivery = Document.objects.select_for_update().get(pk=doc.source_id) if doc.source_id and doc.source.kind == "DELIVERY" else None
    lines = list(doc.lines.select_related("article", "packaging", "source_line"))
    errors = _check_against_source(doc, [{"source_line": l.source_line, "qty": l.qty, "label": l.label} for l in lines])
    if errors:
        raise DocInvalid(errors)
    wh = doc.warehouse or (delivery.warehouse if delivery else None) or STK.default_warehouse(company, doc.branch)
    for l in lines:
        item = l.item
        if item is not None and not (l.article and not l.article.stocked):
            if doc.direction == "SALE":
                cost = _delivered_cost(delivery, item) if delivery else (item.purchase_price if l.article else item.deposit_price)
                STK.entry(company, item, wh, l.qty, cost, "RETURN", location="R1", on=doc.date, document=doc,
                          reference=doc.number, user=user, same_lot=False)
            else:
                STK.exit_(company, item, l.qty, "RETURN", warehouse=doc.warehouse, on=doc.date, document=doc,
                          reference=doc.number, user=user, allow_expired=True)
        if l.source_line_id:
            sl = l.source_line
            sl.qty_returned = sl.qty_returned + l.qty
            sl.save(update_fields=["qty_returned"])
    _set(doc, "RETURNED", user, "Retour validé")


def _delivered_cost(delivery, item):
    f = {"lot__article": item} if isinstance(item, Article) else {"lot__packaging": item}
    ms = delivery.stock_moves.filter(direction="OUT", **f)
    q = sum((m.qty for m in ms), D(0))
    return (sum((m.qty * m.unit_cost for m in ms), D(0)) / q).quantize(Decimal("0.01")) if q else \
        (item.purchase_price if isinstance(item, Article) else item.deposit_price)


def lock(company, user, doc, note=""):
    doc.locked = True
    doc.save(update_fields=["locked", "updated_at"])
    biz_emit(function_of(doc.direction), "lock", obj=doc, label=f"Verrouillée · {doc.number}")


def unlock(company, user, doc, note=""):
    doc.locked = False
    doc.save(update_fields=["locked", "updated_at"])
    biz_emit(function_of(doc.direction), "unlock", obj=doc, label=f"Déverrouillée · {doc.number}" + (f" · {note}" if note else ""))


def chain(doc):
    """Ancêtres puis descendants (ordre chronologique) pour la fiche."""
    up, s = [], doc.source
    while s is not None:
        up.insert(0, s)
        s = s.source
    down, todo = [], list(doc.children.filter(is_deleted=False))
    while todo:
        d = todo.pop(0)
        down.append(d)
        todo.extend(d.children.filter(is_deleted=False))
    return up + [doc] + sorted(down, key=lambda d: (d.date, d.created_at))


def archive_documents(company):
    """§13.14 : les documents antérieurs à la date d'archivage de leur type sortent des listes."""
    from apps.sync.guard import require_financial_write
    require_financial_write('business.document')
    st = settings_for(company)
    n = 0
    for kind, field in ARCHIVE_FIELDS.items():
        d = getattr(st, field)
        qs = Document.objects.filter(company=company, kind=kind)
        n += qs.filter(date__lte=d, archived=False).update(archived=True) if d else 0
        qs.filter(archived=True).filter(Q(date__gt=d) if d else Q()).update(archived=False)
    return n
