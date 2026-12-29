"""Trésorerie (§14.12, §14.13) : sessions de caisse, journal des opérations,
registre des encaissements. Les soldes sont CALCULÉS depuis les écritures
(paiements en espèces des sessions + opérations validées) : aucune dérive possible."""
from apps.tenancy import db as transaction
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
    from apps.agency.authority import require_branch_authority
    for row in rows:
        require_branch_authority(company, row.branch)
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
def own_open_till(user):
    """La caisse sur laquelle l'utilisateur a une session ouverte (None sinon)."""
    s = CashSession.objects.filter(cashier=user, status=CashSession.OPEN).select_related("treasury").first()
    return s.treasury if s else None


def require_session(user, t: Treasury):
    """Session ouverte sur la caisse choisie (l'utilisateur doit en être gestionnaire)."""
    if t is None:
        raise BusinessError("NO_DESK")
    t = Treasury.objects.select_for_update().filter(pk=t.pk, company=user.company).first()
    if t is None:
        raise BusinessError("FORBIDDEN")
    from apps.agency.authority import require_branch_authority
    require_branch_authority(t.company, t.branch)
    if not t.active or t.closed:
        raise BusinessError("STATUS_INCOMPATIBLE")
    if not is_manager(user, t):
        raise BusinessError("NOT_A_MANAGER", caisse=t.code)
    s = CashSession.objects.select_for_update().filter(treasury=t, status=CashSession.OPEN).first()
    if s is None:
        raise BusinessError("NO_OPEN_SESSION", caisse=t.code)
    if s.scheduled_end is not None and s.scheduled_end < timezone.now():
        raise BusinessError('SESSION_EXPIRED', numero=s.number)
    return s


def receiving_account(desk, mode):
    """Where money taken at a desk lands: cash in the till, Mobile Money and transfers on the
    agency's own account of that kind (the main one first), else the till as before."""
    kind = {"MOMO": Treasury.MOBILE_MONEY, "TRANSFER": Treasury.BANK}.get(mode)
    if kind is None:
        return desk
    account = Treasury.objects.filter(company=desk.company, kind=kind, branch=desk.branch_id, active=True,
                                      closed=False).order_by("-is_main", "code").first()
    return account or desk


@transaction.atomic
def record_payment(company, source, obj, amount, mode, treasury, user, session=None, reference=""):
    if obj.company_id != company.pk or user.company_id != company.pk or (treasury and treasury.company_id != company.pk):
        raise BusinessError("FORBIDDEN")
    if amount <= 0:
        return None
    if not requires_payment(company, mode):
        raise BusinessError("STATUS_INCOMPATIBLE")
    method = payment_method(company, mode)
    mode = method.mode if method else mode
    current = require_session(user, treasury)
    if session is not None and session.pk != current.pk:
        raise BusinessError("NO_OPEN_SESSION", caisse=treasury.code)
    session = current
    kw = {"ticket": obj} if source == "TICKET" else {"baggage": obj} if source == "BAGGAGE" else {"parcel": obj}
    treasury = receiving_account(treasury, mode)
    return Payment.objects.create(company=company, source=source, session=session, treasury=treasury, amount=amount,
                                  mode=mode, reference=reference, user=user, **kw)


# ─── Totaux d'une session ───────────────────────────────────────────────────
def _session_operations(s: CashSession):
    """Validated operations that moved this till's cash while the session was open.

    Operations recorded from the session carry it; operations validated from
    elsewhere (a manager transferring out of the till, an expense) do not, but
    they still change the cash the cashier must hand over at closing.
    """
    window = Q(session__isnull=True, validated_at__gte=s.opened_at)
    if s.closed_at is not None:
        window &= Q(validated_at__lte=s.closed_at)
    till = Q(treasury=s.treasury) | Q(counter_treasury=s.treasury)
    scope = Q(session=s) | (window & till) if s.opened_at else Q(session=s)
    return Operation.objects.filter(scope, company=s.company, status=Operation.VALIDATED).exclude(
        source__in=["CASH_GAP", "SESSION_TRANSFER", "REVERSAL"])


def totals(s: CashSession):
    pays = Payment.objects.filter(session=s)
    cash = pays.filter(mode__in=CASH_MODES)
    ops = _session_operations(s)
    own = ops.filter(treasury=s.treasury)
    t = {
        "tickets": _sum(cash.filter(source="TICKET")), "baggage": _sum(cash.filter(source="BAGGAGE")),
        "parcels": _sum(cash.filter(source__in=["PARCEL", "DELIVERY"])),
        "non_cash": _sum(pays.exclude(mode__in=CASH_MODES)),
        "expenses": _sum(own.filter(kind=Operation.EXPENSE)), "receipts": _sum(own.filter(kind=Operation.RECEIPT)),
        "transfers_out": _sum(own.filter(kind=Operation.TRANSFER)),
        "transfers_in": _sum(ops.filter(kind=Operation.TRANSFER, counter_treasury=s.treasury)),
        "n_tickets": pays.filter(source="TICKET").values("ticket").distinct().count(),
    }
    t["sales"] = t["tickets"] + t["baggage"] + t["parcels"]
    t["theoretical"] = (s.opening_float + t["sales"] + t["receipts"] - t["expenses"]
                        + t["transfers_in"] - t["transfers_out"])
    return t


# ─── Cycle de session (§13.5) ───────────────────────────────────────────────
@transaction.atomic
def open_cash_session(t: Treasury, user, opening_float=None, cashier=None, title="", planned=None):
    cashier = cashier or user
    t = lock_treasuries(t.company, t)[t.pk]
    if cashier.company_id != t.company_id or user.company_id != t.company_id:
        raise BusinessError("FORBIDDEN")
    st = settings_for(t.company)
    if not t.active or t.closed or t.kind != Treasury.CASH:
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
    available = max(0, balance(t))
    if opening_float is None:
        opening_float = available
    if opening_float < 0:
        raise BusinessError("FLOAT_NEGATIVE", field="float")
    if opening_float > available:
        # The float is cash already in the till; it cannot appear from nowhere.
        raise BusinessError("FLOAT_ABOVE_BALANCE", field="float", caisse=t.code,
                            solde=f"{available:,}".replace(",", " "))
    from datetime import timedelta
    from apps.treasury.models import TreasurySettings
    config = TreasurySettings.objects.filter(company=t.company).first()
    now = timezone.now()
    if planned is None:
        s = CashSession.objects.create(company=t.company, treasury=t, cashier=cashier, opening_float=opening_float,
            title=title, scheduled_start=now, scheduled_end=now + timedelta(hours=config.shift_hours if config else 8),
            number=next_number(t.company, "session", t.branch))
    else:
        s = planned
        s.opening_float, s.opened_at, s.status = opening_float, now, CashSession.OPEN
        s.save(update_fields=['opening_float', 'opened_at', 'status'])
    bk_emit("macaisse", "open", obj=s, label=f"{st.label_session_open} · {s.number} · fond {opening_float}")
    return s


def count_total(lines, company=None, snapshot=None):
    total = 0
    snapshot = counting_catalog(company) if snapshot is None else snapshot
    vals = {k: v[1] for k, v in snapshot.items()}
    allowed = set(vals)
    for k, q in (lines or {}).items():
        try:
            q = int(q or 0)
        except (ValueError, TypeError, OverflowError):
            raise BusinessError("AMOUNT_POSITIVE")
        if k not in allowed or q < 0:
            raise BusinessError("AMOUNT_POSITIVE")
        total += q * vals[k]
    return total


@transaction.atomic
def make_operation(company, *, kind, group, treasury, amount, label, user, source="MANUAL", source_ref="", session=None,
                   trip=None, vehicle=None, type=None, counter=None, status=Operation.VALIDATED, detail=""):
    lock_treasuries(company, treasury, counter)
    prefix = {"EXPENSE": "EXP", "RECEIPT": "REC", "TRANSFER": "TRF"}[kind]
    if amount <= 0:
        raise BusinessError("AMOUNT_POSITIVE")
    if status == Operation.VALIDATED and kind in (Operation.EXPENSE, Operation.TRANSFER) and source not in ("CASH_GAP", "SESSION_TRANSFER"):
        current = Treasury.objects.get(pk=treasury.pk)
        if not current.allow_negative_balance and balance(current) - amount < max(0, current.min_balance):
            raise BusinessError("INSUFFICIENT_BALANCE", tresorerie=current.label, solde=str(balance(current)))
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
    s.count_snapshot = counting_catalog(s.company)
    counted = count_total(lines, snapshot=s.count_snapshot)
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
    lock_treasuries(s.company, s.treasury)
    s.refresh_from_db(from_queryset=CashSession.objects.select_for_update())
    if s.status != CashSession.CLOSED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    s.status, s.settled_at, s.settled_by = CashSession.SETTLED, timezone.now(), user
    s.save(update_fields=["status", "settled_at", "settled_by"])
    bk_emit("sessions", "close", obj=s, label=f"Session clôturée · {s.number}")


@transaction.atomic
def reopen_session(s: CashSession, user, reason):
    lock_treasuries(s.company, s.treasury)
    s.refresh_from_db(from_queryset=CashSession.objects.select_for_update())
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
        if not op.treasury.allow_negative_balance and bal - op.amount < max(0, op.treasury.min_balance):
            raise BusinessError("INSUFFICIENT_BALANCE", tresorerie=op.treasury.label, solde=f"{bal:,}".replace(",", " "))
    op.status, op.validated_at, op.validated_by = Operation.VALIDATED, timezone.now(), user
    op.save(update_fields=["status", "validated_at", "validated_by"])
    bk_emit("operations", "valid", obj=op, label=f"Opération validée · {op.number} · {op.amount}")


@transaction.atomic
def invalidate_operation(op: Operation, user, reason, check_manager=True):
    op.refresh_from_db(from_queryset=Operation.objects.select_for_update())
    if op.source=='MOBILE_MONEY':raise BusinessError('MOMO_VERIFIED_ONLY')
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


def counting_catalog(company=None):
    from apps.treasury.models import Denomination, ValueType
    result = {k: [label, value] for k, label, value in DENOMINATIONS}
    result.update({k: [label, 1] for k, label in OTHER_VALUES})
    if company is not None:
        for cls, denominator in ((Denomination, True), (ValueType, False)):
            for row in cls.objects.filter(company=company):
                result.pop(row.code, None)
                if row.active:
                    result[row.code] = [row.label, row.value if denominator else 1]
    return result


def payment_choices(company, include_arrival=False):
    from apps.treasury.models import PaymentMethod
    result = dict([('CASH', 'Espèces'), ('MOMO', 'Mobile Money'), ('TRANSFER', 'Virement'), ('GIFT', 'Gratuit')])
    for row in PaymentMethod.objects.filter(company=company):
        result.pop(row.code, None)
        if row.active:
            result[row.code] = row.label
    if include_arrival:
        result['ON_ARRIVAL'] = "Payé à l'arrivée"
    return list(result.items())


def payment_method(company, code):
    from apps.treasury.models import PaymentMethod
    row = PaymentMethod.objects.filter(company=company, code=code).first()
    if row is not None and not row.active:
        raise BusinessError('STATUS_INCOMPATIBLE')
    if row is None and code not in {'CASH', 'MOMO', 'TRANSFER', 'GIFT', 'ON_ARRIVAL'}:
        raise BusinessError('STATUS_INCOMPATIBLE')
    return row


def requires_payment(company, code):
    row = payment_method(company, code)
    return row.requires_payment if row else code != 'GIFT'


def policy_amount(company, category, paid, default=None):
    from apps.treasury.models import RefundPolicy
    row = RefundPolicy.objects.filter(company=company, category=category, active=True).first()
    if row is None:
        return paid if default is None else default
    from decimal import Decimal, ROUND_HALF_UP
    amount = row.value if row.kind == 'FIXED' else int((Decimal(paid) * min(row.value, 100) / 100).quantize(Decimal('1'), rounding=ROUND_HALF_UP))
    return max(0, min(paid, amount))


@transaction.atomic
def plan_session(t, user, start, end=None, title='', cashier=None):
    from datetime import timedelta
    from apps.treasury.models import TreasurySettings
    t = lock_treasuries(t.company, t)[t.pk]
    cashier = cashier or user
    if user.company_id != t.company_id or cashier.company_id != t.company_id or not is_manager(cashier, t):
        raise BusinessError('FORBIDDEN')
    if not t.active or t.closed or t.kind != Treasury.CASH:
        raise BusinessError('STATUS_INCOMPATIBLE')
    config = TreasurySettings.objects.filter(company=t.company).first()
    end = end or start + timedelta(hours=config.shift_hours if config else 8)
    if end <= start:
        raise BusinessError('STATUS_INCOMPATIBLE')
    # Lock cashier as well, so schedules on two desks cannot race.
    type(cashier).objects.select_for_update().get(pk=cashier.pk)
    if CashSession.objects.filter(company=t.company, status__in=[CashSession.PLANNED, CashSession.OPEN], scheduled_start__lt=end,
                                  scheduled_end__gt=start).filter(Q(treasury=t) | Q(cashier=cashier)).exists():
        raise BusinessError('SESSION_ALREADY_OPEN', caisse=t.code)
    return CashSession.objects.create(company=t.company, treasury=t, cashier=cashier, title=title,
        scheduled_start=start, scheduled_end=end, status=CashSession.PLANNED,
        number=next_number(t.company, 'session', t.branch))


@transaction.atomic
def activate_planned_session(session, user, opening_float=None):
    lock_treasuries(session.company, session.treasury)
    session.refresh_from_db(from_queryset=CashSession.objects.select_for_update())
    if session.status != CashSession.PLANNED:
        raise BusinessError('STATUS_INCOMPATIBLE')
    now = timezone.now()
    if ((session.scheduled_start is not None and now < session.scheduled_start)
            or (session.scheduled_end is not None and now > session.scheduled_end)):
        raise BusinessError('STATUS_INCOMPATIBLE')
    return open_cash_session(session.treasury, user, opening_float, cashier=session.cashier, planned=session)


def ensure_catalogs(company):
    """Make compatibility defaults visible and editable in configuration lists."""
    from apps.treasury.models import Denomination, ValueType, PaymentMethod
    for code, label, value in DENOMINATIONS:
        Denomination.objects.get_or_create(company=company, code=code, defaults={'label': label, 'value': value})
    for code, label in OTHER_VALUES:
        ValueType.objects.get_or_create(company=company, code=code, defaults={'label': label})
    for code, label in [('CASH', 'Espèces'), ('MOMO', 'Mobile Money'), ('TRANSFER', 'Virement'), ('GIFT', 'Gratuit')]:
        PaymentMethod.objects.get_or_create(company=company, code=code,
            defaults={'label': label, 'mode': code if code in ('CASH', 'MOMO', 'TRANSFER') else 'CASH',
                      'requires_payment': code != 'GIFT'})
