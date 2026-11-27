"""G-Payroll — éléments de paie, prêts et échéanciers, périodes, simulations,
bulletins (+ lignes) et paiements.

Un bulletin CLÔTURÉ est immuable (seul son état de règlement évolue) ; chaque
simulation garde un instantané de la configuration utilisée."""
import uuid

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models_base import BaseModel
from apps.hr.models import PAY_MODES, PayTarget


class PayItemAssignment(BaseModel):
    """Attribution d'une rubrique manuelle à un contrat : permanente ou du mois."""
    contract = models.ForeignKey("hr.Contract", on_delete=models.CASCADE, related_name="pay_items", verbose_name="Personne")
    allowance = models.ForeignKey("hr.Allowance", on_delete=models.PROTECT, related_name="+", verbose_name="Élément")
    amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
    kind = models.CharField(max_length=10, choices=[("PERMANENT", "Permanent"), ("VARIABLE", "Variable")], default="VARIABLE")
    period = models.CharField(max_length=7, blank=True, help_text="AAAA-MM si variable")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["contract", "allowance", "kind", "period"], condition=Q(is_deleted=False),
                                               name="uniq_pay_item")]


LOAN_REASONS = [("ACPTE", "Acompte sur salaire"), ("CREDIT", "Remboursement crédit"), ("RATION", "Retenue ration"),
                ("LOYER", "Retenue loyer")]


class Loan(PayTarget, BaseModel):
    contract = models.ForeignKey("hr.Contract", on_delete=models.PROTECT, related_name="loans", verbose_name="Personne")
    reason = models.CharField("Motif", max_length=8, choices=LOAN_REASONS, default="ACPTE")
    to_repay = models.BooleanField("À reverser", default=True, help_text="Non = don (aucune retenue).")
    loan_date = models.DateField("Date du prêt", default=timezone.localdate)
    amount = models.BigIntegerField("Montant du prêt", validators=[MinValueValidator(1)])
    interest_pct = models.DecimalField("Intérêt (%)", max_digits=5, decimal_places=2, default=0)
    advance = models.BigIntegerField("Avance", default=0, help_text="Déjà remboursé au départ.")
    months = models.PositiveSmallIntegerField("Nb mois", default=1,
                                              choices=[(n, str(n)) for n in (1, 2, 3, 4, 5, 6, 8, 10, 12, 18, 24)])
    installment = models.BigIntegerField("Mensualité", default=0)
    start_period = models.CharField("Mois de début", max_length=7)
    comments = models.TextField("Commentaires", blank=True)
    status = models.CharField("Statut", max_length=10, default="PENDING",
                              choices=[("PENDING", "En attente"), ("APPROVED", "Validé"), ("REPAID", "Remboursé"),
                                       ("REJECTED", "Rejeté")])
    repaid_amount = models.BigIntegerField("Remboursé", default=0, editable=False)

    class Meta:
        ordering = ["-loan_date"]

    @property
    def total_due(self):
        from decimal import Decimal, ROUND_HALF_UP
        return int((Decimal(self.amount) * (1 + Decimal(self.interest_pct) / 100)).quantize(Decimal(1), ROUND_HALF_UP))

    @property
    def remaining(self):
        return max(0, self.total_due - self.advance - self.repaid_amount)

    @property
    def progress(self):
        return round(100 * (self.advance + self.repaid_amount) / self.total_due) if self.total_due else 0


class LoanInstallment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    loan = models.ForeignKey(Loan, on_delete=models.CASCADE, related_name="installments")
    seq = models.PositiveSmallIntegerField()
    period = models.CharField(max_length=7)
    planned_amount = models.BigIntegerField()
    retained_amount = models.BigIntegerField(default=0)
    payslip = models.ForeignKey("Payslip", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    status = models.CharField(max_length=8, default="PLANNED",
                              choices=[("PLANNED", "Prévue"), ("RETAINED", "Retenue"), ("SKIPPED", "Reportée")])
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["seq"]


class PayPeriod(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    period = models.CharField(max_length=7)
    year = models.PositiveSmallIntegerField()
    month = models.PositiveSmallIntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=8, default="OPEN", choices=[("OPEN", "Ouverte"), ("CLOSED", "Clôturée")])
    closed_at = models.DateTimeField(null=True, blank=True)
    closed_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-period"]
        unique_together = [("company", "period")]

    def __str__(self):
        from apps.hr.models import MONTHS
        return f"{MONTHS[self.month - 1]} {self.year}"


class PayRun(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    period = models.ForeignKey(PayPeriod, on_delete=models.CASCADE, related_name="runs")
    filters = models.JSONField(default=dict)
    settings_snapshot = models.JSONField(default=dict)
    config_snapshot = models.JSONField(default=dict)
    status = models.CharField(max_length=8, default="RUNNING",
                              choices=[("RUNNING", "En cours"), ("DONE", "Terminée"), ("FAILED", "Échec")])
    payslips_created = models.PositiveIntegerField(default=0)
    warnings = models.JSONField(default=list)
    error = models.TextField(blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-started_at"]


class Payslip(models.Model):
    SIMULATED, VALIDATED, CLOSED = "SIMULATED", "VALIDATED", "CLOSED"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    period = models.ForeignKey(PayPeriod, on_delete=models.PROTECT, related_name="payslips")
    run = models.ForeignKey(PayRun, null=True, on_delete=models.SET_NULL, related_name="payslips")
    contract = models.ForeignKey("hr.Contract", on_delete=models.PROTECT, related_name="payslips")
    person = models.ForeignKey("hr.Person", on_delete=models.PROTECT, related_name="payslips")
    # Instantané (regroupements des états)
    position = models.ForeignKey("hr.Position", null=True, on_delete=models.SET_NULL, related_name="+")
    branch = models.ForeignKey("core.Branch", null=True, on_delete=models.SET_NULL, related_name="+")
    department = models.ForeignKey("hr.Department", null=True, on_delete=models.SET_NULL, related_name="+")
    grade = models.ForeignKey("hr.Grade", null=True, on_delete=models.SET_NULL, related_name="+")
    contract_type = models.ForeignKey("hr.ContractType", null=True, on_delete=models.SET_NULL, related_name="+")
    category = models.ForeignKey("hr.SalaryCategory", null=True, on_delete=models.SET_NULL, related_name="+")
    pay_mode = models.CharField(max_length=10, choices=PAY_MODES)
    treasury = models.ForeignKey("treasury.Treasury", null=True, on_delete=models.SET_NULL, related_name="+")
    paid_days = models.DecimalField(max_digits=4, decimal_places=1, default=30)
    seniority_years = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    base_amount = models.BigIntegerField(default=0)
    allowances_amount = models.BigIntegerField(default=0)
    gross = models.BigIntegerField(default=0)
    cnps_base = models.BigIntegerField(default=0)
    taxable_base = models.BigIntegerField(default=0)
    irpp = models.BigIntegerField(default=0)
    employee_deductions = models.BigIntegerField(default=0)
    employer_charges = models.BigIntegerField(default=0)
    net = models.BigIntegerField(default=0)
    employer_cost = models.BigIntegerField(default=0)
    bases = models.JSONField(default=dict)
    status = models.CharField(max_length=10, default=SIMULATED,
                              choices=[(SIMULATED, "Simulé"), (VALIDATED, "Validé"), (CLOSED, "Clôturé")])
    settlement_status = models.CharField(max_length=12, default="UNPAID",
                                         choices=[("UNPAID", "Non réglé"), ("IN_PROGRESS", "En cours"), ("PAID", "Réglé")])
    validated_at = models.DateTimeField(null=True, blank=True)
    validated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                     related_name="+")
    computed_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["person__last_name"]
        unique_together = [("period", "contract")]
        indexes = [models.Index(fields=["period", "status"])]

    def __str__(self):
        return f"{self.person.full_name} · {self.period}"


class PayslipLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    payslip = models.ForeignKey(Payslip, on_delete=models.CASCADE, related_name="lines")
    section = models.CharField(max_length=10, choices=[("GAIN", "Gain"), ("DEDUCTION", "Retenue"), ("CHARGE", "Charge")])
    code = models.CharField(max_length=12)
    label = models.CharField(max_length=120)
    base = models.BigIntegerField(null=True, blank=True)
    rate_label = models.CharField(max_length=20, blank=True)
    employee_amount = models.BigIntegerField(default=0)
    employer_amount = models.BigIntegerField(default=0)
    source_type = models.CharField(max_length=20, blank=True)
    source_id = models.UUIDField(null=True, blank=True)
    rule_version = models.PositiveIntegerField(null=True, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["section", "sort_order"]


class Payment(BaseModel):
    """Décaissement : salaires, allocations de congé, frais de mission ou de formation, prêts, extérieurs."""
    pay_mode = models.CharField("Mode de paiement", max_length=10, choices=PAY_MODES, default="CASH")
    expense_type = models.ForeignKey("hr.ExpenseType", on_delete=models.PROTECT, related_name="+", verbose_name="Type de dépense")
    treasury_account = models.ForeignKey("treasury.Treasury", on_delete=models.PROTECT, related_name="+",
                                         verbose_name="Trésorerie")
    beneficiary_kind = models.CharField("Bénéficiaire", max_length=8, default="PERSON",
                                        choices=[("PERSON", "Personnel"), ("PARTNER", "Partenaire"), ("GROUP", "Personnel (lot)"),
                                                 ("OTHER", "Autre")])
    person = models.ForeignKey("hr.Person", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                               verbose_name="Personnel")
    partner = models.ForeignKey("hr.Partner", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                verbose_name="Partenaire")
    beneficiary_label = models.CharField("Bénéficiaire (libellé)", max_length=160, blank=True)
    reference = models.CharField("N° pièce", max_length=30, blank=True)
    payment_date = models.DateField("Date de paiement", default=timezone.localdate)
    amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
    comments = models.TextField("Commentaires", blank=True)
    period = models.CharField(max_length=7, blank=True)
    source_type = models.CharField(max_length=20, blank=True, editable=False)
    source_id = models.UUIDField(null=True, blank=True, editable=False)
    status = models.CharField("Statut", max_length=10, default="DRAFT",
                              choices=[("DRAFT", "Brouillon"), ("VALIDATED", "Validé"), ("CANCELLED", "Annulé")])
    treasury_operation = models.ForeignKey("treasury.Operation", null=True, blank=True, on_delete=models.SET_NULL,
                                           related_name="+", editable=False)
    payslips = models.ManyToManyField(Payslip, blank=True, related_name="payments")

    class Meta:
        ordering = ["-payment_date", "-created_at"]

    def __str__(self):
        return f"{self.reference or 'Brouillon'} · {self.amount:,} XAF".replace(",", " ")

    @property
    def beneficiary_name(self):
        if self.person_id:
            return self.person.full_name
        if self.partner_id:
            return self.partner.label
        return self.beneficiary_label or "—"


class DipeDeclaration(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    period = models.ForeignKey(PayPeriod, on_delete=models.PROTECT, related_name="+")
    params = models.JSONField(default=dict)
    line_count = models.PositiveIntegerField(default=0)
    totals = models.JSONField(default=dict)
    content = models.TextField()
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    generated_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-generated_at"]
