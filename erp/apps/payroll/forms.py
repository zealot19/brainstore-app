from django import forms
from django.utils import timezone

from apps.hr.forms import D, TA, HrForm, contract_field, pay_ui, period_choices
from apps.hr.models import ExpenseType, Partner, Person
from apps.payroll.models import Loan, Payment
from apps.treasury.models import Treasury


class LoanForm(HrForm):
    ui = {"contract": {"span": 6}, "reason": {"span": 4}, "to_repay": {"span": 2}, "loan_date": {"span": 2},
          "amount": {"span": 2, "unit": "XAF"}, "interest_pct": {"span": 1, "unit": "%"}, "advance": {"span": 1},
          **pay_ui(2), "months": {"span": 2}, "start_period": {"span": 2}, "comments": {"span": 6}}

    class Meta:
        model = Loan
        fields = ["contract", "reason", "to_repay", "loan_date", "amount", "interest_pct", "advance", "pay_mode", "bank", "cash",
                  "months", "start_period", "comments"]
        widgets = {"loan_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        contract_field(self)
        self.fields["start_period"] = forms.ChoiceField(label="Mois de début", choices=period_choices(back=1, ahead=12))


class PaymentForm(HrForm):
    ui = {"expense_type": {"span": 6}, "pay_mode": {"span": 3}, "treasury_account": {"span": 3},
          "beneficiary_kind": {"span": 2, "kind": "seg"}, "person": {"span": 4, "show_if": "beneficiary_kind=PERSON", "req_if": True, "empty": "—"},
          "partner": {"span": 4, "show_if": "beneficiary_kind=PARTNER", "req_if": True, "empty": "—"},
          "beneficiary_label": {"span": 4, "show_if": "beneficiary_kind=OTHER|GROUP", "req_if": True},
          "reference": {"span": 2, "help": "Auto à la validation si vide."}, "payment_date": {"span": 2},
          "amount": {"span": 2, "unit": "XAF"}, "comments": {"span": 6}}

    class Meta:
        model = Payment
        fields = ["expense_type", "pay_mode", "treasury_account", "beneficiary_kind", "person", "partner", "beneficiary_label",
                  "reference", "payment_date", "amount", "comments"]
        widgets = {"payment_date": D(), "comments": TA()}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["treasury_account"].queryset = Treasury.objects.filter(company=self.company, active=True,
                                                                            kind__in=["BANK", "CASH"])
        self.fields["person"].queryset = Person.objects.filter(company=self.company)
        self.fields["person"].label_from_instance = lambda p: f"{p.full_name} · {p.matricule}"
        self.fields["beneficiary_kind"].choices = [("PERSON", "Personnel"), ("PARTNER", "Partenaire"), ("OTHER", "Autre")] \
            if self.instance._state.adding or self.instance.beneficiary_kind != "GROUP" else self.fields["beneficiary_kind"].choices

    def clean(self):
        d = super().clean()
        k = d.get("beneficiary_kind")
        if k == "PERSON" and not d.get("person"):
            self.add_error("person", "Choisissez le salarié")
        if k == "PARTNER" and not d.get("partner"):
            self.add_error("partner", "Choisissez le partenaire")
        if k == "OTHER" and not d.get("beneficiary_label"):
            self.add_error("beneficiary_label", "Indiquez le bénéficiaire")
        t, mode = d.get("treasury_account"), d.get("pay_mode")
        if t and mode:
            if mode == "CASH" and t.kind != "CASH":
                self.add_error("treasury_account", "Un paiement en espèces sort d'une caisse")
            if mode in ("TRANSFER", "CHEQUE") and t.kind != "BANK":
                self.add_error("treasury_account", "Un virement ou un chèque sort d'une banque")
        return d
