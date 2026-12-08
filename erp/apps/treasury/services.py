"""Trésorerie (§14.12, §14.13) : sessions de caisse, journal des opérations,
registre des encaissements. Les soldes sont CALCULÉS depuis les écritures
(paiements en espèces des sessions + opérations validées) : aucune dérive possible."""
from django.db import transaction
from django.db.models import Q, Sum
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.services.notifications import notify
from apps.transport.services import bk_emit, next_number, settings_for
from apps.treasury.models import DENOMINATIONS, OTHER_VALUES, CashSession, ExplanationRequest, Operation, Payment, Treasury

CASH_MODES = ("CASH",)


def lock_treasuries(company, *accounts):
    """Serialize balance writers; callers hold an atomic transaction."""
    ids = {account.pk for account in accounts if account is not None}
    rows = list(Treasury.objects.select_for_update().filter(company=company, pk__in=ids).order_by('pk'))
    if len(rows) != len(ids):
        raise BusinessError('FORBIDDEN')
    return {row.pk: row for row in rows}


def _sum(qs, field="amount"):
    return qs.aggregate(s=Sum(field))["s"] or 0


# ─── Soldes ─────────────────────────────────────────────────────────────────
def balance(t: Treasury):
    ops = Operation.objects.filter(company=t.company, status=Operation.VALIDATED).exclude(source="REVERSAL")
    cash_in = _sum(Payment.objects.filter(treasury=t, mode__in=CASH_MODES))
    non_cash = _sum(Payment.objects.filter(treasury=t).exclude(mode__in=CASH_MODES)) if t.kind != Treasury.CASH else 0
    receipts = _sum(ops.filter(treasury=t, kind=Operation.RECEIPT))
    expenses = _sum(ops.filter(treasury=t, kind=Operation.EXPENSE))
    out_ = _sum(ops.filter(treasury=t, kind=Operation.TRANSFER))
    in_ = _sum(ops.filter(counter_treasury=t, kind=Operation.TRANSFER))
    return (t.opening_balance or 0) + cash_in + non_cash + receipts - expenses - out_ + in_


# ─── Caisses de l'utilisateur ───────────────────────────────────────────────
def is_manager(user, t):
    return user.is_superuser or t.managers.filter(pk=user.pk).exists()


def user_desks(user):
    qs = Treasury.objects.filter(company=user.company, kind=Treasury.CASH, active=True).exclude(nature="MAIN")
    if not user.is_superuser:
        qs = qs.filter(managers=user)
    return qs.order_by("code")


def open_session(t: Treasury):
    return CashSession.objects.filter(treasury=t, status=CashSession.OPEN).first()


@transaction.atomic
def require_session(user, t: Treasury):
    """Session ouverte sur la caisse choisie (l'utilisateur doit en être gestionnaire)."""
    if t is None:
        raise BusinessError("NO_DESK")
    t = Treasury.objects.select_for_update().get(pk=t.pk)
    if not is_manager(user, t):
        raise BusinessError("NOT_A_MANAGER", caisse=t.code)
    s = CashSession.objects.select_for_update().filter(treasury=t, status=CashSession.OPEN).first()
    if s is None:
        raise BusinessError("NO_OPEN_SESSION", caisse=t.code)
    return s


@transaction.atomic
def record_payment(company, source, obj, amount, mode, treasury, user, session=None, reference=""):
    if amount <= 0 or mode == "GIFT":
        return None
    current = require_session(user, treasury)
    if session is not None and session.pk != current.pk:
        raise BusinessError("NO_OPEN_SESSION", caisse=treasury.code)
    session = current
    kw = {"ticket": obj} if source == "TICKET" else {"baggage": obj} if source == "BAGGAGE" else {"parcel": obj}
    return Payment.objects.create(company=company, source=source, session=session, treasury=treasury, amount=amount,
                                  mode=mode, reference=reference, user=user, **kw)


# ─── Totaux d'une session ───────────────────────────────────────────────────
def totals(s: CashSession):
    pays = Payment.objects.filter(session=s)
    cash = pays.filter(mode__in=CASH_MODES)
    ops = Operation.objects.filter(session=s, status=Operation.VALIDATED).exclude(source__in=["CASH_GAP", "SESSION_TRANSFER", "REVERSAL"])
    t = {
        "tickets": _sum(cash.filter(source="TICKET")), "baggage": _sum(cash.filter(source="BAGGAGE")),
        "parcels": _sum(cash.filter(source__in=["PARCEL", "DELIVERY"])),
        "non_cash": _sum(pays.exclude(mode__in=CASH_MODES)),
        "expenses": _sum(ops.filter(kind=Operation.EXPENSE)), "receipts": _sum(ops.filter(kind=Operation.RECEIPT)),
        "n_tickets": pays.filter(source="TICKET").values("ticket").distinct().count(),
    }
    t["sales"] = t["tickets"] + t["baggage"] + t["parcels"]
    t["theoretical"] = s.opening_float + t["sales"] + t["receipts"] - t["expenses"]
    return t


# ─── Cycle de session (§13.5) ───────────────────────────────────────────────
@transaction.atomic
def open_cash_session(t: Treasury, user, opening_float=None, cashier=None):
    cashier = cashier or user
    st = settings_for(t.company)
    if not t.active or t.kind != Treasury.CASH:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if not is_manager(cashier, t):
        raise BusinessError("NOT_A_MANAGER", caisse=t.code)
    if open_session(t):
        raise BusinessError("SESSION_ALREADY_OPEN", caisse=t.code)
    mine = CashSession.objects.filter(cashier=cashier, status=CashSession.OPEN).first()
    if mine:
        raise BusinessError("CASHIER_HAS_SESSION", numero=mine.number)
    pending = ExplanationRequest.objects.filter(treasury=t, status=ExplanationRequest.PENDING).count()
    if pending >= st.max_pending_explanations:
        raise BusinessError("DESK_BLOCKED", n=pending, max=st.max_pending_explanations)
    if opening_float is None:
        opening_float = max(0, balance(t))
    s = CashSession.objects.create(company=t.company, treasury=t, cashier=cashier, opening_float=opening_float,
                                   number=next_number(t.company, "session", t.branch))
    bk_emit("macaisse", "open", obj=s, label=f"{st.label_session_open} · {s.number} · fond {opening_float}")
    return s


def count_total(lines):
    total = 0
    vals = {k: v for k, _l, v in DENOMINATIONS}
    allowed = set(vals) | {k for k, _label in OTHER_VALUES}
    for k, q in (lines or {}).items():
        try:
            q = int(q or 0)
        except (ValueError, TypeError, OverflowError):
            raise BusinessError("AMOUNT_POSITIVE")
        if k not in allowed or q < 0:
            raise BusinessError("AMOUNT_POSITIVE")
        total += q * vals[k] if k in vals else q
    return total


@transaction.atomic
def make_operation(company, *, kind, group, treasury, amount, label, user, source="MANUAL", source_ref="", session=None,
                   trip=None, vehicle=None, type=None, counter=None, status=Operation.VALIDATED, detail=""):
    lock_treasuries(company, treasury, counter)
    prefix = {"EXPENSE": "EXP", "RECEIPT": "REC", "TRANSFER": "TRF"}[kind]
    op = Operation.objects.create(
        company=company, kind=kind, group=group, treasury=treasury, counter_treasury=counter, amount=amount, label=label,
        detail=detail, source=source, source_ref=source_ref, session=session, trip=trip, vehicle=vehicle, type=type,
        status=status, number=_op_number(company, prefix),
        validated_at=timezone.now() if status == Operation.VALIDATED else None,
        validated_by=user if status == Operation.VALIDATED else None)
    return op


def _op_number(company, prefix):
    from apps.core.services.numbering import next_number as core_next
    return core_next(company, f"BKOP:{prefix}", prefix=f"{prefix}-", padding=4)


@transaction.atomic
def close_cash_session(s: CashSession, user, lines, transfer_to=None, observation=""):
    lock_treasuries(s.company, s.treasury, transfer_to)
    s.refresh_from_db(from_queryset=CashSession.objects.select_for_update())
    if s.status != CashSession.OPEN:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if transfer_to is not None and transfer_to.pk == s.treasury_id:
        raise BusinessError("SAME_TREASURY")
    st = settings_for(s.company)
    t = totals(s)
    counted = count_total(lines)
    gap = counted - t["theoretical"]
    s.count_lines = {k: int(v or 0) for k, v in (lines or {}).items() if int(v or 0)}
    s.counted_balance, s.theoretical_balance, s.gap = counted, t["theoretical"], gap
    s.total_tickets, s.total_baggage, s.total_parcels = t["tickets"], t["baggage"], t["parcels"]
    s.total_expenses, s.total_receipts, s.total_non_cash = t["expenses"], t["receipts"], t["non_cash"]
    s.surplus_tolerance, s.shortage_tolerance = st.surplus_tolerance, st.shortage_tolerance
    s.closed_at, s.status, s.observation, s.transfer_to = timezone.now(), CashSession.CLOSED, observation, transfer_to
    s.save()
    ops = []
    if gap:
        subject = st.subject_surplus if gap > 0 else st.subject_shortage
        ops.append(make_operation(s.company, kind="RECEIPT" if gap > 0 else "EXPENSE", group="BRANCH", treasury=s.treasury,
                                  amount=abs(gap), label=f"{subject} · {s.number}", user=user, source="CASH_GAP",
                                  source_ref=s.number, session=s,
                                  detail=f"Compte {st.gl_surplus if gap > 0 else st.gl_shortage}"))
    explanation = None
    if (gap > 0 and gap > st.surplus_tolerance) or (gap < 0 and -gap > st.shortage_tolerance):
        subject = st.subject_surplus if gap > 0 else st.subject_shortage
        explanation = ExplanationRequest.objects.create(
            company=s.company, number=next_number(s.company, "explanation", s.treasury.branch), session=s,
            treasury=s.treasury, due_hours=st.explanation_due_hours, subject=f"{subject} de {abs(gap):,} XAF".replace(",", " "),
            body=f"Merci de justifier l'écart constaté à la fermeture de la session {s.number}.", addressed_to=s.cashier)
        notify(s.company, s.cashier, "INFO", f"Demande d'explication {explanation.number}", explanation.subject,
               link="/transport/tresorerie/demandes/")
    if transfer_to is not None and counted > 0:
        ops.append(make_operation(s.company, kind="TRANSFER", group="TRANSFER", treasury=s.treasury, counter=transfer_to,
                                  amount=counted, label=f"Versement {s.number}", user=user, source="SESSION_TRANSFER",
                                  source_ref=s.number, session=s))
    bk_emit("macaisse", "close", obj=s, label=f"{st.label_session_close} · compté {counted} · écart {gap}")
    return s, ops, explanation


@transaction.atomic
def settle_session(s: CashSession, user):
    if s.status != CashSession.CLOSED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    s.status, s.settled_at, s.settled_by = CashSession.SETTLED, timezone.now(), user
    s.save(update_fields=["status", "settled_at", "settled_by"])
    bk_emit("sessions", "close", obj=s, label=f"Session clôturée · {s.number}")


@transaction.atomic
def reopen_session(s: CashSession, user, reason):
    if s.status not in (CashSession.CLOSED, CashSession.SETTLED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if open_session(s.treasury):
        raise BusinessError("SESSION_ALREADY_OPEN", caisse=s.treasury.code)
    for op in Operation.objects.filter(session=s, source__in=["CASH_GAP", "SESSION_TRANSFER"], status=Operation.VALIDATED):
        invalidate_operation(op, user, f"Réouverture de {s.number} : {reason}", check_manager=False)
    s.status, s.closed_at, s.settled_at, s.reopen_count = CashSession.OPEN, None, None, s.reopen_count + 1
    s.save(update_fields=["status", "closed_at", "settled_at", "reopen_count"])
    bk_emit("sessions", "open", obj=s, label=f"Session rouverte · {reason}")


# ─── Opérations (§13.6) ─────────────────────────────────────────────────────
def has_receipt(op):
    from apps.core.models import Attachment
    return Attachment.objects.filter(object_type="treasury.operation", object_id=op.pk).exists()


@transaction.atomic
def validate_operation(op: Operation, user, check_manager=True):
    op.refresh_from_db(from_queryset=Operation.objects.select_for_update())
    accounts = lock_treasuries(op.company, op.treasury, op.counter_treasury)
    op.treasury = accounts[op.treasury_id]
    if op.status != Operation.DRAFT:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if op.amount <= 0:
        raise BusinessError("AMOUNT_POSITIVE")
    if op.type_id and op.type.receipt_required and not has_receipt(op):
        raise BusinessError("RECEIPT_REQUIRED")
    if not op.treasury.active:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if check_manager and not is_manager(user, op.treasury):
        raise BusinessError("NOT_A_MANAGER", caisse=op.treasury.code)
    if op.kind in (Operation.EXPENSE, Operation.TRANSFER):
        bal = balance(op.treasury)
        if bal - op.amount < op.treasury.min_balance:
            raise BusinessError("INSUFFICIENT_BALANCE", tresorerie=op.treasury.label, solde=f"{bal:,}".replace(",", " "))
    op.status, op.validated_at, op.validated_by = Operation.VALIDATED, timezone.now(), user
    op.save(update_fields=["status", "validated_at", "validated_by"])
    bk_emit("operations", "valid", obj=op, label=f"Opération validée · {op.number} · {op.amount}")


@transaction.atomic
def invalidate_operation(op: Operation, user, reason, check_manager=True):
    op.refresh_from_db(from_queryset=Operation.objects.select_for_update())
    lock_treasuries(op.company, op.treasury, op.counter_treasury)
    if op.status != Operation.VALIDATED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if check_manager and not is_manager(user, op.treasury):
        raise BusinessError("NOT_A_MANAGER", caisse=op.treasury.code)
    opposite = {"EXPENSE": "RECEIPT", "RECEIPT": "EXPENSE", "TRANSFER": "TRANSFER"}[op.kind]
    rev = Operation.objects.create(
        company=op.company, kind=opposite, group=op.group, type=op.type,
        treasury=op.counter_treasury if op.kind == "TRANSFER" else op.treasury,
        counter_treasury=op.treasury if op.kind == "TRANSFER" else None, amount=op.amount,
        label=f"Contre-passation {op.number}", detail=reason, source="REVERSAL", source_ref=op.number,
        status=Operation.VALIDATED, validated_at=timezone.now(), validated_by=user, reversal_of=op,
        number=_op_number(op.company, "ANN"), session=op.session, trip=op.trip, vehicle=op.vehicle)
    op.status, op.invalidated_at, op.invalidation_reason = Operation.INVALIDATED, timezone.now(), reason
    op.save(update_fields=["status", "invalidated_at", "invalidation_reason"])
    bk_emit("operations", "invalid", obj=op, label=f"Opération invalidée · {op.number} · {reason}")
    return rev


def refund(company, *, treasury, user, amount, label, source_ref, code, trip=None):
    """Remboursement : dépense REFUND validée depuis la session ouverte du guichet."""
    if amount <= 0:
        return None
    session = require_session(user, treasury)
    from apps.transport.models import OperationType
    typ = OperationType.objects.filter(company=company, group="REFUND", code=code).first()
    op = make_operation(company, kind="EXPENSE", group="REFUND", treasury=treasury, amount=amount, label=label, user=user,
                        source="REFUND", source_ref=source_ref, session=session, trip=trip, type=typ)
    return op


# ─── Demandes d'explication (§13.7) ─────────────────────────────────────────
def answer(req, text, user):
    if req.status != ExplanationRequest.PENDING:
        raise BusinessError("STATUS_INCOMPATIBLE")
    req.answer, req.answered_on, req.status = text, timezone.now(), ExplanationRequest.ANSWERED
    req.save(update_fields=["answer", "answered_on", "status"])
    bk_emit("demandes", "edit", obj=req, label=f"Réponse enregistrée · {req.number}")


def file_request(req, user):
    if req.status != ExplanationRequest.ANSWERED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    req.status = ExplanationRequest.FILED
    req.save(update_fields=["status"])
    bk_emit("demandes", "close", obj=req, label=f"Demande classée · {req.number}")


def reopen_request(req, user):
    if req.status not in (ExplanationRequest.ANSWERED, ExplanationRequest.FILED):
        raise BusinessError("STATUS_INCOMPATIBLE")
    req.status = ExplanationRequest.PENDING
    req.save(update_fields=["status"])
    bk_emit("demandes", "invalid", obj=req, label=f"Demande invalidée · {req.number}")
