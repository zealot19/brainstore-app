"""G-HR — règles métier (§11) : matricules, jours ouvrables, congés, verrou de période,
cycles de vie du personnel, des contrats et des événements RH."""
import calendar
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal

from apps.tenancy import db as transaction
from django.db.models import Q, Sum
from django.utils import timezone

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.hr import scales
from apps.hr.models import (MONTHS, Absence, Contract, HrSettings, Holiday, LeaveRequest, Person, Scale, SalaryBase,
                            period_key)


def hr_emit(function, verb, obj=None, label="", **kw):
    """Trace G-HR : toute écriture alimente l'historique (et le dossier salarié)."""
    return emit("HRPAYROLL", function, verb, obj=obj, label=label, force=True, **kw)


def settings_for(company) -> HrSettings:
    s, _ = HrSettings.objects.get_or_create(company=company)
    return s


def period_label(key):
    if not key:
        return "—"
    y, m = key.split("-")
    return f"{MONTHS[int(m) - 1]} {y}"


def money(n):
    return f"{int(n):,}".replace(",", " ")


# ─── Verrou de période (§1.2-5) ─────────────────────────────────────────────
def is_closed(company, key):
    from apps.payroll.models import PayPeriod
    return bool(key) and PayPeriod.objects.filter(company=company, period=key, status="CLOSED").exists()


def assert_open(company, *keys):
    for k in keys:
        if is_closed(company, k):
            raise BusinessError("PERIOD_CLOSED", periode=period_label(k))


def periods_between(start, end):
    out, d = [], date(start.year, start.month, 1)
    while d <= end:
        out.append(period_key(d))
        d = date(d.year + (d.month == 12), d.month % 12 + 1, 1)
    return out


# ─── Matricule (§11.1) ──────────────────────────────────────────────────────
def _fmt(fmt, n, size):
    import re
    if not re.search(r"\{0+\}", fmt):
        raise BusinessError("MATRICULE_FORMAT", field="matricule_format")
    return re.sub(r"\{0+\}", str(n).zfill(size), fmt, count=1)


@transaction.atomic
def next_matricule(company):
    s = HrSettings.objects.select_for_update().get(pk=settings_for(company).pk)
    while True:
        s.matricule_last += 1
        m = _fmt(s.matricule_format, s.matricule_last, s.matricule_size)
        if not Person.objects.filter(company=company, matricule=m).exists():
            break
    s.save(update_fields=["matricule_last", "updated_at"])
    return m


def next_code(company, key, prefix, width=4, yearly=False):
    from apps.core.services.numbering import next_number
    if yearly:
        y = timezone.localdate().year
        return next_number(company, f"HR:{key}:{y}", prefix=f"{prefix}-{y}-", padding=3)
    return next_number(company, f"HR:{key}", prefix=prefix, padding=width)


# ─── Calendrier ─────────────────────────────────────────────────────────────
def holidays_between(company, start, end):
    days = set()
    for h in Holiday.objects.filter(company=company, start_date__lte=end, end_date__gte=start):
        d = max(h.start_date, start)
        while d <= min(h.end_date, end):
            days.add(d)
            d += timedelta(days=1)
    return days


def working_days(company, start, end):
    """Jours ouvrables : dimanches et jours non ouvrables exclus (le samedi compte)."""
    if not start or not end or end < start:
        return 0
    off = holidays_between(company, start, end)
    n, d = 0, start
    while d <= end:
        if d.isoweekday() != 7 and d not in off:
            n += 1
        d += timedelta(days=1)
    return n


def period_bounds(company, key):
    y, m = (int(x) for x in key.split("-"))
    first = settings_for(company).period_first_day
    if first == 1:
        return date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])
    start = date(y, m, first) - timedelta(days=0)
    prev = date(y - (m == 1), (m - 2) % 12 + 1, first)
    return prev, start - timedelta(days=1)


def overlap_days(a1, a2, b1, b2):
    s, e = max(a1, b1), min(a2, b2)
    return max(0, (e - s).days + 1)


# ─── Congés (§11.5) ─────────────────────────────────────────────────────────
def scale_fixed(company, code, x):
    sc = Scale.objects.filter(company=company, code=code).first()
    return int(scales.apply(sc.brackets, x)) if sc else 0


def leave_year_start(company, on):
    ref = settings_for(company).leave_ref_month
    y = on.year if on.month >= ref else on.year - 1
    return date(y, ref, 1)


def leave_balance(contract, on=None, exclude=None):
    on = on or timezone.localdate()
    company = contract.company
    start = leave_year_start(company, on)
    seniority = contract.seniority(on)
    entitlement = Decimal(contract.leave_days_per_month) * 12 + scale_fixed(company, "CONGE", int(seniority))
    leaves = contract.leaves.filter(leave_type="ANNUAL", status__in=["APPROVED", "PAID"], start_date__gte=start,
                                    start_date__lt=date(start.year + 1, start.month, 1))
    if exclude is not None:
        leaves = leaves.exclude(pk=exclude.pk)
    taken = sum((l.days for l in leaves), Decimal(0))
    taken += sum((a.days for a in contract.absences.filter(charged_to_leave=True, status="VALIDATED", start_date__gte=start)),
                 Decimal(0))
    return {"entitlement": entitlement, "taken": taken, "balance": entitlement - taken, "seniority": seniority}


def leave_allowance(contract, days, on=None):
    """Allocation = assiette SALCONGE mensuelle / 26 × jours × % ; moyenne des 12 derniers bulletins clôturés
    (méthode légale) quand l'historique existe, sinon le salaire actuel."""
    from apps.payroll.models import Payslip
    st = settings_for(contract.company)
    monthly = None
    if st.leave_allowance_method == "AVERAGE_12M":
        rows = list(Payslip.objects.filter(contract__person=contract.person, status="CLOSED").order_by("-period__period")
                    .values_list("bases", flat=True)[:12])
        vals = [int((b or {}).get("SALCONGE", 0)) for b in rows if (b or {}).get("SALCONGE")]
        if vals:
            monthly = Decimal(sum(vals)) / len(vals)
    if monthly is None:
        monthly = Decimal(contract.base_salary)
        base = SalaryBase.objects.filter(company=contract.company, code="SALCONGE").first()
        if base is not None:
            codes = set(base.allowances.values_list("code", flat=True))
            monthly += sum((Decimal(a.amount) for a in contract.allowances.select_related("allowance")
                            if a.allowance.code in codes), Decimal(0))
    return scales.r0(monthly / 26 * Decimal(days or 0) * Decimal(contract.leave_allowance_pct) / 100)


def check_leave(leave: LeaveRequest):
    """Contrôles d'une demande de congé ; renvoie les avertissements (non bloquants)."""
    c, warnings = leave.contract, []
    if leave.end_date < leave.start_date:
        raise BusinessError("DATE_ORDER", field="end_date")
    assert_open(c.company, *periods_between(leave.start_date, leave.end_date))
    other = c.leaves.filter(status__in=["APPROVED", "PAID", "PENDING"], start_date__lte=leave.end_date,
                            end_date__gte=leave.start_date).exclude(pk=leave.pk).first()
    if other:
        raise BusinessError("OVERLAP", field="start_date", objet="un autre congé", debut=f"{other.start_date:%d/%m/%Y}",
                            fin=f"{other.end_date:%d/%m/%Y}")
    ab = c.absences.filter(start_date__lte=leave.end_date, end_date__gte=leave.start_date).first()
    if ab:
        raise BusinessError("OVERLAP", field="start_date", objet="une absence", debut=f"{ab.start_date:%d/%m/%Y}",
                            fin=f"{ab.end_date:%d/%m/%Y}")
    if leave.pay_mode == "PAYROLL":
        if not leave.pay_period:
            raise BusinessError("PAY_PERIOD_REQUIRED", field="pay_period")
        assert_open(c.company, leave.pay_period)
    elif leave.allowance and leave.treasury is None:
        raise BusinessError("TREASURY_REQUIRED", field="cash" if leave.pay_mode == "CASH" else "bank",
                            quoi="caisse" if leave.pay_mode == "CASH" else "banque")
    if leave.leave_type == "ANNUAL":
        bal = leave_balance(c, leave.start_date, exclude=leave)
        if Decimal(leave.days) > bal["balance"]:
            warnings.append(f"Solde insuffisant : {bal['balance']} j disponibles")
        months = (leave.start_date.year - c.hired_on.year) * 12 + leave.start_date.month - c.hired_on.month
        if months < settings_for(c.company).leave_enjoy_after_months:
            warnings.append("Avant le délai de jouissance du congé")
    return warnings


def absence_deduction(contract, days):
    return scales.r0(Decimal(contract.base_salary) / 30 * Decimal(days or 0))


def check_absence(a: Absence):
    if a.end_date < a.start_date:
        raise BusinessError("DATE_ORDER", field="end_date")
    lv = a.contract.leaves.filter(status__in=["APPROVED", "PAID"], start_date__lte=a.end_date,
                                  end_date__gte=a.start_date).first()
    if lv:
        raise BusinessError("OVERLAP", field="start_date", objet="un congé validé", debut=f"{lv.start_date:%d/%m/%Y}",
                            fin=f"{lv.end_date:%d/%m/%Y}")
    assert_open(a.contract.company, *periods_between(a.start_date, a.end_date))


# ─── Personnel ──────────────────────────────────────────────────────────────
def deactivate_person(p, user=None):
    if p.contracts.filter(status__in=["ACTIVE", "SUSPENDED"]).exists():
        raise BusinessError("PERSON_HAS_CONTRACT")
    p.status = "INACTIVE"
    p.save(update_fields=["status", "updated_at", "version"])
    hr_emit("personnel", "deactivate", obj=p, label="Désactivé")


def reactivate_person(p, user=None):
    p.status = "ACTIVE"
    p.save(update_fields=["status", "updated_at", "version"])
    hr_emit("personnel", "edit", obj=p, label="Réactivé")


def sync_children(p):
    n = p.children.count()
    if n != p.children_count:
        p.children_count = n
        p.save(update_fields=["children_count", "updated_at", "version"])


# ─── Contrats ───────────────────────────────────────────────────────────────
def check_contract(c: Contract):
    """Règles bloquantes du contrat ; renvoie les avertissements."""
    st, warnings = settings_for(c.company), []
    if c.person.status != "ACTIVE":
        raise BusinessError("PERSON_INACTIVE", field="person")
    if Contract.objects.filter(company=c.company, person=c.person).exclude(status="STOPPED").exclude(pk=c.pk).exists():
        raise BusinessError("CONTRACT_EXISTS", field="person")
    if c.person.age(c.hired_on) < 14:
        raise BusinessError("PERSON_TOO_YOUNG", field="hired_on")
    kind = c.contract_type.kind
    if kind == "TEMPORARY" and not c.end_date:
        raise BusinessError("END_DATE_REQUIRED", field="end_date")
    if kind == "PERMANENT" and c.end_date:
        raise BusinessError("END_DATE_FORBIDDEN", field="end_date")
    if c.end_date and c.end_date < c.start_date:
        raise BusinessError("DATE_ORDER", field="end_date")
    if c.end_date and c.contract_type.max_total_months:
        months = (c.end_date.year - c.start_date.year) * 12 + c.end_date.month - c.start_date.month
        if months > c.contract_type.max_total_months:
            raise BusinessError("CDD_MAX", field="end_date", n=c.contract_type.max_total_months)
    if c.category_id and st.use_salary_grid and c.base_salary < c.category.min_salary:
        raise BusinessError("SALARY_BELOW_GRID", field="base_salary", categorie=c.category.code,
                            minimum=money(c.category.min_salary))
    if c.pay_mode == "CASH" and not c.cash_id:
        raise BusinessError("TREASURY_REQUIRED", field="cash", quoi="caisse")
    if c.pay_mode in ("TRANSFER", "CHEQUE") and not c.bank_id:
        raise BusinessError("TREASURY_REQUIRED", field="bank", quoi="banque")
    if c.trial_end_date and c.trial_end_date > c.start_date + timedelta(days=183):
        warnings.append("Période d'essai supérieure à 6 mois")
    if c.position.label.upper().find("CHAUFFEUR") >= 0 and not c.person.driving_licence_no:
        warnings.append("Poste de chauffeur sans permis de conduire au dossier")
    if not c.person.cnps_no:
        warnings.append("N° CNPS manquant (requis pour la DIPE)")
    return warnings


def contract_summary(c):
    gross = int(c.base_salary or 0) + sum(int(a.amount) for a in c.allowances.all()) if c.pk else int(c.base_salary or 0)
    cat = c.category if c.category_id else None
    return {"gross": gross, "minimum": cat.min_salary if cat else 0,
            "compliant": (not cat) or (c.base_salary or 0) >= cat.min_salary}


def suspend_contract(c, note, user=None):
    c.status, c.suspend_reason = Contract.SUSPENDED, note
    c.save(update_fields=["status", "suspend_reason", "updated_at", "version"])
    hr_emit("personnel_employe", "suspend", obj=c, label=f"Contrat suspendu · {note}")


def resume_contract(c, user=None):
    c.status = Contract.ACTIVE
    c.save(update_fields=["status", "updated_at", "version"])
    hr_emit("personnel_employe", "edit", obj=c, label="Suspension levée")


@transaction.atomic
def stop_contract(c, reason, stopped_on, user=None):
    if not reason:
        raise BusinessError("REQUIRED", field="stop_reason")
    stopped_on = stopped_on or timezone.localdate()
    c.status, c.stop_reason, c.stopped_on = Contract.STOPPED, reason, stopped_on
    c.save(update_fields=["status", "stop_reason", "stopped_on", "updated_at", "version"])
    for m in c.career_moves.filter(status="PENDING", effective_date__gt=stopped_on):
        m.status = "CANCELLED"
        m.save(update_fields=["status", "updated_at"])
    hr_emit("personnel_employe", "stop", obj=c, label=f"Contrat arrêté · {c.get_stop_reason_display()} au {stopped_on:%d/%m/%Y}")
    return final_settlement(c)


def reopen_contract(c, user=None):
    from apps.payroll.models import PayPeriod
    if PayPeriod.objects.filter(company=c.company, status="CLOSED", end_date__gt=c.stopped_on or date.min).exists():
        raise BusinessError("REOPEN_CONTRACT", raison="une paie a été clôturée après l'arrêt")
    if Contract.objects.filter(company=c.company, person=c.person).exclude(status="STOPPED").exclude(pk=c.pk).exists():
        raise BusinessError("REOPEN_CONTRACT", raison="la personne a un autre contrat en cours")
    c.status, c.stop_reason, c.stopped_on = Contract.ACTIVE, "", None
    c.save(update_fields=["status", "stop_reason", "stopped_on", "updated_at", "version"])
    hr_emit("personnel_employe", "edit", obj=c, label="Arrêt invalidé")


def final_settlement(c):
    """Solde de tout compte (§11.10) — brouillon calculé, payé avec la dernière paie."""
    on = c.stopped_on or timezone.localdate()
    company = c.company
    day = Decimal(c.base_salary) / 30
    month_start = date(on.year, on.month, 1)
    prorata_days = min(30, (on - max(month_start, c.start_date)).days + 1)
    lines = [("Salaire au prorata", f"{prorata_days} j", scales.r0(day * prorata_days))]
    bal = leave_balance(c, on)
    if bal["balance"] > 0:
        lines.append(("Congés non pris", f"{bal['balance']} j", leave_allowance(c, bal["balance"], on)))
    seniority = c.seniority(on)
    if c.stop_reason == "DISMISSAL" and seniority >= 2:
        sc = Scale.objects.filter(company=company, code="INDLIC").first()
        rate = next((Decimal(str(b["rate"])) for b in (sc.brackets if sc else []) if b["low"] <= int(seniority) <= b["high"]),
                    Decimal(0))
        base = SalaryBase.objects.filter(company=company, code="SALRET").first()
        monthly = Decimal(c.base_salary)
        if base:
            codes = set(base.allowances.values_list("code", flat=True)) - {"SALBASE"}
            monthly += sum((Decimal(a.amount) for a in c.allowances.select_related("allowance") if a.allowance.code in codes),
                           Decimal(0))
        lines.append(("Indemnité de licenciement", f"{rate} % × {int(seniority)} an(s)",
                      scales.r0(monthly * rate / 100 * int(seniority))))
    from apps.payroll.models import Loan
    owed = sum(l.remaining for l in Loan.objects.filter(contract=c, status="APPROVED", to_repay=True))
    gross = sum(x[2] for x in lines)
    if owed:
        lines.append(("Prêts restant dus", "", -min(owed, gross)))
    return {"lines": lines, "total": sum(x[2] for x in lines), "seniority": seniority}


# ─── Carrière et transferts (§11.7) ─────────────────────────────────────────
MOVE_FIELDS = ["position_id", "grade_id", "category_id", "base_salary", "schedule_id", "pay_kind", "monthly_hours"]


def check_move(m):
    c = m.contract
    assert_open(c.company, period_key(m.effective_date))
    if m.kind == "DEMOTION" and (not m.grade_id or (c.grade_id and m.grade.sort_order >= c.grade.sort_order)):
        raise BusinessError("GRADE_DEMOTION", field="grade")
    st = settings_for(c.company)
    if m.category_id and st.use_salary_grid and m.base_salary < m.category.min_salary:
        raise BusinessError("SALARY_BELOW_GRID", field="base_salary", categorie=m.category.code,
                            minimum=money(m.category.min_salary))
    warnings = []
    if m.kind == "PROMOTION" and m.base_salary <= c.base_salary and not (
            m.grade_id and c.grade_id and m.grade.sort_order > c.grade.sort_order):
        warnings.append("Promotion sans hausse de grade ni de salaire")
    return warnings


def _snapshot(c, fields):
    return {f: (str(getattr(c, f)) if getattr(c, f) is not None else None) for f in fields}


def _restore(c, prev):
    for f, v in prev.items():
        field = c._meta.get_field(f.replace("_id", "") if f.endswith("_id") else f)
        if v is None:
            setattr(c, f, None)
        elif field.get_internal_type() in ("DecimalField",):
            setattr(c, f, Decimal(v))
        elif field.get_internal_type() in ("BigIntegerField", "IntegerField"):
            setattr(c, f, int(v))
        else:
            setattr(c, f, v)


@transaction.atomic
def apply_move(m, user=None):
    check_move(m)
    c = Contract.objects.select_for_update().get(pk=m.contract_id)
    m.previous_values = _snapshot(c, MOVE_FIELDS)
    m.status = "APPLIED"
    if m.effective_date <= timezone.localdate():
        for f in MOVE_FIELDS:
            v = getattr(m, f)
            if f == "schedule_id" and v is None:
                continue
            setattr(c, f, v)
        c.save()
        m.applied_on_contract = True
    m.save()
    hr_emit("promotions", "apply", obj=m, label=f"{m.get_kind_display()} appliquée : {m.position}, {money(m.base_salary)} XAF")
    hr_emit("personnel_employe", "edit", obj=c, label=f"{m.get_kind_display()} : {m.position}, {money(m.base_salary)} XAF")


@transaction.atomic
def reset_move(m, user=None):
    from apps.hr.models import CareerMove
    assert_open(m.contract.company, period_key(m.effective_date))
    later = CareerMove.objects.filter(contract=m.contract, status="APPLIED", effective_date__gt=m.effective_date).exists()
    if later:
        raise BusinessError("LATER_MOVE")
    if m.applied_on_contract and m.previous_values:
        c = Contract.objects.select_for_update().get(pk=m.contract_id)
        _restore(c, m.previous_values)
        c.save()
    m.status, m.applied_on_contract = "PENDING", False
    m.save()
    hr_emit("promotions", "invalidate", obj=m, label="Mouvement invalidé : contrat restauré")


TRANSFER_FIELDS = ["branch_id", "department_id", "schedule_id"]


@transaction.atomic
def apply_transfer(t, user=None):
    assert_open(t.company, period_key(t.transfer_date))
    c = Contract.objects.select_for_update().get(pk=t.contract_id)
    if t.branch_id == c.branch_id and t.department_id == c.department_id:
        raise BusinessError("REQUIRED", field="branch")
    t.previous_values = _snapshot(c, TRANSFER_FIELDS)
    t.status = "APPLIED"
    if t.transfer_date <= timezone.localdate():
        c.branch_id, c.department_id = t.branch_id, t.department_id
        if t.schedule_id:
            c.schedule_id = t.schedule_id
        c.save()
        t.applied_on_contract = True
    t.save()
    hr_emit("transferts", "apply", obj=t, label=f"{t.get_kind_display()} vers {t.branch} · {t.department}")
    hr_emit("personnel_employe", "edit", obj=c, label=f"{t.get_kind_display()} vers {t.branch} · {t.department}")


@transaction.atomic
def reset_transfer(t, user=None):
    assert_open(t.company, period_key(t.transfer_date))
    from apps.hr.models import Transfer
    if Transfer.objects.filter(contract=t.contract, status="APPLIED", transfer_date__gt=t.transfer_date).exists():
        raise BusinessError("LATER_MOVE")
    if t.applied_on_contract and t.previous_values:
        c = Contract.objects.select_for_update().get(pk=t.contract_id)
        _restore(c, t.previous_values)
        c.save()
    t.status, t.applied_on_contract = "PENDING", False
    t.save()
    hr_emit("transferts", "invalidate", obj=t, label="Transfert invalidé : contrat restauré")


def apply_scheduled(today=None):
    """Tâche quotidienne : mouvements validés à date d'effet future, appliqués le jour venu."""
    from apps.hr.models import CareerMove, Transfer
    today = today or timezone.localdate()
    n = 0
    for m in CareerMove.objects.filter(status="APPLIED", applied_on_contract=False, effective_date__lte=today):
        c = m.contract
        for f in MOVE_FIELDS:
            v = getattr(m, f)
            if not (f == "schedule_id" and v is None):
                setattr(c, f, v)
        c.save()
        m.applied_on_contract = True
        m.save(update_fields=["applied_on_contract"])
        n += 1
    for t in Transfer.objects.filter(status="APPLIED", applied_on_contract=False, transfer_date__lte=today):
        c = t.contract
        c.branch_id, c.department_id = t.branch_id, t.department_id
        if t.schedule_id:
            c.schedule_id = t.schedule_id
        c.save()
        t.applied_on_contract = True
        t.save(update_fields=["applied_on_contract"])
        n += 1
    return n


# ─── Congés, missions, formations : transitions avec paiement ───────────────
def approve_leave(l, user=None):
    check_leave(l)
    l.status = "APPROVED"
    l.save(update_fields=["status", "updated_at", "version"])
    hr_emit("conges", "validate", obj=l, label=f"Congé validé · {l.days} j")


def reject_leave(l, note, user=None):
    l.status, l.reject_reason = "REJECTED", note
    l.save(update_fields=["status", "reject_reason", "updated_at", "version"])
    hr_emit("conges", "reject", obj=l, label=f"Congé rejeté · {note}")


def reset_leave(l, user=None):
    if l.pay_mode == "PAYROLL":
        assert_open(l.contract.company, l.pay_period)
    l.status = "PENDING"
    l.save(update_fields=["status", "updated_at", "version"])
    hr_emit("conges", "invalidate", obj=l, label="Congé invalidé")


@transaction.atomic
def pay_leave(l, user=None):
    from apps.payroll.services import draft_payment
    l.status = "PAID"
    l.save(update_fields=["status", "updated_at", "version"])
    if l.pay_mode != "PAYROLL" and l.allowance:
        draft_payment(l.contract.company, "LEAVE_ALLOWANCE", l.allowance, l.pay_mode, l.treasury, person=l.contract.person,
                      source=l, comments=f"Allocation congé du {l.start_date:%d/%m/%Y}")
    hr_emit("conges", "pay", obj=l, label="Allocation congé payée" + (" (sur salaire)" if l.pay_mode == "PAYROLL" else ""))


def check_mission(m):
    if m.end_date < m.start_date:
        raise BusinessError("DATE_ORDER", field="end_date")
    assert_open(m.contract.company, *periods_between(m.start_date, m.end_date))
    other = m.contract.missions.exclude(status="CANCELLED").exclude(pk=m.pk).filter(
        start_date__lte=m.end_date, end_date__gte=m.start_date).first()
    if other:
        raise BusinessError("OVERLAP", field="start_date", objet=f"la mission {other.order_no}",
                            debut=f"{other.start_date:%d/%m/%Y}", fin=f"{other.end_date:%d/%m/%Y}")
    if m.pay_mode == "PAYROLL":
        if not m.pay_period:
            raise BusinessError("PAY_PERIOD_REQUIRED", field="pay_period")
        assert_open(m.contract.company, m.pay_period)
    elif m.fees and m.treasury is None:
        raise BusinessError("TREASURY_REQUIRED", field="cash" if m.pay_mode == "CASH" else "bank",
                            quoi="caisse" if m.pay_mode == "CASH" else "banque")


@transaction.atomic
def pay_mission(m, user=None):
    from apps.payroll.services import draft_payment
    m.status = "PAID"
    m.save(update_fields=["status", "updated_at", "version"])
    if m.pay_mode != "PAYROLL" and m.fees:
        draft_payment(m.contract.company, "MISSION_FEES", m.fees, m.pay_mode, m.treasury, person=m.contract.person,
                      source=m, reference=m.order_no, comments=f"Mission {m.order_no} · {m.place}")
    hr_emit("missions", "pay", obj=m, label="Frais de mission payés")


@transaction.atomic
def finish_training(t, user=None):
    """Fin de formation : les frais éventuels donnent un paiement « Frais de formation » en brouillon
    (trésorerie principale proposée, modifiable avant validation)."""
    from apps.payroll.models import Payment
    from apps.payroll.services import default_treasury, draft_payment
    t.status = "DONE"
    t.save(update_fields=["status", "updated_at", "version"])
    note = ""
    if t.fees and not Payment.objects.filter(source_type="training", source_id=t.pk).exclude(status="CANCELLED").exists():
        tr = default_treasury(t.company)
        if tr is not None:
            draft_payment(t.company, "TRAINING_FEES", t.fees, "CASH" if tr.kind == "CASH" else "TRANSFER", tr,
                          person=t.contract.person, source=t, comments=f"Formation : {t.title}")
            note = " · paiement des frais proposé"
    hr_emit("formations", "edit", obj=t, label="Formation terminée" + note)


# ─── Alertes RH (§11.11) ────────────────────────────────────────────────────
def alerts(company, today=None, limit=None):
    from apps.hr.models import Internship
    today = today or timezone.localdate()
    st = settings_for(company)
    out = []

    def add(kind, days, title, text, url, icon):
        out.append({"kind": kind, "days": days, "title": title, "text": text, "url": url, "icon": icon})

    live = Contract.objects.filter(company=company, status__in=["ACTIVE", "SUSPENDED"]).select_related("person", "contract_type")
    for c in live:
        p = c.person
        if c.end_date and 0 <= (c.end_date - today).days <= st.notif_contract_end_days:
            add("CONTRACT_END", (c.end_date - today).days, f"Fin de contrat · {p.full_name}",
                f"{c.contract_type.code} se termine le {c.end_date:%d/%m/%Y}", "hr-contrats-list", "doc")
        if c.trial_end_date and 0 <= (c.trial_end_date - today).days <= st.notif_trial_end_days:
            add("TRIAL_END", (c.trial_end_date - today).days, f"Fin de période d'essai · {p.full_name}",
                f"Le {c.trial_end_date:%d/%m/%Y}", "hr-contrats-list", "clock")
        age_at = p.age(today + timedelta(days=30 * st.notif_retirement_months))
        if age_at >= st.retirement_age and p.age(today) < st.retirement_age:
            add("RETIREMENT", 0, f"Départ à la retraite · {p.full_name}", f"{p.age(today)} ans · âge légal {st.retirement_age} ans",
                "hr-contrats-list", "user")
        years = (today - c.hired_on).days // 365
        if years and years % st.step_delay_years == 0:
            anniv = date(today.year, c.hired_on.month, min(c.hired_on.day, 28))
            if 0 <= (anniv - today).days <= st.notif_step_days:
                add("STEP_ADVANCE", (anniv - today).days, f"Avancement d'échelon · {p.full_name}",
                    f"{years} ans d'ancienneté le {anniv:%d/%m/%Y}", "hr-promotions-list", "up")
    for p in Person.objects.filter(company=company, status="ACTIVE"):
        b = p.birth_date
        try:
            nxt = date(today.year, b.month, b.day)
        except ValueError:
            nxt = date(today.year, 3, 1)
        if nxt < today:
            nxt = nxt.replace(year=today.year + 1)
        if (nxt - today).days <= st.notif_birthday_days:
            add("BIRTHDAY", (nxt - today).days, f"Anniversaire · {p.full_name}", f"{p.age(nxt)} ans le {nxt:%d/%m}",
                "hr-personnel-list", "gift")
        for label, d in (("CNI", p.id_card_expires_on), ("Passeport", p.passport_expires_on),
                         ("Permis", p.driving_licence_expires_on)):
            if d and (d - today).days <= st.notif_doc_expiry_days:
                add("DOC_EXPIRY", (d - today).days, f"{label} à renouveler · {p.full_name}",
                    ("Expirée depuis le " if d < today else "Expire le ") + f"{d:%d/%m/%Y}", "hr-personnel-list", "doc")
    for l in LeaveRequest.objects.filter(contract__company=company, status="PENDING").select_related("contract__person"):
        add("LEAVE_TO_VALIDATE", -1, f"Congé à valider · {l.contract.person.full_name}",
            f"{l.get_leave_type_display()} · {l.days} j à partir du {l.start_date:%d/%m/%Y}", "hr-conges-list", "cal")
    for l in LeaveRequest.objects.filter(contract__company=company, status__in=["APPROVED", "PAID"],
                                         start_date__gte=today,
                                         start_date__lte=today + timedelta(days=st.notif_leave_start_days)):
        add("LEAVE_START", (l.start_date - today).days, f"Départ en congé · {l.contract.person.full_name}",
            f"Le {l.start_date:%d/%m/%Y} · {l.days} j", "hr-conges-list", "cal")
    out.sort(key=lambda a: a["days"])
    return out[:limit] if limit else out
