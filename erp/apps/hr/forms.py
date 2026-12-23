"""Formulaires G-HR : configuration, personnel, contrats, événements."""
from datetime import date

from django import forms
from django.utils import timezone

from apps.core.models import Branch
from apps.hr import models as M
from apps.hr.services import period_label
from apps.treasury.models import Treasury
from apps.ui.forms import UiForm

D = lambda: forms.DateInput(attrs={"type": "date"})  # noqa: E731
TA = lambda n=2: forms.Textarea(attrs={"rows": n})  # noqa: E731


def period_choices(back=12, ahead=6):
    today = timezone.localdate()
    out = []
    for i in range(-back, ahead + 1):
        m0 = today.year * 12 + today.month - 1 + i
        key = f"{m0 // 12:04d}-{m0 % 12 + 1:02d}"
        out.append((key, period_label(key)))
    return out[::-1]


def pay_ui(span=2, payroll=False):
    sh = "pay_mode=TRANSFER|CHEQUE"
    ui = {"pay_mode": {"span": span}, "bank": {"span": span, "show_if": sh, "req_if": True},
          "cash": {"span": span, "show_if": "pay_mode=CASH", "req_if": True}}
    if payroll:
        ui["pay_period"] = {"span": span, "show_if": "pay_mode=PAYROLL", "req_if": True}
    return ui


class HrForm(UiForm):
    """Restreint les listes déroulantes à la société et aux éléments actifs."""
    scoped = {}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        for name, f in self.fields.items():
            if isinstance(f, forms.ModelChoiceField) and c is not None:
                model = f.queryset.model
                if model is Treasury:
                    kind = "BANK" if name == "bank" else "CASH" if name == "cash" else None
                    qs = Treasury.objects.filter(company=c, active=True)
                    f.queryset = qs.filter(kind=kind) if kind else qs.filter(kind__in=["BANK", "CASH"])
                elif model is Branch:
                    f.queryset = Branch.objects.filter(company=c)
                elif hasattr(model, "company"):
                    qs = model.objects.filter(company=c)
                    f.queryset = qs.filter(**self.scoped.get(name, {}))
        if "pay_period" in self.fields:
            self.fields["pay_period"] = forms.ChoiceField(label="Mois de paie", required=False,
                                                          choices=[("", "—")] + period_choices())
        for name in ("bank", "cash"):
            if name in self.fields:
                self.fields[name].required = False

    def clean(self):
        d = super().clean()
        mode = d.get("pay_mode")
        if mode == "CASH" and "cash" in self.fields and not d.get("cash"):
            self.add_error("cash", "Choisissez la caisse")
        if mode in ("TRANSFER", "CHEQUE") and "bank" in self.fields and not d.get("bank"):
            self.add_error("bank", "Choisissez la banque")
        if mode == "PAYROLL" and "pay_period" in self.fields and not d.get("pay_period"):
            self.add_error("pay_period", "Choisissez le mois de paie")
        if d.get("start_date") and d.get("end_date") and d["end_date"] < d["start_date"]:
            self.add_error("end_date", "La date de fin précède la date de début")
        return d


def contract_field(form, name="contract", label="Personne", live=True):
    from apps.hr.models import Contract
    f = form.fields[name]
    qs = Contract.objects.filter(company=form.company).select_related("person", "position")
    f.queryset = qs.exclude(status="STOPPED") if live and form.instance._state.adding else qs
    f.label = label
    f.label_from_instance = lambda c: f"{c.person.full_name} · {c.person.matricule} · {c.position.label}"


# ─── Configuration ──────────────────────────────────────────────────────────
class DepartmentForm(HrForm):
    ui = {"parent": {"span": 4, "empty": "Aucun (racine)"}, "code": {"span": 2, "upper": True}, "name": {"span": 6}}

    class Meta:
        model = M.Department
        fields = ["parent", "code", "name"]


class PositionForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "category": {"span": 2, "empty": "Non catégorisé"},
          "schedule": {"span": 2}, "department": {"span": 2}, "tasks": {"span": 6}}

    class Meta:
        model = M.Position
        fields = ["code", "label", "category", "schedule", "department", "tasks"]
        widgets = {"tasks": TA(3)}


class TreasuryForm(UiForm):
    ui = {"kind": {"span": 2, "kind": "seg"}, "code": {"span": 2, "upper": True}, "label": {"span": 2},
          "rib": {"span": 3, "show_if": "kind=BANK", "req_if": True}, "gl_account": {"span": 3, "help": "Classe 52 (banques) ou 57 (caisses)."},
          "branch": {"span": 3, "empty": "Toutes"}, "active": {"span": 3}}

    class Meta:
        model = Treasury
        fields = ["kind", "code", "label", "rib", "gl_account", "branch", "active"]
        labels = {"rib": "Numéro de compte / RIB", "gl_account": "Compte comptable (OHADA)"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["kind"].choices = [("BANK", "Banque"), ("CASH", "Caisse")]
        self.fields["branch"].queryset = Branch.objects.filter(company=self.company)
        self.fields["gl_account"].required = True

    def clean(self):
        d = super().clean()
        kind, gl = d.get("kind"), (d.get("gl_account") or "").strip()
        prefix = "52" if kind == "BANK" else "57"
        if gl and not gl.startswith(prefix):
            self.add_error("gl_account", f"Le compte d'une {'banque' if kind == 'BANK' else 'caisse'} commence par {prefix} (OHADA)")
        if kind == "BANK" and not d.get("rib"):
            self.add_error("rib", "RIB obligatoire pour une banque")
        return d


class GradeForm(HrForm):
    ui = {"label": {"span": 4}, "sort_order": {"span": 2}}

    class Meta:
        model = M.Grade
        fields = ["label", "sort_order"]


class CategoryForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "min_salary": {"span": 2, "unit": "XAF"}, "sector": {"span": 2}}

    class Meta:
        model = M.SalaryCategory
        fields = ["code", "min_salary", "sector", "sort_order"]


class PartnerForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "bank_domiciliation": {"span": 3},
          "account_number": {"span": 3}, **pay_ui(2), "gl_account": {"span": 2}, "address": {"span": 6}}

    class Meta:
        model = M.Partner
        fields = ["code", "label", "bank_domiciliation", "account_number", "pay_mode", "bank", "cash", "gl_account", "address"]
        widgets = {"address": TA()}


class ContractTypeForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "kind": {"span": 2, "kind": "seg"},
          "months": {"span": 2, "show_if": "kind=TEMPORARY"}, "renewals": {"span": 2},
          "max_total_months": {"span": 6, "show_if": "kind=TEMPORARY"}}

    class Meta:
        model = M.ContractType
        fields = ["code", "label", "kind", "months", "renewals", "max_total_months"]

    def clean(self):
        d = super().clean()
        if d.get("kind") == "PERMANENT":
            d["months"] = d["max_total_months"] = None
        return d


class ExpenseTypeForm(HrForm):
    ui = {"label": {"span": 4}, "gl_account": {"span": 2}}

    class Meta:
        model = M.ExpenseType
        fields = ["label", "gl_account"]


class SalaryBaseForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 2}, "ceiling": {"span": 2, "unit": "XAF"},
          "allowances": {"span": 6}}

    class Meta:
        model = M.SalaryBase
        fields = ["code", "label", "ceiling", "allowances"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["allowances"].queryset = M.Allowance.objects.filter(company=self.company, active=True)
        self.fields["allowances"].label_from_instance = lambda a: a.code


class AllowanceForm(HrForm):
    ui = {"kind": {"span": 3}, "attribution": {"span": 3, "kind": "seg"}, "code": {"span": 2, "upper": True},
          "label": {"span": 4}, "period_unit": {"span": 2}, "is_permanent": {"span": 1}, "is_variable": {"span": 1},
          "prorata": {"span": 1}, "taxable": {"span": 1}, "rule": {"span": 2, "show_if": "attribution=AUTO", "req_if": True, "empty": "—"},
          "gl_third": {"span": 2}, "gl_charge1": {"span": 2}, "gl_charge2": {"span": 2}, "sort_order": {"span": 3},
          "active": {"span": 3}}

    class Meta:
        model = M.Allowance
        fields = ["kind", "attribution", "code", "label", "period_unit", "is_permanent", "is_variable", "prorata", "taxable",
                  "rule", "gl_third", "gl_charge1", "gl_charge2", "sort_order", "active"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if not self.instance._state.adding and self.instance.is_system:
            self.fields["code"].disabled = True

    def clean(self):
        d = super().clean()
        if d.get("attribution") == "AUTO" and not d.get("rule") and not (not self.instance._state.adding and self.instance.is_system):
            self.add_error("rule", "Une rubrique automatique exige une réglementation")
        return d


class DeductionForm(HrForm):
    ui = {"kind": {"span": 3}, "attribution": {"span": 3, "kind": "seg"}, "code": {"span": 2, "upper": True},
          "label": {"span": 4}, "beneficiary": {"span": 3, "empty": "—"}, "base": {"span": 3, "empty": "—"},
          "depends_on": {"span": 2}, "scale": {"span": 2, "empty": "—"}, "rule": {"span": 2, "empty": "—"},
          "rate_employee": {"span": 2, "unit": "%"}, "rate_employer": {"span": 2, "unit": "%"}, "params": {"span": 2},
          "gl_third": {"span": 2}, "gl_charge1": {"span": 2}, "gl_charge2": {"span": 2}, "sort_order": {"span": 3},
          "active": {"span": 3}}

    class Meta:
        model = M.Deduction
        fields = ["kind", "attribution", "code", "label", "beneficiary", "base", "depends_on", "scale", "rule", "rate_employee",
                  "rate_employer", "params", "gl_third", "gl_charge1", "gl_charge2", "sort_order", "active"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if not self.instance._state.adding and self.instance.is_system:
            self.fields["code"].disabled = True


class PermissionForm(HrForm):
    ui = {"label": {"span": 4}, "days": {"span": 2, "unit": "j"}}

    class Meta:
        model = M.LeavePermission
        fields = ["label", "days"]


class ScheduleForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "weekly_hours": {"span": 3, "unit": "h"},
          "night_work": {"span": 3}}

    class Meta:
        model = M.WorkSchedule
        fields = ["code", "label", "weekly_hours", "night_work"]


class ScaleForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}}

    class Meta:
        model = M.Scale
        fields = ["code", "label"]


class RuleForm(HrForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "active": {"span": 2}, "scale": {"span": 2, "empty": "—"},
          "params": {"span": 2}, "source": {"span": 6, "kind": "code", "rows": 9,
                                           "help": "Variables : SALBASE, SALBRUT, SALIMP, SALCNPS, CNPS_SAL, ANCIENNETE, ENFANTS, "
                                                   "JOURS_PAYES, MOIS, ANNEE, p.<param>, bareme(code, x), Math.min/max/floor/ceil/round."}}

    class Meta:
        model = M.Rule
        fields = ["code", "label", "active", "scale", "params", "source"]

    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        if self.instance and not self.instance._state.adding:  # UUID pk is set before the first save
            # Existing formulas/activation change only through effective-dated versions.
            for name in ('source','params','active'):self.fields.pop(name,None)

    def clean_source(self):
        from apps.core.errors import BusinessError
        from apps.hr.rules import compile_rule
        src = self.cleaned_data.get("source", "")
        try:
            compile_rule(src)
        except BusinessError as e:
            raise forms.ValidationError(e.message)
        return src


class HolidayForm(HrForm):
    ui = {"start_date": {"span": 3}, "end_date": {"span": 3}, "reason": {"span": 4}, "is_legal": {"span": 2},
          "comments": {"span": 6}}

    class Meta:
        model = M.Holiday
        fields = ["start_date", "end_date", "reason", "is_legal", "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}


# ─── Personnel ──────────────────────────────────────────────────────────────
class PersonForm(HrForm):
    s3 = {"span": 3}
    ui = {"matricule": {"span": 2}, "last_name": {"span": 2, "upper": True}, "first_name": {"span": 2},
          "birth_country": {"span": 2}, "birth_date": {"span": 2}, "birth_place": {"span": 2}, "sex": {"span": 2, "kind": "seg"},
          "marital_status": {"span": 2}, "children_count": {"span": 2},
          "id_card_no": s3, "id_card_issued_at": s3, "id_card_issued_on": s3, "id_card_expires_on": s3, "passport_no": s3,
          "passport_expires_on": s3, "driving_licence_no": s3, "driving_licence_expires_on": s3, "cnps_no": {"span": 2},
          "cnps_registered_on": {"span": 2}, "cnps_centre": {"span": 2},
          "bank": {"span": 3, "empty": "—"}, "bank_account": s3, "phone1": s3, "phone2": s3, "email": s3, "address": s3,
          "father_name": s3, "mother_name": s3, "spouse_name": s3, "emergency_contact": s3, "comments": {"span": 6}}

    class Meta:
        model = M.Person
        fields = ["matricule", "last_name", "first_name", "birth_country", "birth_date", "birth_place", "sex", "marital_status",
                  "children_count", "id_card_no", "id_card_issued_at", "id_card_issued_on", "id_card_expires_on", "passport_no",
                  "passport_expires_on", "driving_licence_no", "driving_licence_expires_on", "cnps_no", "cnps_registered_on",
                  "cnps_centre", "bank", "bank_account", "phone1", "phone2", "email", "address", "father_name", "mother_name",
                  "spouse_name", "emergency_contact", "comments"]
        widgets = {"birth_date": D(), "id_card_issued_on": D(), "id_card_expires_on": D(), "passport_expires_on": D(),
                   "driving_licence_expires_on": D(), "cnps_registered_on": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["bank"].queryset = Treasury.objects.filter(company=self.company, kind="BANK")
        self.fields["bank"].required = False
        from apps.hr.services import settings_for
        if self.company and settings_for(self.company).matricule_mode == "MANUAL":
            self.fields["matricule"].required = True
            self.fields["matricule"].help_text = "Mode manuel : saisie obligatoire."

    def clean_birth_date(self):
        from django.utils import timezone
        from apps.core.errors import msg
        value = self.cleaned_data.get("birth_date")
        if value and value > timezone.localdate():
            raise forms.ValidationError(msg("BIRTH_DATE_FUTURE"))
        return value


class ContractForm(HrForm):
    scoped = {"category": {}, "extra_deductions": {"attribution": "MANUAL", "active": True}}
    ui = {"person": {"span": 6}, "contract_type": {"span": 3}, "grade": {"span": 3, "empty": "—"}, "hired_on": {"span": 2},
          "start_date": {"span": 2}, "trial_end_date": {"span": 2}, "end_date": {"span": 6, "help": "Obligatoire pour un contrat temporaire."},
          "is_retired": {"span": 2}, "leave_days_per_month": {"span": 2, "unit": "j/mois"},
          "leave_allowance_pct": {"span": 2, "unit": "%"},
          "branch": {"span": 3}, "department": {"span": 3}, "position": {"span": 3}, "schedule": {"span": 3, "empty": "—"},
          "pay_kind": {"span": 3}, "category": {"span": 3, "empty": "Non catégorisé"}, "base_salary": {"span": 3, "unit": "XAF"},
          "monthly_hours": {"span": 3, "unit": "h"}, **pay_ui(2), "extra_deductions": {"span": 6}}

    class Meta:
        model = M.Contract
        fields = ["person", "contract_type", "grade", "hired_on", "start_date", "trial_end_date", "end_date", "is_retired",
                  "leave_days_per_month", "leave_allowance_pct", "branch", "department", "position", "schedule", "pay_kind",
                  "category", "base_salary", "monthly_hours", "pay_mode", "bank", "cash", "extra_deductions"]
        widgets = {"hired_on": D(), "start_date": D(), "trial_end_date": D(), "end_date": D()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        f = self.fields["person"]
        f.queryset = M.Person.objects.filter(company=self.company, status="ACTIVE")
        f.label_from_instance = lambda p: f"{p.full_name} · {p.matricule}"
        self.fields["extra_deductions"].required = False
        self.fields["extra_deductions"].label_from_instance = lambda d: d.label
        if not self.instance._state.adding:
            self.fields["person"].disabled = True
        self.allowance_choices = list(M.Allowance.objects.filter(company=self.company, attribution="MANUAL", active=True))
        self.lines = []
        if self.is_bound:
            codes, amounts = self.data.getlist("al_code"), self.data.getlist("al_amount")
            for code, amt in zip(codes, amounts):
                if code:
                    self.lines.append((code, amt))
        elif not self.instance._state.adding:
            self.lines = [(a.allowance.code, a.amount) for a in self.instance.allowances.select_related("allowance")]

    def clean(self):
        d = super().clean()
        known = {a.code: a for a in self.allowance_choices}
        self.parsed_lines, seen = [], set()
        for code, amt in self.lines:
            digits = "".join(ch for ch in str(amt) if ch.isdigit())
            if code not in known:
                continue
            if not digits or int(digits) <= 0:
                self.add_error(None, f"Avantage {code} : montant supérieur à 0 requis")
                continue
            if code in seen:
                self.add_error(None, f"Avantage {code} présent deux fois")
                continue
            seen.add(code)
            self.parsed_lines.append((known[code], int(digits)))
        return d


class ExternalForm(HrForm):
    ui = {"display_name": {"span": 4}, "status": {"span": 2}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "pay_kind": {"span": 2, "kind": "seg"}, "amount": {"span": 6, "unit": "XAF", "show_if": "pay_kind=PERIODIC|LUMP_SUM", "req_if": True},
          **pay_ui(2), "kind": {"span": 3}, "qualification": {"span": 3}, "branch": {"span": 3, "empty": "—"},
          "partner": {"span": 3, "empty": "—"}, "phone": {"span": 2}, "email": {"span": 2}, "address": {"span": 2},
          "tasks": {"span": 6}}

    class Meta:
        model = M.ExternalStaff
        fields = ["display_name", "status", "start_date", "end_date", "pay_kind", "amount", "pay_mode", "bank", "cash", "kind",
                  "qualification", "branch", "partner", "phone", "email", "address", "tasks"]
        widgets = {"start_date": D(), "end_date": D(), "tasks": TA(3)}

    def clean(self):
        d = super().clean()
        if d.get("pay_kind") in ("PERIODIC", "LUMP_SUM") and not d.get("amount"):
            self.add_error("amount", "Montant obligatoire pour une rémunération")
        if d.get("pay_kind") == "NONE":
            self.errors.pop("bank", None)
            self.errors.pop("cash", None)
        return d


class InternshipForm(ExternalForm):
    ui = {"full_name": {"span": 4}, "status": {"span": 2}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "pay_kind": {"span": 2, "kind": "seg"}, "amount": {"span": 6, "unit": "XAF", "show_if": "pay_kind=PERIODIC|LUMP_SUM", "req_if": True},
          **pay_ui(2), "school": {"span": 3}, "diploma": {"span": 3}, "study_field": {"span": 2}, "specialty": {"span": 2},
          "level": {"span": 2}, "topic": {"span": 6}, "branch": {"span": 3, "empty": "—"}, "supervisor": {"span": 3, "empty": "—"},
          "comments": {"span": 6}}

    class Meta:
        model = M.Internship
        fields = ["full_name", "status", "start_date", "end_date", "pay_kind", "amount", "pay_mode", "bank", "cash", "school",
                  "diploma", "study_field", "specialty", "level", "topic", "branch", "supervisor", "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["supervisor"].queryset = M.Person.objects.filter(company=self.company, status="ACTIVE")
        self.fields["supervisor"].label_from_instance = lambda p: p.full_name


# ─── Événements ─────────────────────────────────────────────────────────────
class LeaveForm(HrForm):
    ui = {"contract": {"span": 4}, "leave_type": {"span": 2}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "days": {"span": 2, "help": "Calculé (jours ouvrables), modifiable."},
          "allowance": {"span": 2, "unit": "XAF", "help": "Calculée, modifiable."}, **pay_ui(2, payroll=True),
          "comments": {"span": 6}}

    class Meta:
        model = M.LeaveRequest
        fields = ["contract", "leave_type", "start_date", "end_date", "days", "allowance", "pay_mode", "bank", "cash",
                  "pay_period", "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)
        self.fields["days"].required = self.fields["allowance"].required = False


class AbsenceForm(HrForm):
    ui = {"contract": {"span": 4}, "permission": {"span": 2, "empty": "—"}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "days": {"span": 2}, "charged_to_leave": {"span": 2}, "paid": {"span": 1}, "justified": {"span": 1},
          "reason": {"span": 6, "req": True, "help": "Repris du libellé de la permission si vide."}, "comments": {"span": 6}}

    class Meta:
        model = M.Absence
        fields = ["contract", "permission", "start_date", "end_date", "days", "charged_to_leave", "paid", "justified", "reason",
                  "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)
        self.fields["days"].required = self.fields["reason"].required = False

    def clean(self):
        d = super().clean()
        perm = d.get("permission")
        if perm:  # une permission est payée et justifiée par défaut
            d["paid"] = d["justified"] = True
            if d.get("start_date") and not d.get("end_date"):
                from datetime import timedelta
                d["end_date"] = d["start_date"] + timedelta(days=perm.days - 1)
            d["reason"] = d.get("reason") or perm.label
        if not d.get("reason"):
            self.add_error("reason", "Ce champ est requis")
        if d.get("start_date") and d.get("end_date") and not d.get("days"):
            d["days"] = (d["end_date"] - d["start_date"]).days + 1
        return d


class SuspensionForm(HrForm):
    ui = {"contract": {"span": 4}, "suspension_date": {"span": 2}, "pay_period": {"span": 2}, "days": {"span": 2, "unit": "j"},
          "reason": {"span": 6}, "details": {"span": 6}}

    class Meta:
        model = M.Suspension
        fields = ["contract", "suspension_date", "pay_period", "days", "reason", "details"]
        widgets = {"suspension_date": D(), "details": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)
        self.fields["pay_period"].required = True


class CareerMoveForm(HrForm):
    ui = {"contract": {"span": 4}, "kind": {"span": 2}, "effective_date": {"span": 2}, "schedule": {"span": 2, "empty": "Inchangé"},
          "position": {"span": 2}, "grade": {"span": 2, "empty": "—"}, "pay_kind": {"span": 2},
          "category": {"span": 2, "empty": "Non catégorisé"}, "base_salary": {"span": 3, "unit": "XAF"},
          "monthly_hours": {"span": 3, "unit": "h"}, "comments": {"span": 6}}

    class Meta:
        model = M.CareerMove
        fields = ["contract", "kind", "effective_date", "schedule", "position", "grade", "pay_kind", "category", "base_salary",
                  "monthly_hours", "comments"]
        widgets = {"effective_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)


class TransferForm(HrForm):
    ui = {"contract": {"span": 4}, "kind": {"span": 2}, "transfer_date": {"span": 2}, "schedule": {"span": 2, "empty": "Inchangé"},
          "branch": {"span": 2}, "department": {"span": 6}, "comments": {"span": 6}}

    class Meta:
        model = M.Transfer
        fields = ["contract", "kind", "transfer_date", "schedule", "branch", "department", "comments"]
        widgets = {"transfer_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)


class MissionForm(HrForm):
    ui = {"contract": {"span": 4}, "order_no": {"span": 2}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "fees": {"span": 2, "unit": "XAF"}, **pay_ui(2, payroll=True), "transport_mode": {"span": 2}, "place": {"span": 2},
          "reason": {"span": 2}, "comments": {"span": 6}}

    class Meta:
        model = M.Mission
        fields = ["contract", "order_no", "start_date", "end_date", "fees", "pay_mode", "bank", "cash", "pay_period",
                  "transport_mode", "place", "reason", "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)
        self.fields["order_no"].required = False


class TrainingForm(HrForm):
    ui = {"contract": {"span": 4}, "kind": {"span": 2, "kind": "seg"}, "start_date": {"span": 2}, "end_date": {"span": 2},
          "fees": {"span": 2, "unit": "XAF"}, "title": {"span": 6}, "trainer": {"span": 2, "req_if": "kind=EXTERNAL"}, "trainer_contact": {"span": 2},
          "certificate": {"span": 2}, "place": {"span": 6}, "comments": {"span": 6}}

    class Meta:
        model = M.Training
        fields = ["contract", "kind", "start_date", "end_date", "fees", "title", "trainer", "trainer_contact", "certificate",
                  "place", "comments"]
        widgets = {"start_date": D(), "end_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)

    def clean(self):
        d = super().clean()
        if d.get("kind") == "EXTERNAL" and not d.get("trainer"):
            self.add_error("trainer", "Formateur obligatoire pour une formation externe")
        return d


# ─── Paramétrage ────────────────────────────────────────────────────────────
SETTINGS_SECTIONS = [
    ("Immatriculation des employés", "Le matricule est généré à la création d'un employé si le mode est Automatique ; "
                                     "{0000} est remplacé par le numéro complété à la taille.",
     ["matricule_mode", "matricule_format", "matricule_size", "matricule_last"]),
    ("Sécurité sociale employeur", "", ["employer_cnps_no", "employer_cnps_date", "employer_cnps_centre"]),
    ("Paramètres salaire", "Plafond CNPS mensuel appliqué à l'assiette SALCNPS.",
     ["period_first_day", "cnps_ceiling", "thirteenth_month", "auto_base_salary", "use_salary_grid"]),
    ("Majoration des heures supplémentaires", "", ["ot_rate_holiday", "ot_rate_sunday", "ot_rate_night", "night_range"]),
    ("Congé annuel", "", ["leave_ref_month", "leave_days_per_month", "leave_enjoy_after_months", "leave_allowance_pct",
                          "leave_allowance_method"]),
    ("Paramètres rapport", "Événements reportés sur la fiche de présence.",
     ["report_absences", "report_leaves", "report_missions", "report_trainings", "report_holidays"]),
    ("Notifications", "Délais avant l'échéance à partir desquels une alerte est émise.",
     ["notif_contract_end_days", "notif_trial_end_days", "notif_birthday_days", "notif_doc_expiry_days",
      "notif_leave_start_days", "notif_retirement_months", "notif_step_days", "step_delay_years", "retirement_age"]),
    ("Garde-fous", "Avertissements et contrôles internes.",
     ["loan_max_ratio", "internship_max_months", "disciplinary_max_days", "sod_payroll_payment"]),
]


class HrSettingsForm(forms.ModelForm):
    class Meta:
        model = M.HrSettings
        fields = [f for _t, _d, fs in SETTINGS_SECTIONS for f in fs]
        widgets = {"employer_cnps_date": D()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        for name, f in self.fields.items():
            f.error_messages["required"] = "Ce champ est requis"
            if isinstance(f.widget, forms.CheckboxInput):
                f.widget.attrs["class"] = "sw"
                continue
            cls = "in" + (" num" if isinstance(f, (forms.IntegerField, forms.DecimalField)) else "")
            if name in ("leave_allowance_method", "employer_cnps_centre"):
                cls += " wide"
            f.widget.attrs.update({"class": cls, "aria-label": f.label})

    def sections(self):
        return [{"title": t, "foot": d, "rows": [self[f] for f in fs]} for t, d, fs in SETTINGS_SECTIONS]

    def clean(self):
        import re
        d = super().clean()
        fmt = d.get("matricule_format") or ""
        if fmt and not re.search(r"\{0+\}", fmt):
            self.add_error("matricule_format", "Le format doit contenir un bloc {0000}")
        if d.get("night_range") and not re.fullmatch(r"\d\dh\d\d-\d\dh\d\d", d["night_range"]):
            self.add_error("night_range", "Format attendu : 22h00-06h00")
        last = d.get("matricule_last")
        if last is not None and re.search(r"\{0+\}", fmt):
            prefix, _, suffix = re.split(r"(\{0+\})", fmt, maxsplit=1)
            nums = []
            for m in M.Person.all_objects.filter(company=self.instance.company).values_list("matricule", flat=True):
                if m.startswith(prefix) and m.endswith(suffix):
                    core = m[len(prefix):len(m) - len(suffix) if suffix else None]
                    if core.isdigit():
                        nums.append(int(core))
            if nums and last < max(nums):
                self.add_error("matricule_last", f"Inférieur au plus grand matricule existant ({max(nums)})")
        return d


class RuleScheduleForm(forms.Form):
    effective_from=forms.DateField(label="Date d'effet",widget=D(),help_text='La version est choisie selon le début de chaque période de paie.')
    effective_until=forms.DateField(label="Dernier jour d'effet",widget=D(),required=False,help_text='Vide : sans fin prévue. Une nouvelle version peut terminer la précédente.')
    params=forms.CharField(label='Paramètres',max_length=200,required=False)
    source=forms.CharField(label='Formule',widget=TA(7))
    active=forms.BooleanField(label='Réglementation active',required=False,initial=True)
    reason=forms.CharField(label='Motif de programmation',max_length=500,widget=TA(2))
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():field.widget.attrs['class']='in'
    def clean_source(self):
        from apps.hr.rules import compile_rule
        from apps.core.errors import BusinessError
        source=self.cleaned_data['source']
        try:compile_rule(source)
        except BusinessError as error:raise forms.ValidationError(error.message)
        return source
