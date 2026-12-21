"""G-Business — règlements (§11.1, §13.7), opérations diverses (§11.4, §13.13), trésorerie (§13.8).

Chaque mouvement d'argent est posté dans la Trésorerie partagée (treasury.Operation, source BUSINESS) :
les soldes des banques et caisses sont donc les mêmes dans tous les modules."""
import hashlib
import json
import re

from apps.tenancy import db as transaction
from django.db.models import Sum
from django.utils import timezone

from apps.business.documents import partner_balance, sync_paid
from apps.business.models import Allocation, CashCount, Document, Operation, Partner, Settlement
from apps.business.services import biz_emit, money, next_number
from apps.core.errors import BusinessError

CASHED_AT_ONCE = ("CASH", "TRANSFER", "DEPOSIT", "MOBILE_MONEY", "OFFSET")


def balance(t):
    from apps.treasury.services import balance as tb
    return tb(t)


def check_treasury(t, use, outflow=0):
    """Trésorerie autorisée pour l'usage (ventes / achats / opérations diverses), active, caisse ouverte,
    et solde minimal respecté pour une sortie."""
    if t is None:
        raise BusinessError("PAY_TREASURY")
    from apps.treasury.models import Treasury
    t.refresh_from_db(from_queryset=Treasury.objects.select_for_update())
    if not t.active:
        raise BusinessError("TREASURY_INACTIVE", treasury=t.code)
    if t.kind == "CASH" and t.closed:
        raise BusinessError("CASH_DESK_CLOSED", desk=t.code)
    flag = {"SALE": "use_sale", "PURCHASE": "use_purchase", "MISC": "use_misc", "DEPOSIT": "use_deposit"}.get(use)
    if flag and not getattr(t, flag):
        raise BusinessError("TREASURY_USE", treasury=t.code)
    if outflow:
        b = balance(t)
        if b - outflow < (t.min_balance or 0):
            raise BusinessError("TREASURY_MIN_BALANCE", treasury=t.label, balance=money(b), min=money(t.min_balance or 0))


def _post(company, user, kind, t, amount, label, ref, counter=None):
    from apps.treasury.services import make_operation
    return make_operation(company, kind=kind, group="BUSINESS", treasury=t, amount=amount, label=label[:200], user=user,
                          source="BUSINESS", source_ref=ref[:60], counter=counter)


def _unpost(user, ops, reason):
    from apps.treasury.services import invalidate_operation
    for op in ops:
        if op.status == "VALIDATED":
            invalidate_operation(op, user, reason[:200], check_manager=False)


# ─── Règlements ─────────────────────────────────────────────────────────────
def open_documents(partner, direction, include=()):
    """Factures ouvertes du tiers (reste > 0), la plus ancienne d'abord."""
    qs = Document.objects.filter(partner=partner, direction=direction, kind="INVOICE", is_deleted=False) \
        .exclude(status="CANCELLED").order_by("date", "created_at")
    return [d for d in qs if d.rest > 0 or d.pk in include]


def auto_split(amount, docs, focus=None, rests=None):
    """Répartition automatique : la facture ciblée d'abord, puis la plus ancienne ; le reste = dépôt sur compte."""
    left, out = int(amount or 0), []
    order = ([d for d in docs if d.pk == getattr(focus, "pk", focus)] + [d for d in docs if d.pk != getattr(focus, "pk", focus)])
    for d in order:
        if left <= 0:
            break
        rest = rests.get(d.pk, d.rest) if rests else d.rest
        a = min(left, rest)
        if a > 0:
            out.append((d, a))
            left -= a
    return out


def _status_for(mode):
    return "CASHED" if mode in CASHED_AT_ONCE else "PORTFOLIO"


def _checked_allocations(company, partner, direction, allocations, refund=False):
    """Lock current documents and check the cumulative amount per document."""
    grouped = {}
    for doc, amount in allocations:
        if amount <= 0:
            raise BusinessError("PAY_AMOUNT")
        if doc.pk not in grouped:
            current = Document.objects.select_for_update().filter(company=company, pk=doc.pk).first()
            if (current is None or current.partner_id != partner.pk or current.direction != direction
                    or current.kind != ("CREDIT_NOTE" if refund else "INVOICE") or current.status == "CANCELLED"):
                raise BusinessError("ALLOC_PARTNER")
            grouped[doc.pk] = [current, 0]
        grouped[doc.pk][1] += amount
    for doc, amount in grouped.values():
        if amount > doc.rest:
            raise BusinessError("ALLOC_EXCEEDS_REST", number=doc.number)
    return list(grouped.values())


def _post_settlement(company, user, s):
    """Encaissé : mouvement de trésorerie (entrée pour un client, sortie pour un fournisseur ; inverse pour un
    remboursement d'avoir) + frais bancaires."""
    if s.kind == "OFFSET" or s.treasury_id is None:
        return
    money_in = (s.direction == "SALE") != (s.kind == "REFUND")
    ops = [_post(company, user, "RECEIPT" if money_in else "EXPENSE", s.treasury, s.amount,
                 f"{'Encaissement' if money_in else 'Paiement'} {s.number} · {s.partner}", s.number)]
    if s.bank_fee:
        ops.append(_post(company, user, "EXPENSE", s.treasury, s.bank_fee, f"Frais bancaires {s.number}", s.number))
    s.treasury_operations.add(*ops)


@transaction.atomic
def create_settlement(company, user, direction, data, allocations):
    """data = {partner, kind, mode, date, treasury, amount, bank_fee, withholding, number, due_date, branch, credit_note} ;
    allocations = [(document, montant)]."""
    key = data.get('request_key') or ''
    digest = ''
    if key:
        if not isinstance(key, str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,64}', key):
            raise BusinessError('PAY_REQUEST_REUSED')
        # One company row serializes keyed creates, including offset payments
        # without a treasury. The receipt itself survives cancellation/deletion.
        from apps.core.models import Company
        Company.objects.select_for_update(no_key=True).get(pk=company.pk)
        signature = {'actor': str(user.pk), 'direction': direction,
                     'data': {k: str(getattr(v, 'pk', v)) for k, v in data.items() if k != 'request_key'},
                     'allocations': sorted((str(doc.pk), str(amount)) for doc, amount in allocations)}
        digest = hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest()
        existing = Settlement.all_objects.filter(company=company, request_key=key).first()
        if existing:
            if existing.request_hash != digest:
                raise BusinessError('PAY_REQUEST_REUSED')
            return existing
    partner = data["partner"]
    amount, fee, wh = int(data.get("amount") or 0), int(data.get("bank_fee") or 0), int(data.get("withholding") or 0)
    kind, mode = data.get("kind") or "INVOICES", data.get("mode") or "CASH"
    if amount <= 0 or fee < 0 or wh < 0:
        raise BusinessError("PAY_AMOUNT", field="amount")
    if (partner is None or partner.company_id != company.pk or partner.status == "TRASHED"
            or partner.role != ("CUSTOMER" if direction == "SALE" else "SUPPLIER")):
        raise BusinessError("DOC_PARTNER_SALE" if direction == "SALE" else "DOC_PARTNER_PURCHASE", field="partner")
    if kind not in dict(Settlement._meta.get_field("kind").choices) or mode not in dict(Settlement._meta.get_field("mode").choices):
        raise BusinessError("STATUS_INCOMPATIBLE")
    credit_note = data.get("credit_note")
    if kind in ("OFFSET", "REFUND"):
        credit_note = Document.objects.select_for_update().filter(company=company, pk=getattr(credit_note, "pk", None),
                                                                  kind="CREDIT_NOTE", partner=partner, direction=direction).first()
        if credit_note is None or credit_note.status == "CANCELLED":
            raise BusinessError("ALLOC_PARTNER")
        if amount + wh > credit_note.rest:
            raise BusinessError("ALLOC_EXCEEDS_REST", number=credit_note.number)
        if kind == "REFUND" and any(d.pk != credit_note.pk for d, _a in allocations):
            raise BusinessError("ALLOC_PARTNER")
    elif credit_note is not None or mode == "OFFSET":
        raise BusinessError("STATUS_INCOMPATIBLE")
    if partner.counter_customer and not data.get("pos_session"):
        raise BusinessError("COUNTER_NO_SETTLEMENT", field="partner")
    t = data.get("treasury")
    money_in = (direction == "SALE") != (kind == "REFUND")
    if kind != "OFFSET":
        check_treasury(t, direction, outflow=0 if money_in else amount + fee)
    allocations = _checked_allocations(company, partner, direction, allocations, refund=kind == "REFUND")
    total_alloc = sum(a for _d, a in allocations)
    if total_alloc > amount + wh:
        raise BusinessError("ALLOC_EXCEEDS_AMOUNT")
    number = (data.get("number") or "").strip()
    if number:
        if Settlement.objects.filter(company=company, number=number, treasury=t).exists():
            raise BusinessError("NUMBER_EXISTS", field="number")
    else:
        number = next_number(company, "recu", data.get("date"), exists=lambda c: Settlement.all_objects.filter(company=company,
                                                                                                                number=c).exists())
    s = Settlement.objects.create(company=company, direction=direction, number=number, branch=data.get("branch"),
                                  partner=partner, kind=kind, mode=mode, date=data.get("date") or timezone.localdate(),
                                  treasury=t if kind != "OFFSET" else None, amount=amount, bank_fee=fee, withholding=wh,
                                  status="CASHED" if kind == "OFFSET" else _status_for(mode), due_date=data.get("due_date"),
                                  credit_note=credit_note, pos_session=data.get("pos_session"),
                                  request_key=key, request_hash=digest)
    for d, a in allocations:
        Allocation.objects.create(settlement=s, document=d, amount=a)
    if s.status == "CASHED":
        _post_settlement(company, user, s)
    for d, _a in allocations:
        sync_paid(d)
    if s.credit_note_id:
        sync_paid(s.credit_note)
    biz_emit("reglements", "create", obj=s, label=f"{'Encaissement' if money_in else 'Paiement'} {s.number} · {partner} · "
             f"{money(amount)} XAF · " + (", ".join(f"{d.number} {money(a)}" for d, a in allocations) or "dépôt sur compte"))
    return s


@transaction.atomic
def remit(company, user, s, note=""):
    s.refresh_from_db(from_queryset=Settlement.objects.select_for_update().filter(company=company))
    if s.status != "PORTFOLIO":
        raise BusinessError("STATUS_INCOMPATIBLE")
    s.status, s.remit_date = "REMITTED", timezone.localdate()
    s.save(update_fields=["status", "remit_date", "updated_at"])
    biz_emit("reglements", "remit", obj=s, label=f"Remis à l'encaissement · {s.number}")


@transaction.atomic
def cash(company, user, s, note=""):
    s.refresh_from_db(from_queryset=Settlement.objects.select_for_update().filter(company=company))
    if s.status not in ("PORTFOLIO", "REMITTED"):
        raise BusinessError("STATUS_INCOMPATIBLE")
    money_in = (s.direction == "SALE") != (s.kind == "REFUND")
    check_treasury(s.treasury, s.direction, outflow=0 if money_in else s.amount + s.bank_fee)
    s.status = "CASHED"
    s.save(update_fields=["status", "updated_at"])
    _post_settlement(company, user, s)
    biz_emit("reglements", "cash", obj=s, label=f"Encaissé · {s.number}")


@transaction.atomic
def cancel_settlement(company, user, s, note):
    """Invalider : désaffecte les factures (elles se rouvrent) et contre-passe le mouvement de trésorerie."""
    s.refresh_from_db(from_queryset=Settlement.objects.select_for_update().filter(company=company))
    if s.status == "CANCELLED":
        raise BusinessError("PAYMENT_CANCELLED")
    _unpost(user, s.treasury_operations.all(), f"Règlement {s.number} annulé · {note}")
    s.status, s.cancel_reason = "CANCELLED", note[:200]
    s.save(update_fields=["status", "cancel_reason", "updated_at"])
    for a in s.allocations.select_related("document"):
        sync_paid(a.document)
    if s.credit_note_id:
        sync_paid(s.credit_note)
    biz_emit("reglements", "cancel", obj=s, label=f"Règlement annulé · {s.number} · {note}")


@transaction.atomic
def allocate_deposit(company, user, s, allocations):
    """Affecter plus tard un dépôt sur compte à des factures."""
    s = Settlement.objects.select_for_update().get(company=company, pk=s.pk)
    if s.status == "CANCELLED":
        raise BusinessError("PAYMENT_CANCELLED")
    allocations = _checked_allocations(company, s.partner, s.direction, allocations)
    free = s.amount + s.withholding - (s.allocations.aggregate(a=Sum("amount"))["a"] or 0)
    total = 0
    for d, a in allocations:
        if a > d.rest:
            raise BusinessError("ALLOC_EXCEEDS_REST", number=d.number)
        total += a
    if total > free:
        raise BusinessError("ALLOC_EXCEEDS_AMOUNT")
    for d, a in allocations:
        Allocation.objects.create(settlement=s, document=d, amount=a)
        sync_paid(d)
    if s.kind == "ACCOUNT_DEPOSIT":
        Settlement.objects.filter(pk=s.pk).update(kind="INVOICES")
    biz_emit("reglements", "edit", obj=s, label=f"Affectation du dépôt {s.number} · {money(total)} XAF")


# ─── Opérations diverses (§13.13) ───────────────────────────────────────────
@transaction.atomic
def validate_operation(company, user, op, note=""):
    op.refresh_from_db(from_queryset=Operation.objects.select_for_update().filter(company=company))
    from apps.treasury.services import lock_treasuries
    lock_treasuries(company, op.treasury, op.counter_treasury)
    if op.status != "DRAFT":
        raise BusinessError("STATUS_INCOMPATIBLE")
    if op.amount <= 0:
        raise BusinessError("OP_AMOUNT")
    ops = []
    if op.kind in ("EXPENSE", "INCOME"):
        check_treasury(op.treasury, "MISC", outflow=op.amount if op.kind == "EXPENSE" else 0)
        ops.append(_post(company, user, "EXPENSE" if op.kind == "EXPENSE" else "RECEIPT", op.treasury, op.amount,
                         f"{op.number} · {op.label}", op.number))
    elif op.kind == "TRANSFER":
        if op.counter_treasury_id is None or op.counter_treasury_id == op.treasury_id:
            raise BusinessError("TREASURY_SAME")
        check_treasury(op.treasury, None, outflow=op.amount)
        check_treasury(op.counter_treasury, None)
        ops.append(_post(company, user, "TRANSFER", op.treasury, op.amount, f"{op.number} · {op.label}", op.number,
                         counter=op.counter_treasury))
    elif op.counter_treasury_id:
        # contrepartie de trésorerie : un client qui règle (diminue sa créance) = entrée ; on lui verse = sortie
        money_in = (op.kind == "CUSTOMER") == (op.side == "DECREASE")
        check_treasury(op.counter_treasury, "MISC", outflow=0 if money_in else op.amount)
        ops.append(_post(company, user, "RECEIPT" if money_in else "EXPENSE", op.counter_treasury, op.amount,
                         f"{op.number} · {op.label}", op.number))
    op.status = "VALIDATED"
    op.save(update_fields=["status", "updated_at"])
    op.treasury_operations.add(*ops)
    biz_emit("operations_diverses", "validate", obj=op, label=f"Validée · {op.number} · {money(op.amount)} XAF")


@transaction.atomic
def invalidate_operation(company, user, op, note):
    op.refresh_from_db(from_queryset=Operation.objects.select_for_update().filter(company=company))
    if op.status != "VALIDATED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    _unpost(user, op.treasury_operations.all(), f"Opération {op.number} invalidée · {note}")
    op.status, op.invalidate_reason = "INVALIDATED", note[:200]
    op.save(update_fields=["status", "invalidate_reason", "updated_at"])
    biz_emit("operations_diverses", "invalidate", obj=op, label=f"Invalidée · {op.number} · {note}")


# ─── Caisses : ouverture, fermeture, billetage ──────────────────────────────
def set_desk(company, user, t, closed):
    t.closed = closed
    t.save(update_fields=["closed", "updated_at"])
    biz_emit("caisses", "close" if closed else "open", obj=t, label=f"Caisse {t.code} {'fermée' if closed else 'ouverte'}")


@transaction.atomic
def cash_count(company, user, t, counts, comment="", regularise=False):
    """Billetage : total compté, solde comptable, écart ; régularisation optionnelle par une opération
    (Manquant / Excédent de caisse)."""
    total = sum(int(counts.get(k) or 0) * v for k, _l, v in CashCount.DENOMINATIONS)
    book = balance(t)
    c = CashCount.objects.create(company=company, treasury=t, user=user, counts={k: int(counts.get(k) or 0)
                                                                                 for k, _l, _v in CashCount.DENOMINATIONS},
                                 counted_total=total, book_balance=book, gap=total - book, comment=comment[:200])
    if regularise and c.gap:
        kind = "INCOME" if c.gap > 0 else "EXPENSE"
        op = Operation.objects.create(company=company, kind=kind, number=next_number(company, "recette" if kind == "INCOME"
                                                                                        else "depense"),
                                      treasury=t, branch=t.branch, amount=abs(c.gap),
                                      label=("Excédent de caisse" if c.gap > 0 else "Manquant de caisse") + f" · billetage {t.code}")
        if t.closed:
            raise BusinessError("CASH_DESK_CLOSED", desk=t.code)
        validate_operation(company, user, op)
    biz_emit("caisses", "count", obj=t, label=f"Billetage {t.code} : compté {money(total)} XAF · écart {money(c.gap)} XAF")
    return c


def treasury_moves(company, t, d1, d2):
    """Relevé d'une trésorerie : toutes les opérations validées de la Trésorerie partagée (tous modules)."""
    from apps.treasury.models import Operation as TOp
    from django.db.models import Q
    qs = TOp.objects.filter(company=company, date__range=(d1, d2)).filter(Q(treasury=t) | Q(counter_treasury=t)) \
        .filter(Q(status="VALIDATED") | Q(status="INVALIDATED")).order_by("date", "created_at")
    return qs


def partner_open_total(partner):
    return partner_balance(partner)
