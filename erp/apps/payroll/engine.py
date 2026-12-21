"""Moteur de paie (§11.3). Aucun taux en dur : tout vient des Assiettes, Avantages,
Retenues, Barèmes et Réglementations de la société.

1. Contexte (paramètres, assiettes, rubriques, barèmes, versions de règles) — figé dans le lot.
2. Jours payés (mois commercial de 30 j) : absences non payées, mises à pied, entrée/sortie en cours de mois.
3. Gains : salaire de base, rubriques automatiques (formules), avantages du contrat, éléments du mois,
   allocation de congé, frais de mission, 13e mois, indemnités de fin de contrat.
4. Assiettes : Σ des gains inclus, plafonnée.
5. Retenues salariales (ordre de calcul) : réglementation > barème > taux ; prêts ensuite.
6. Charges patronales : part patronale de chaque retenue.
7. Enregistrement : bulletin Simulé (+ lignes), en une transaction."""
from datetime import date
from decimal import Decimal

from apps.tenancy import db as transaction
from django.utils import timezone

from apps.hr import scales
from apps.hr.models import Allowance, Contract, Deduction, Rule, RuleSchedule, SalaryBase, Scale
from apps.hr.rules import compile_rule, parse_params, run
from apps.hr.services import settings_for
from apps.hr.scales import r0
from apps.payroll.models import Loan, Payslip, PayslipLine

LOAN_CODE = {"LOYER": "LOYER"}


class Context:
    def __init__(self, company,on=None):
        self.company = company
        self.settings = settings_for(company)
        self.scales = {s.code: s.brackets for s in Scale.objects.filter(company=company)}
        self.bases = {}
        for b in SalaryBase.objects.filter(company=company).prefetch_related("allowances"):
            ceiling = self.settings.cnps_ceiling if b.code == "SALCNPS" else b.ceiling
            self.bases[b.code] = (ceiling, {a.code for a in b.allowances.all()})
        self.allowances = {a.code: a for a in Allowance.objects.filter(company=company)}
        self.deductions = list(Deduction.objects.filter(company=company, active=True)
                               .select_related("base", "scale", "rule", "beneficiary").order_by("sort_order", "code"))
        self._base_rules = {r.pk: r for r in Rule.objects.filter(company=company)}
        self._trees = {}
        self.warnings = []
        self.select_rules(on or timezone.localdate())

    def select_rules(self,on):
        import copy
        from django.db.models import Q
        self.as_of=on
        self.rules={key:copy.copy(rule) for key,rule in self._base_rules.items()}
        scheduled=RuleSchedule.objects.filter(rule__company=self.company,status='SCHEDULED',effective_from__lte=on).filter(
            Q(effective_until__isnull=True)|Q(effective_until__gte=on)).select_related('version')
        seen=set()
        for item in scheduled:
            if item.rule_id in seen or item.version.rule_id!=item.rule_id:
                from apps.core.errors import BusinessError
                raise BusinessError('RULE_SCHEDULE_OVERLAP')
            seen.add(item.rule_id)
            rule=self.rules.get(item.rule_id)
            if rule is None:continue
            rule.source=item.version.source;rule.params=item.version.params;rule.current_version=item.version.version
            rule.active=item.active;rule.effective_from=item.effective_from;rule.effective_until=item.effective_until
        for deduction in self.deductions:
            if deduction.rule_id and deduction.rule_id in self.rules:deduction.rule=self.rules[deduction.rule_id]
        self._trees={}

    def tree(self, rule):
        if rule.pk not in self._trees:
            self._trees[rule.pk] = compile_rule(rule.source)
        return self._trees[rule.pk]

    def scale_fn(self, code, x):
        return scales.apply(self.scales.get(code, []), x)

    def eval_rule(self, rule, variables, who):
        rule=self.rules.get(rule.pk,rule)
        if not rule.active:
            self.warn(f"Réglementation {rule.code} inactive : {who} vaut 0")
            return Decimal(0)
        try:
            return run(self.tree(rule), variables, parse_params(rule.params), self.scale_fn)
        except Exception as e:  # noqa: BLE001 — une formule fautive ne doit pas bloquer toute la paie
            self.warn(f"{who} : {e}")
            return Decimal(0)

    def warn(self, text):
        if text not in self.warnings:
            self.warnings.append(text)

    def snapshot(self):
        return {"bases": {k: [v[0], sorted(v[1])] for k, v in self.bases.items()},
                "deductions": [[d.code, str(d.rate_employee), str(d.rate_employer), d.scale.code if d.scale_id else "",
                                d.rule.code if d.rule_id else "", d.base.code if d.base_id else "", d.depends_on]
                               for d in self.deductions],
                "scales": self.scales,
                "rules": {r.code: r.current_version for r in self.rules.values()},
                "rules_as_of":self.as_of.isoformat(),
                "rule_sources":{r.code:{"version":r.current_version,"source":r.source,"params":r.params,"active":r.active,
                    "effective_from":getattr(r,'effective_from',None).isoformat() if getattr(r,'effective_from',None) else None,
                    "effective_until":getattr(r,'effective_until',None).isoformat() if getattr(r,'effective_until',None) else None}
                    for r in self.rules.values()}}


def eligible_contracts(company, period, filters=None):
    filters = filters or {}
    qs = Contract.objects.filter(company=company, start_date__lte=period.end_date).exclude(end_date__lt=period.start_date)
    qs = qs.filter(status="ACTIVE") | qs.filter(status="STOPPED", stopped_on__gte=period.start_date)
    if filters.get("branch"):
        qs = qs.filter(branch_id=filters["branch"])
    if filters.get("contract_type"):
        qs = qs.filter(contract_type_id=filters["contract_type"])
    return qs.select_related("person", "contract_type", "category", "grade", "position", "branch", "department", "bank",
                             "cash").prefetch_related("allowances__allowance", "extra_deductions")


def paid_days(c, period):
    start, end = period.start_date, period.end_date
    unpaid = Decimal(0)
    for a in c.absences.filter(status="VALIDATED", paid=False, start_date__lte=end, end_date__gte=start):
        unpaid += min(Decimal(a.days), Decimal((min(a.end_date, end) - max(a.start_date, start)).days + 1))
    unpaid += sum((Decimal(s.days) for s in c.suspensions.filter(status="ACTIVE", pay_period=period.period)), Decimal(0))
    if c.start_date > start:
        unpaid += Decimal(min(30, c.start_date.day - 1))
    last = c.stopped_on if c.status == "STOPPED" and c.stopped_on else c.end_date
    if last and last < end:
        unpaid += Decimal(max(0, 30 - min(30, last.day)))
    unpaid = min(Decimal(30), unpaid)
    return Decimal(30) - unpaid


def compute(ctx: Context, c: Contract, period):
    if ctx.as_of!=period.start_date:ctx.select_rules(period.start_date)
    """Calcule un bulletin (sans l'enregistrer) : dict d'en-tête + lignes."""
    st = ctx.settings
    days = paid_days(c, period)
    ratio = days / 30
    seniority = Decimal(str(c.seniority(period.end_date)))
    gains = []  # (code, label, amount, base, rate_label, source_type, source_id, rule_version)

    def gain(code, amount, base=None, rate_label="", source=None, rule_version=None, label=None):
        amount = r0(amount)
        if amount:
            a = ctx.allowances.get(code)
            gains.append({"code": code, "label": label or (a.label if a else code), "amount": amount, "base": base,
                          "rate_label": rate_label, "source_type": source[0] if source else "",
                          "source_id": source[1] if source else None, "rule_version": rule_version,
                          "sort": a.sort_order if a else 90})

    variables = {"SALBASE": Decimal(c.base_salary), "ANCIENNETE": seniority, "ENFANTS": Decimal(c.person.children_count),
                 "JOURS_PAYES": days, "MOIS": Decimal(period.month), "ANNEE": Decimal(period.year)}
    # 1. Salaire de base
    gain("SALBASE", Decimal(c.base_salary) * ratio, base=c.base_salary, rate_label=f"{days.normalize():f} j",
         source=("contract", c.pk))
    # 2. Rubriques automatiques par formule (prime d'ancienneté…)
    for a in sorted(ctx.allowances.values(), key=lambda x: x.sort_order):
        if a.attribution == "AUTO" and a.active and a.rule_id and a.code not in ("SALBASE", "CONGE"):
            rule = ctx.rules.get(a.rule_id)
            if rule:
                v = ctx.eval_rule(rule, variables, a.code)
                gain(a.code, v * (ratio if a.prorata else 1), base=c.base_salary, source=("rule", rule.pk),
                     rule_version=rule.current_version,
                     rate_label=_pct(v, c.base_salary) if a.code == "PRMANC" else "formule")
    # 3. Avantages permanents du contrat
    for ca in c.allowances.all():
        a = ca.allowance
        gain(a.code, Decimal(ca.amount) * (ratio if a.prorata else 1), source=("contract_allowance", ca.pk))
    # 4. Éléments de paie (permanents + variables du mois)
    from apps.payroll.models import PayItemAssignment
    for it in PayItemAssignment.objects.filter(contract=c).select_related("allowance"):
        if it.kind == "VARIABLE" and it.period != period.period:
            continue
        a = it.allowance
        factor = ratio if (a.prorata and it.kind == "PERMANENT") else 1
        gain(a.code, Decimal(it.amount) * factor, source=("pay_item", it.pk))
    # 5. Allocation de congé payée sur salaire
    for lv in c.leaves.filter(status__in=["APPROVED", "PAID"], pay_mode="PAYROLL", pay_period=period.period):
        gain("CONGE", lv.allowance, rate_label=f"{lv.days.normalize():f} j", source=("leave", lv.pk))
    # 6. Frais de mission payés sur salaire (non imposables)
    for m in c.missions.filter(status__in=["VALIDATED", "PAID"], pay_mode="PAYROLL", pay_period=period.period):
        gain("MISSION", m.fees, source=("mission", m.pk), label=f"Frais de mission {m.order_no}")
    # 7. 13e mois
    if period.month == 12 and st.thirteenth_month:
        gain("MOIS13", c.base_salary, source=("contract", c.pk))
    # 8. Solde de tout compte (dernier bulletin)
    if c.status == "STOPPED" and c.stopped_on and period.start_date <= c.stopped_on <= period.end_date:
        from apps.hr.services import final_settlement
        fs = final_settlement(c)
        for label, detail, amount in fs["lines"][1:]:
            if amount > 0:
                code = "INDCONGE" if label.startswith("Congés") else "INDLIC"
                gain(code, amount, rate_label=detail, source=("final_settlement", c.pk), label=label)
    gross = sum(g["amount"] for g in gains)
    # Assiettes
    base_amounts = {}
    for code, (ceiling, members) in ctx.bases.items():
        v = sum(g["amount"] for g in gains if g["code"] in members)
        base_amounts[code] = min(v, int(ceiling)) if ceiling else v
    # Retenues et charges
    lines = {}
    rvars = dict(variables)
    rvars.update({k: Decimal(v) for k, v in base_amounts.items()})
    rvars["SALBRUT"] = Decimal(base_amounts.get("SALBRUT", gross))
    subscribed = {d.pk for d in c.extra_deductions.all()}
    deds = []
    for d in ctx.deductions:
        if d.kind == "LOAN":
            continue
        if d.attribution == "MANUAL" and d.pk not in subscribed:
            continue
        if d.base_id:
            base = Decimal(base_amounts.get(d.base.code, 0))
        elif d.depends_on:
            base = Decimal(lines.get(d.depends_on, {}).get("emp", 0))
        else:
            base = Decimal(0)
        rv = None
        if d.rule_id:
            emp = ctx.eval_rule(d.rule, rvars, d.code)
            rv = d.rule.current_version
            rate_label = "formule"
        elif d.scale_id:
            emp = scales.apply(d.scale.brackets, base)
            rate_label = "barème"
        else:
            emp = base * d.rate_employee / 100
            rate_label = _rate(d.rate_employee, d.rate_employer)
        pat = base * d.rate_employer / 100
        emp, pat = r0(emp), r0(pat)
        lines[d.code] = {"emp": emp}
        rvars[d.code] = Decimal(emp)
        if d.code == "CNPS":
            rvars["CNPS_SAL"] = Decimal(emp)
        if emp or pat:
            deds.append({"code": d.code, "label": d.label, "base": int(base) if base else None, "rate_label": rate_label,
                         "emp": emp, "pat": pat, "sort": d.sort_order, "rule_version": rv,
                         "partner": d.beneficiary_id})
    # Prêts et avances
    loans = []
    for ln in Loan.objects.filter(contract=c, status="APPROVED", to_repay=True, start_period__lte=period.period):
        final = c.status == "STOPPED" and c.stopped_on and period.start_date <= c.stopped_on <= period.end_date
        scheduled = ln.installments.filter(period=period.period, status="PLANNED").first()
        amt = min(ln.remaining, ln.remaining if final else scheduled.planned_amount if scheduled else ln.installment)
        if amt > 0:
            code = LOAN_CODE.get(ln.reason, "PRET")
            loans.append({"code": code, "label": f"{ln.get_reason_display()}", "base": ln.total_due,
                          "rate_label": f"{ln.months} mois", "emp": amt, "pat": 0, "sort": 900, "loan": ln.pk})
    emp_total = sum(x["emp"] for x in deds)
    net = gross - emp_total - sum(x["emp"] for x in loans)
    if net < 0:  # les prêts sont réduits en premier (report sur l'échéance suivante)
        for x in reversed(loans):
            cut = min(x["emp"], -net)
            x["emp"] -= cut
            net += cut
            if net >= 0:
                break
        if net < 0:
            ctx.warn(f"{c.person.full_name} : net négatif ({net} XAF)")
        else:
            ctx.warn(f"{c.person.full_name} : retenue de prêt réduite (net insuffisant)")
        loans = [x for x in loans if x["emp"]]
    charges = sum(x["pat"] for x in deds)
    if st.use_salary_grid and c.category_id and c.base_salary < c.category.min_salary:
        ctx.warn(f"{c.person.full_name} : salaire inférieur au minimum de la catégorie {c.category.code}")
    if not c.person.cnps_no:
        ctx.warn(f"{c.person.full_name} : n° CNPS manquant")
    return {
        "paid_days": days, "seniority": seniority, "gains": gains, "deductions": deds, "loans": loans,
        "gross": gross, "bases": base_amounts, "base_amount": next((g["amount"] for g in gains if g["code"] == "SALBASE"), 0),
        "employee_deductions": emp_total + sum(x["emp"] for x in loans), "employer_charges": charges, "net": net,
        "irpp": lines.get("IRPP", {}).get("emp", 0),
    }


def _pct(v, base):
    return f"{(Decimal(v) * 100 / Decimal(base)).quantize(Decimal('0.1')).normalize():f} %" if base and v else ""


def _rate(e, p):
    fmt = lambda x: f"{Decimal(x).normalize():f}".replace(".", ",") + " %"  # noqa: E731
    return " / ".join(fmt(x) for x in (e, p) if Decimal(x)) or ""


@transaction.atomic
def save_payslip(ctx, c, period, run, data):
    ps, _ = Payslip.objects.select_for_update().get_or_create(
        period=period, contract=c, defaults={"company": c.company, "person": c.person, "pay_mode": c.pay_mode})
    if ps.status != Payslip.SIMULATED:
        return ps
    tr = c.treasury
    ps.run, ps.person = run, c.person
    ps.position_id, ps.branch_id, ps.department_id = c.position_id, c.branch_id, c.department_id
    ps.grade_id, ps.contract_type_id, ps.category_id = c.grade_id, c.contract_type_id, c.category_id
    ps.pay_mode, ps.treasury = c.pay_mode, tr
    ps.paid_days, ps.seniority_years = data["paid_days"], data["seniority"]
    ps.base_amount, ps.gross = data["base_amount"], data["gross"]
    ps.allowances_amount = data["gross"] - data["base_amount"]
    ps.cnps_base = data["bases"].get("SALCNPS", 0)
    ps.taxable_base = data["bases"].get("SALIMP", 0)
    ps.irpp = data["irpp"]
    ps.employee_deductions, ps.employer_charges, ps.net = data["employee_deductions"], data["employer_charges"], data["net"]
    ps.employer_cost = data["gross"] + data["employer_charges"]
    ps.bases = data["bases"]
    ps.computed_at = timezone.now()
    ps.save()
    ps.lines.all().delete()
    rows = []
    for i, g in enumerate(sorted(data["gains"], key=lambda x: x["sort"])):
        rows.append(PayslipLine(payslip=ps, section="GAIN", code=g["code"], label=g["label"], base=g["base"],
                                rate_label=g["rate_label"], employee_amount=g["amount"], source_type=g["source_type"],
                                source_id=g["source_id"], rule_version=g["rule_version"], sort_order=i))
    for i, d in enumerate(data["deductions"] + data["loans"]):
        rows.append(PayslipLine(payslip=ps, section="DEDUCTION" if d["emp"] else "CHARGE", code=d["code"], label=d["label"],
                                base=d.get("base"), rate_label=d["rate_label"], employee_amount=d["emp"],
                                employer_amount=d["pat"], source_type="loan" if d.get("loan") else "deduction",
                                source_id=d.get("loan"), rule_version=d.get("rule_version"), sort_order=i))
    PayslipLine.objects.bulk_create(rows)
    return ps
