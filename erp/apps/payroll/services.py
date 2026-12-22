"""G-Payroll — périodes, simulation, validation, clôture, prêts, éléments de paie et paiements (§10–§11)."""
import calendar
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from apps.tenancy import db as transaction
from django.db.models import Count, Q, Sum
from django.utils import timezone

from apps.sync.guard import require_financial_write
from apps.core.errors import BusinessError
from apps.hr.models import ExpenseType, period_key
from apps.hr.services import assert_open, hr_emit, money, period_label, settings_for
from apps.payroll.models import (Loan, LoanInstallment, PayItemAssignment, PayPeriod, PayRun, Payment, Payslip,
                                 PayslipLine)


# ─── Périodes ───────────────────────────────────────────────────────────────
def get_period(company, key):
    y, m = (int(x) for x in key.split("-"))
    first = settings_for(company).period_first_day
    if first == 1:
        start, end = date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])
    else:
        py, pm = (y - 1, 12) if m == 1 else (y, m - 1)
        start, end = date(py, pm, first), date(y, m, first) - timezone.timedelta(days=1)
    p, _ = PayPeriod.objects.get_or_create(company=company, period=key,
                                           defaults={"year": y, "month": m, "start_date": start, "end_date": end})
    return p


def current_key():
    return period_key(timezone.localdate())


def add_months(key, n):
    y, m = (int(x) for x in key.split("-"))
    m0 = y * 12 + (m - 1) + n
    return f"{m0 // 12:04d}-{m0 % 12 + 1:02d}"


# ─── Simulation (§11.3, §11.4) ──────────────────────────────────────────────
STEPS = ["Lecture des paramètres et barèmes", "Chargement des contrats et éléments", "Absences, congés, suspensions",
         "Calcul des gains et assiettes", "CNPS, IRPP, CAC, CFC, RAV, TDL", "Prêts et retenues", "Charges patronales",
         "Écriture des bulletins"]


def simulate(company, key, user, filters=None, only=None):
    """Recalcule les bulletins Simulés (jamais les Validés/Clôturés). `only` = liste d'ids de contrats."""
    from apps.payroll.engine import Context, compute, eligible_contracts, save_payslip
    filters = filters or {}
    with transaction.atomic():
        period = PayPeriod.objects.select_for_update().get(pk=get_period(company, key).pk)
        if period.status == "CLOSED":
            raise BusinessError("PERIOD_CLOSED", periode=period_label(key))
        if PayRun.objects.filter(period=period, status="RUNNING",
                                 started_at__gt=timezone.now() - timezone.timedelta(minutes=10)).exists():
            raise BusinessError("SIMULATION_RUNNING")
        ctx = Context(company,on=period.start_date)
        run = PayRun.objects.create(period=period, filters={k: str(v) for k, v in filters.items() if v}, user=user,
                                    settings_snapshot={f.name: str(getattr(ctx.settings, f.name))
                                                       for f in ctx.settings._meta.fields if f.name not in ("id", "company")},
                                    config_snapshot=ctx.snapshot())
    n = 0
    try:
        contracts = eligible_contracts(company, period, filters)
        if only is not None:
            contracts = contracts.filter(pk__in=only)
        frozen = set(Payslip.objects.filter(period=period).exclude(status=Payslip.SIMULATED).values_list("contract_id", flat=True))
        for c in contracts:
            if c.pk in frozen:
                continue
            data = compute(ctx, c, period)
            save_payslip(ctx, c, period, run, data)
            n += 1
        # bulletins simulés devenus hors périmètre (contrat suspendu…) : supprimés
        if only is None and not filters:
            live = {c.pk for c in contracts}
            Payslip.objects.filter(period=period, status=Payslip.SIMULATED).exclude(contract_id__in=live).delete()
        run.status, run.payslips_created, run.warnings, run.finished_at = "DONE", n, ctx.warnings, timezone.now()
        run.save()
    except Exception as e:
        run.status, run.error, run.finished_at = "FAILED", str(e)[:2000], timezone.now()
        run.save()
        raise
    hr_emit("salaires", "simulate", obj=None, label=f"Simulation {period_label(key)} · {n} bulletin(s)")
    return run


def _lock(company, key):
    return PayPeriod.objects.select_for_update().get(pk=get_period(company, key).pk)


@transaction.atomic
def validate_payslips(company, key, ids, user):
    require_financial_write("payroll.payslip")
    p = _lock(company, key)
    if p.status == "CLOSED":
        raise BusinessError("PERIOD_CLOSED", periode=period_label(key))
    qs = Payslip.objects.filter(period=p, status=Payslip.SIMULATED)
    if ids is not None:
        qs = qs.filter(pk__in=ids)
    n = qs.update(status=Payslip.VALIDATED, validated_at=timezone.now(), validated_by=user)
    hr_emit("salaires", "validate", label=f"{n} bulletin(s) validé(s) · {period_label(key)}")
    return n


@transaction.atomic
def invalidate_payslips(company, key, ids, user):
    require_financial_write("payroll.payslip")
    p = _lock(company, key)
    if p.status == "CLOSED":
        raise BusinessError("PERIOD_CLOSED", periode=period_label(key))
    qs = Payslip.objects.filter(period=p, status=Payslip.VALIDATED)
    if ids is not None:
        qs = qs.filter(pk__in=ids)
    if qs.exclude(settlement_status="UNPAID").exists():
        raise BusinessError("PAYSLIP_SETTLED")
    n = qs.update(status=Payslip.SIMULATED, validated_at=None, validated_by=None)
    hr_emit("salaires", "invalidate", label=f"{n} bulletin(s) invalidé(s) · {period_label(key)}")
    return n


@transaction.atomic
def delete_payslips(company, key, ids, user):
    p = _lock(company, key)
    qs = Payslip.objects.filter(period=p, status=Payslip.SIMULATED)
    if ids is not None:
        qs = qs.filter(pk__in=ids)
    n = qs.count()
    qs.delete()
    hr_emit("salaires", "delete", label=f"{n} bulletin(s) simulé(s) supprimé(s) · {period_label(key)}")
    return n


@transaction.atomic
def close_period(company, key, user):
    p = _lock(company, key)
    if p.status == "CLOSED":
        raise BusinessError("PERIOD_CLOSED", periode=period_label(key))
    slips = Payslip.objects.filter(period=p)
    if not slips.exists():
        raise BusinessError("NO_PAYSLIP")
    pending = slips.exclude(status=Payslip.VALIDATED).count()
    if pending:
        raise BusinessError("PAYSLIPS_NOT_VALIDATED", n=pending)
    # Prêts : retenues effectives
    for line in PayslipLine.objects.filter(payslip__period=p, source_type="loan").select_related("payslip"):
        ln = Loan.objects.select_for_update().get(pk=line.source_id)
        inst = ln.installments.filter(period=key).first() or ln.installments.filter(status="PLANNED").first()
        if inst is None:
            inst = LoanInstallment.objects.create(loan=ln, seq=ln.installments.count() + 1, period=key,
                                                  planned_amount=line.employee_amount)
        inst.retained_amount, inst.payslip, inst.status = line.employee_amount, line.payslip, "RETAINED"
        inst.save()
        ln.repaid_amount += line.employee_amount
        if ln.remaining <= 0:
            ln.status = "REPAID"
            ln.installments.filter(status="PLANNED").update(status="SKIPPED")
        ln.save()
    # Congés et missions payés sur salaire
    from apps.hr.models import LeaveRequest, Mission
    LeaveRequest.objects.filter(contract__company=company, pay_mode="PAYROLL", pay_period=key, status="APPROVED") \
        .update(status="PAID")
    Mission.objects.filter(contract__company=company, pay_mode="PAYROLL", pay_period=key, status="VALIDATED") \
        .update(status="PAID")
    slips.update(status=Payslip.CLOSED)
    p.status, p.closed_at, p.closed_by = "CLOSED", timezone.now(), user
    p.save()
    hr_emit("salaires", "close", label=f"Paie de {period_label(key)} clôturée · {slips.count()} bulletin(s)")
    return p


@transaction.atomic
def reopen_period(company, key, user):
    p = _lock(company, key)
    if p.status != "CLOSED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    slips = Payslip.objects.filter(period=p)
    if slips.exclude(settlement_status="UNPAID").exists():
        raise BusinessError("PERIOD_HAS_PAID")
    for inst in LoanInstallment.objects.filter(payslip__period=p, status="RETAINED").select_related("loan"):
        ln = inst.loan
        ln.repaid_amount = max(0, ln.repaid_amount - inst.retained_amount)
        if ln.status == "REPAID" and ln.remaining > 0:
            ln.status = "APPROVED"
            ln.installments.filter(status="SKIPPED").update(status="PLANNED")
        ln.save()
        inst.status, inst.retained_amount, inst.payslip = "PLANNED", 0, None
        inst.save()
    slips.update(status=Payslip.VALIDATED)
    p.status, p.closed_at, p.closed_by = "OPEN", None, None
    p.save()
    hr_emit("salaires", "reopen", label=f"Clôture de {period_label(key)} annulée")
    return p


# ─── Prêts (§11.8) ──────────────────────────────────────────────────────────
def loan_schedule(ln):
    """Échéancier : mensualité arrondie au franc, la dernière absorbe l'arrondi."""
    to_split = max(0, ln.total_due - ln.advance)
    n = ln.months or 1
    each = int((Decimal(to_split) / n).quantize(Decimal(1), ROUND_HALF_UP))
    out = []
    for i in range(n):
        amt = each if i < n - 1 else to_split - each * (n - 1)
        out.append((i + 1, add_months(ln.start_period, i), max(0, amt)))
    return out


def loan_check(ln):
    warnings = []
    from apps.hr.scales import r0
    sched = loan_schedule(ln)
    ln.installment = sched[0][2] if sched else 0
    limit = r0(Decimal(ln.contract.base_salary) * Decimal(settings_for(ln.company).loan_max_ratio))
    if ln.to_repay and ln.installment > limit:
        warnings.append(f"Mensualité trop élevée : quotité cessible {money(limit)} XAF")
    if ln.advance > ln.total_due:
        raise BusinessError("AMOUNT_POSITIVE", field="advance")
    if ln.pay_mode == "CASH" and not ln.cash_id or ln.pay_mode in ("TRANSFER", "CHEQUE") and not ln.bank_id:
        raise BusinessError("TREASURY_REQUIRED", field="cash" if ln.pay_mode == "CASH" else "bank",
                            quoi="caisse" if ln.pay_mode == "CASH" else "banque")
    assert_open(ln.company, ln.start_period)
    return warnings


@transaction.atomic
def approve_loan(ln, user=None):
    loan_check(ln)
    ln.installments.all().delete()
    for seq, per, amt in loan_schedule(ln):
        LoanInstallment.objects.create(loan=ln, seq=seq, period=per, planned_amount=amt)
    ln.status = "APPROVED"
    ln.save()
    draft_payment(ln.company, "LOANS", ln.amount, ln.pay_mode, ln.treasury, person=ln.contract.person, source=ln,
                  comments=f"Décaissement · {ln.get_reason_display()}")
    hr_emit("prets_avances", "validate", obj=ln, label=f"Prêt validé · {ln.months} mensualité(s) de {money(ln.installment)}")


@transaction.atomic
def reset_loan(ln, user=None):
    if ln.installments.filter(status="RETAINED").exists():
        raise BusinessError("LOAN_RETAINED")
    ln.installments.all().delete()
    Payment.objects.filter(source_type="loan", source_id=ln.pk, status="DRAFT").update(status="CANCELLED")
    if Payment.objects.filter(source_type="loan", source_id=ln.pk, status="VALIDATED").exists():
        raise BusinessError("PAYSLIP_SETTLED")
    ln.status = "PENDING"
    ln.save(update_fields=["status", "updated_at", "version"])
    hr_emit("prets_avances", "invalidate", obj=ln, label="Prêt invalidé")


@transaction.atomic
def settle_loan(ln, user=None):
    ln.repaid_amount = ln.total_due - ln.advance
    ln.status = "REPAID"
    ln.save(update_fields=["repaid_amount", "status", "updated_at", "version"])
    ln.installments.filter(status="PLANNED").update(status="SKIPPED")
    hr_emit("prets_avances", "settle", obj=ln, label="Prêt soldé")


# ─── Éléments de paie ───────────────────────────────────────────────────────
@transaction.atomic
def save_items(company, contract_rows, kind, key, user):
    """Enregistre les attributions : [(contract, allowance, amount)] ; remplace celles de la même portée."""
    if kind == "VARIABLE":
        assert_open(company, key)
    n = 0
    for contract, allowance, amount in contract_rows:
        amount = int(amount or 0)
        if amount <= 0:
            raise BusinessError("AMOUNT_POSITIVE")
        obj = PayItemAssignment.objects.filter(contract=contract, allowance=allowance, kind=kind,
                                               period=key if kind == "VARIABLE" else "").first()
        if obj is None:
            obj = PayItemAssignment(company=company, contract=contract, allowance=allowance, kind=kind,
                                    period=key if kind == "VARIABLE" else "")
        obj.amount = amount
        obj.save()
        n += 1
    return n


@transaction.atomic
def remove_items(company, ids, kind, key):
    if kind == "VARIABLE":
        assert_open(company, key)
    return PayItemAssignment.objects.filter(company=company, pk__in=ids, kind=kind,
        period=key if kind == "VARIABLE" else "").soft_delete()


# ─── Paiements ──────────────────────────────────────────────────────────────
def expense(company, code):
    e = ExpenseType.objects.filter(company=company, system_code=code).first()
    if e is None:
        from apps.hr.seeds import seed_expense_types
        seed_expense_types(company)
        e = ExpenseType.objects.get(company=company, system_code=code)
    return e


def default_treasury(company):
    from apps.treasury.models import Treasury
    qs = Treasury.objects.filter(company=company, active=True, kind__in=["CASH", "BANK"])
    return qs.filter(is_main=True).first() or qs.first()


def draft_payment(company, code, amount, pay_mode, treasury, person=None, partner=None, source=None, reference="",
                  comments="", period="", label=""):
    if not amount or treasury is None:
        return None
    return Payment.objects.create(
        company=company, expense_type=expense(company, code), pay_mode=pay_mode if pay_mode != "PAYROLL" else "CASH",
        treasury_account=treasury, beneficiary_kind="PERSON" if person else "PARTNER" if partner else "OTHER",
        person=person, partner=partner, beneficiary_label=label, reference=reference, amount=amount, comments=comments,
        period=period, source_type=source._meta.model_name if source is not None else "",
        source_id=source.pk if source is not None else None)


@transaction.atomic
def generate_from_payroll(company, key, user):
    """Brouillons : salaires nets regroupés par trésorerie et mode ; cotisations et impôts par organisme ;
    personnel extérieur et stagiaires rémunérés."""
    p = get_period(company, key)
    created = []
    slips = Payslip.objects.filter(period=p, status__in=[Payslip.VALIDATED, Payslip.CLOSED], settlement_status="UNPAID",
                                   net__gt=0)
    groups = {}
    for ps in slips.select_related("treasury"):
        if ps.treasury is None:
            continue
        groups.setdefault((ps.treasury_id, ps.pay_mode), []).append(ps)
    for (_tid, mode), items in groups.items():
        tr = items[0].treasury
        pay = Payment.objects.create(
            company=company, expense_type=expense(company, "SALARIES"), pay_mode=mode, treasury_account=tr,
            beneficiary_kind="GROUP" if len(items) > 1 else "PERSON", person=items[0].person if len(items) == 1 else None,
            beneficiary_label=f"{len(items)} salarié(s)", amount=sum(x.net for x in items), period=key,
            comments=f"Salaires de {period_label(key)}", source_type="payroll")
        pay.payslips.set(items)
        Payslip.objects.filter(pk__in=[x.pk for x in items]).update(settlement_status="IN_PROGRESS")
        created.append(pay)
    # Organismes : parts salariales + patronales par bénéficiaire de la retenue
    from apps.hr.models import Deduction
    by_partner = {}
    for d in Deduction.objects.filter(company=company, beneficiary__isnull=False).select_related("beneficiary"):
        tot = PayslipLine.objects.filter(payslip__period=p, payslip__status__in=["VALIDATED", "CLOSED"], code=d.code,
                                         source_type="deduction").aggregate(e=Sum("employee_amount"), r=Sum("employer_amount"))
        amt = (tot["e"] or 0) + (tot["r"] or 0)
        if amt:
            by_partner.setdefault(d.beneficiary, 0)
            by_partner[d.beneficiary] += amt
    for partner, amt in by_partner.items():
        if Payment.objects.filter(company=company, partner=partner, period=key, source_type="payroll_partner") \
                .exclude(status="CANCELLED").exists():
            continue
        tr = partner.treasury or default_treasury(company)
        if tr is None:
            continue
        code = "CNPS" if partner.code == "CNPS" else "TAXES" if partner.code == "IMPOTS" else "SALARIES"
        created.append(Payment.objects.create(
            company=company, expense_type=expense(company, code), pay_mode=partner.pay_mode, treasury_account=tr,
            beneficiary_kind="PARTNER", partner=partner, amount=amt, period=key, source_type="payroll_partner",
            comments=f"Retenues et charges de {period_label(key)}"))
    # Personnel extérieur et stagiaires
    from apps.hr.models import ExternalStaff, Internship
    for model, label in ((ExternalStaff, "Rémunération"), (Internship, "Gratification")):
        for x in model.objects.filter(company=company, status="ACTIVE", pay_kind__in=["PERIODIC", "LUMP_SUM"], amount__gt=0,
                                      start_date__lte=p.end_date, end_date__gte=p.start_date):
            src = model._meta.model_name
            done = Payment.objects.filter(source_type=src, source_id=x.pk).exclude(status="CANCELLED")
            if (x.pay_kind == "LUMP_SUM" and done.exists()) or done.filter(period=key).exists():
                continue
            tr = x.treasury or default_treasury(company)
            if tr is None:
                continue
            name = getattr(x, "display_name", None) or x.full_name
            created.append(Payment.objects.create(
                company=company, expense_type=expense(company, "EXTERNAL"), pay_mode=x.pay_mode, treasury_account=tr,
                beneficiary_kind="OTHER", beneficiary_label=f"{name} ({x.matricule})", amount=x.amount, period=key,
                source_type=src, source_id=x.pk, comments=f"{label} de {period_label(key)}"))
    hr_emit("paiements", "create", label=f"{len(created)} paiement(s) générés depuis la paie de {period_label(key)}")
    return created


def _reference(payment):
    from apps.core.services.numbering import next_number
    if payment.pay_mode == "CASH":
        return next_number(payment.company, "HR:PAYCASH", prefix="PC-", padding=4)
    y = payment.payment_date.year
    return next_number(payment.company, f"HR:PAYBANK:{y}", prefix=f"VIR-{y}-", padding=3)


@transaction.atomic
def validate_payment(pay, user):
    from apps.treasury.models import Treasury
    from apps.treasury.services import balance, make_operation, open_session
    pay = Payment.objects.select_for_update().get(pk=pay.pk, company=pay.company)
    if pay.status != "DRAFT":
        raise BusinessError("STATUS_INCOMPATIBLE")
    st = settings_for(pay.company)
    slips = list(pay.payslips.select_for_update().all())
    if slips and (pay.amount != sum(s.net for s in slips) or any(
            s.status not in (Payslip.VALIDATED, Payslip.CLOSED) or s.company_id != pay.company_id
            or s.settlement_status != "IN_PROGRESS" or s.treasury_id != pay.treasury_account_id
            or s.pay_mode != pay.pay_mode for s in slips)):
        raise BusinessError("STATUS_INCOMPATIBLE")
    if st.sod_payroll_payment and any(s.validated_by_id == user.pk for s in slips) and not user.is_superuser:
        raise BusinessError("SOD_VIOLATION")
    if not pay.reference:
        pay.reference = _reference(pay)
    # fonds disponibles : même contrôle bloquant que les règlements commerciaux (solde minimal de la trésorerie)
    t = Treasury.objects.select_for_update().get(pk=pay.treasury_account_id)
    bal = balance(t)
    if bal - pay.amount < (t.min_balance or 0):
        raise BusinessError("TREASURY_MIN_BALANCE", treasury=t.label, balance=money(bal), min=money(t.min_balance or 0))
    op = make_operation(pay.company, kind="EXPENSE", group="PAYROLL", treasury=pay.treasury_account, amount=pay.amount,
                        label=f"{pay.expense_type.label} · {pay.beneficiary_name}", user=user, source="PAYROLL",
                        source_ref=pay.reference, session=open_session(pay.treasury_account),
                        detail=f"Compte {pay.expense_type.gl_account}")
    pay.status, pay.treasury_operation = "VALIDATED", op
    pay.save()
    Payslip.objects.filter(pk__in=[s.pk for s in slips]).update(settlement_status="PAID")
    hr_emit("paiements", "validate", obj=pay, label=f"Paiement validé · {pay.reference} · {money(pay.amount)} XAF")


@transaction.atomic
def invalidate_payment(pay, user, reason=""):
    from apps.treasury.services import invalidate_operation
    pay.refresh_from_db(from_queryset=Payment.objects.select_for_update().filter(company=pay.company))
    if pay.status != "VALIDATED":
        raise BusinessError("STATUS_INCOMPATIBLE")
    if pay.treasury_operation_id and pay.treasury_operation.status == "VALIDATED":
        invalidate_operation(pay.treasury_operation, user, reason or f"Paiement {pay.reference} invalidé", check_manager=False)
    pay.status = "DRAFT"
    pay.save(update_fields=["status", "updated_at", "version"])
    pay.payslips.update(settlement_status="IN_PROGRESS")
    hr_emit("paiements", "invalidate", obj=pay, label="Paiement invalidé (écriture contre-passée)")


@transaction.atomic
def cancel_payment(pay, user):
    pay.refresh_from_db(from_queryset=Payment.objects.select_for_update().filter(company=pay.company))
    if pay.status != "DRAFT":
        raise BusinessError("STATUS_INCOMPATIBLE")
    pay.status = "CANCELLED"
    pay.save(update_fields=["status", "updated_at", "version"])
    pay.payslips.update(settlement_status="UNPAID")
    hr_emit("paiements", "cancel", obj=pay, label="Paiement annulé")
