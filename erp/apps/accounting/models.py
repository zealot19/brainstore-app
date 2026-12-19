"""Equilibra — comptabilité générale SYSCOHADA révisé (spécification §5 à §9).

Une seule comptabilité : chaque écriture est réelle, les états lisent les écritures
validées (pas de mode « Réel / Fictif / Double », annexe D). Montants entiers en XAF.
"""
from django.conf import settings as dj_settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models_base import BaseModel, LiveManager, AllManager
from apps.accounting.guards import EntryQuerySet, LineQuerySet
from apps.core.module_names import MODULE_LABELS

YES_NO = [(True, "Oui"), (False, "Non")]


def uniq(name, *fields, cond=None):
    q = Q(is_deleted=False) & (cond or Q())
    return models.UniqueConstraint(fields=["company", *fields], condition=q, name=name)


class AccountingSettings(models.Model):
    """Paramétrage : une ligne par société, historisée (§5.1)."""
    company = models.OneToOneField("core.Company", on_delete=models.CASCADE, related_name="acc_settings")
    current_year = models.ForeignKey("FiscalYear", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                     verbose_name="Exercice courant")
    currency = models.CharField("Devise de tenue", max_length=3, default="XAF")
    entry_number_format = models.CharField("Format n° opération", max_length=30, default="%n/%Y")
    entry_number_size = models.PositiveSmallIntegerField("Taille n° opération", default=5,
                                                         validators=[MinValueValidator(3), MaxValueValidator(10)])
    batch_number_format = models.CharField("Format n° transaction", max_length=30, default="%y%m%d-%H%M%S")
    batch_number_size = models.PositiveSmallIntegerField("Taille n° transaction", default=5,
                                                         validators=[MinValueValidator(3), MaxValueValidator(10)])
    post_final_only = models.BooleanField("Imputer uniquement des comptes finaux", default=True)
    require_balance = models.BooleanField("Équilibre débit = crédit obligatoire pour valider", default=True)
    allow_out_of_year = models.BooleanField("Autoriser une date hors exercice ouvert", default=False)
    allow_edit_validated = models.BooleanField("Ancienne option de modification (désactivée)", default=False, editable=False)
    auto_validate_imports = models.BooleanField("Valider automatiquement les écritures importées", default=False)
    require_attachment = models.BooleanField("Pièce jointe obligatoire pour valider", default=False)
    account_profit = models.CharField("Résultat : bénéfice", max_length=12, default="131")
    account_loss = models.CharField("Résultat : perte", max_length=12, default="139")
    account_retained_credit = models.CharField("Report à nouveau créditeur", max_length=12, default="121")
    account_retained_debit = models.CharField("Report à nouveau débiteur", max_length=12, default="129")
    opening_journal = models.ForeignKey("Journal", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="Journal des à-nouveaux")
    closing_journal = models.ForeignKey("Journal", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="Journal de clôture")
    cash_alert_threshold = models.BigIntegerField("Seuil d'alerte de trésorerie (XAF)", default=10_000_000,
                                                  validators=[MinValueValidator(0)])
    updated_at = models.DateTimeField(auto_now=True)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = "Paramétrage comptable"


class AccountingSettingsVersion(models.Model):
    settings = models.ForeignKey(AccountingSettings, on_delete=models.CASCADE, related_name="versions")
    data = models.JSONField()
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-at"]


class FiscalYear(BaseModel):
    OPEN, CLOSED, CANCELLED = "OPEN", "CLOSED", "CANCELLED"
    STATUS = [(OPEN, "En cours"), (CLOSED, "Clôturé"), (CANCELLED, "Annulé")]
    year = models.PositiveSmallIntegerField("Année", validators=[MinValueValidator(1990), MaxValueValidator(2100)])
    start_date = models.DateField("Date de début")
    end_date = models.DateField("Date de fin")
    tax_regime = models.CharField("Régime d'imposition", max_length=10, default="REAL",
                                  choices=[("REAL", "Réel"), ("SIMPLIFIED", "Simplifié")])
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=OPEN)
    closed_at = models.DateTimeField(null=True, blank=True, editable=False)
    closed_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, editable=False,
                                  on_delete=models.SET_NULL, related_name="+")
    result_amount = models.BigIntegerField(null=True, blank=True, editable=False)
    snapshot = models.JSONField(null=True, blank=True, editable=False)

    class Meta:
        ordering = ["-year"]
        constraints = [uniq("uniq_acc_year", "year")]

    def __str__(self):
        return str(self.year)

    def contains(self, d):
        return self.start_date <= d <= self.end_date


class Account(BaseModel):
    """Compte du plan : classe (1 chiffre), principal (2), divisionnaire (3), sous-comptes (4+).
    `parent` = plus long préfixe existant ; `is_leaf` = compte final (sans sous-compte)."""
    OPEN, CLOSED = "OPEN", "CLOSED"
    number = models.CharField("Numéro de compte", max_length=12)
    label = models.CharField("Intitulé", max_length=160)
    class_digit = models.CharField("Classe", max_length=1, editable=False, db_index=True)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.PROTECT, related_name="children",
                               editable=False)
    is_leaf = models.BooleanField(default=True, editable=False)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    opening_balance = models.BigIntegerField("Solde initial (+ débit, − crédit)", default=0)
    status = models.CharField("Statut", max_length=6, choices=[(OPEN, "Ouvert"), (CLOSED, "Fermé")], default=OPEN)
    description = models.TextField("Description", blank=True)

    class Meta:
        ordering = ["number"]
        constraints = [uniq("uniq_acc_account", "number")]
        indexes = [models.Index(fields=["company", "number"])]

    def __str__(self):
        return f"{self.number} · {self.label}"

    def save(self, *args, **kwargs):
        self.class_digit = (self.number or "")[:1]
        super().save(*args, **kwargs)

    @property
    def level_label(self):
        if self.is_leaf:
            return "Compte final"
        return {1: "Classe", 2: "Compte principal", 3: "Compte divisionnaire"}.get(len(self.number), "Sous-compte")


class Journal(BaseModel):
    GENERAL, OPENING, CLOSING = "GENERAL", "OPENING", "CLOSING"
    code = models.CharField("Code", max_length=10)
    label = models.CharField("Libellé", max_length=120)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    posting_mode = models.CharField("Imputation", max_length=10, default="MANUAL",
                                    choices=[("MANUAL", "Manuel"), ("AUTOMATIC", "Automatique")])
    allowed_accounts = models.CharField("Comptes de contrepartie", max_length=200, blank=True)
    number_format = models.CharField("Format n° de pièce", max_length=30, blank=True)
    number_size = models.PositiveSmallIntegerField("Taille", default=4, validators=[MinValueValidator(1), MaxValueValidator(10)])
    managers = models.ManyToManyField(dj_settings.AUTH_USER_MODEL, blank=True, related_name="acc_journals",
                                      verbose_name="Gestionnaires")
    status = models.CharField("Statut", max_length=6, choices=[("OPEN", "Ouvert"), ("CLOSED", "Fermé")], default="OPEN")
    kind = models.CharField(max_length=8, default=GENERAL, editable=False,
                            choices=[(GENERAL, "Général"), (OPENING, "À-nouveaux"), (CLOSING, "Clôture")])

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_acc_journal", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"

    @property
    def prefixes(self):
        return [p.strip() for p in self.allowed_accounts.split(",") if p.strip()]


class JournalSequence(models.Model):
    """N° de pièce du journal par exercice, attribué à la validation (sans trou)."""
    journal = models.ForeignKey(Journal, on_delete=models.CASCADE, related_name="sequences")
    year = models.PositiveSmallIntegerField()
    last_number = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = [("journal", "year")]


SIDES = [("DEBIT", "Débit"), ("CREDIT", "Crédit"), ("BALANCE_DEBIT", "Équilibre débit"), ("BALANCE_CREDIT", "Équilibre crédit")]


class EntryTemplate(BaseModel):
    FREE, CONTROLLED = "FREE", "CONTROLLED"
    code = models.CharField("Code", max_length=10)
    label = models.CharField("Libellé", max_length=120)
    group = models.CharField("Groupe", max_length=60, blank=True)
    edit_mode = models.CharField("Type d'édition", max_length=10, default=FREE,
                                 choices=[(FREE, "Édition libre"), (CONTROLLED, "Édition contrôlée")])
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    default_journal = models.ForeignKey(Journal, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="Journal par défaut")
    required_documents = models.TextField("Pièces justificatives attendues (une par ligne)", blank=True)
    description = models.TextField("Description", blank=True)
    managers = models.ManyToManyField(dj_settings.AUTH_USER_MODEL, blank=True, related_name="acc_templates",
                                      verbose_name="Gestionnaires (utilisateurs autorisés)")
    status = models.CharField("Statut", max_length=8, choices=[("ACTIVE", "Actif"), ("INACTIVE", "Inactif")], default="ACTIVE")

    class Meta:
        ordering = ["group", "code"]
        constraints = [uniq("uniq_acc_template", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class EntryTemplateLine(models.Model):
    template = models.ForeignKey(EntryTemplate, on_delete=models.CASCADE, related_name="lines")
    position = models.PositiveSmallIntegerField(default=0)
    side = models.CharField("Type de flux", max_length=14, choices=SIDES, default="DEBIT")
    required = models.BooleanField("Obligatoire", default=True)
    allowed_accounts = models.CharField("Comptes autorisés", max_length=200)
    label = models.CharField("Libellé", max_length=200, blank=True)
    default_amount = models.BigIntegerField("Montant", null=True, blank=True)
    comment = models.CharField("Commentaire", max_length=200, blank=True)

    class Meta:
        ordering = ["position"]

    @property
    def prefixes(self):
        return [p.strip() for p in self.allowed_accounts.split(",") if p.strip()]


class ImportBatch(BaseModel):
    """Transaction : lot d'écritures importé d'un autre module (§9.1)."""
    PENDING, VALIDATED, PARTIAL = "PENDING", "VALIDATED", "PARTIAL"
    MODULES = [("G_BOOKING", MODULE_LABELS["BOOKING"]), ("G_HR", MODULE_LABELS["HRPAYROLL"]),
               ("G_BUSINESS", MODULE_LABELS["BUSINESS"])]
    number = models.CharField("Numéro", max_length=24)
    module = models.CharField("Module", max_length=10, choices=MODULES)
    kind = models.CharField("Type", max_length=20)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    journal = models.ForeignKey(Journal, on_delete=models.PROTECT, related_name="+", verbose_name="Journal")
    period_from = models.DateField()
    period_to = models.DateField()
    label = models.CharField("Libellé", max_length=200)
    description = models.TextField("Description", blank=True)
    status = models.CharField("Statut", max_length=10, default=PENDING,
                              choices=[(PENDING, "Non validée"), (VALIDATED, "Validée"), (PARTIAL, "Partielle")])
    source_hash = models.CharField(max_length=64, editable=False)
    report = models.JSONField(default=dict, blank=True, editable=False)

    class Meta:
        ordering = ["-created_at"]
        constraints = [uniq("uniq_acc_batch_hash", "source_hash"), uniq("uniq_acc_batch_no", "number")]

    def __str__(self):
        return self.number


class Entry(BaseModel):
    """Opération (écriture) : en-tête + lignes. Brouillon ⇄ Validée."""
    DRAFT, VALIDATED = "DRAFT", "VALIDATED"
    number = models.CharField("Numéro", max_length=24, editable=False)
    journal_number = models.CharField("N° de pièce", max_length=30, blank=True, editable=False)
    fiscal_year = models.ForeignKey(FiscalYear, null=True, on_delete=models.PROTECT, related_name="entries", editable=False)
    date = models.DateField("Date", default=timezone.localdate)
    journal = models.ForeignKey(Journal, on_delete=models.PROTECT, related_name="entries", verbose_name="Journal")
    branch = models.ForeignKey("core.Branch", on_delete=models.PROTECT, related_name="+", verbose_name="Agence")
    template = models.ForeignKey(EntryTemplate, null=True, blank=True, on_delete=models.SET_NULL, related_name="entries",
                                 verbose_name="Modèle")
    batch = models.ForeignKey(ImportBatch, null=True, blank=True, on_delete=models.SET_NULL, related_name="entries",
                              verbose_name="Transaction", editable=False)
    source_ref = models.CharField(max_length=80, blank=True, editable=False)
    label = models.CharField("Libellé", max_length=200)
    detail = models.TextField("Détail", blank=True)
    status = models.CharField("Statut", max_length=10, default=DRAFT, choices=[(DRAFT, "Brouillon"), (VALIDATED, "Validée")])
    system_kind = models.CharField(max_length=8, blank=True, editable=False,
                                   choices=[("OPENING", "À-nouveaux"), ("CLOSING", "Clôture")])
    reversal_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="reversal",
                                       editable=False)
    correction_of = models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='corrections',editable=False)
    correction_reason = models.CharField("Motif de correction", max_length=500, blank=True, editable=False)
    objects = LiveManager.from_queryset(EntryQuerySet)()
    all_objects = AllManager.from_queryset(EntryQuerySet)()

    total_debit = models.BigIntegerField(default=0, editable=False)
    total_credit = models.BigIntegerField(default=0, editable=False)
    validated_at = models.DateTimeField(null=True, blank=True, editable=False)
    validated_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, editable=False,
                                     on_delete=models.SET_NULL, related_name="+")

    class Meta:
        base_manager_name = "all_objects"
        ordering = ["-date", "-number"]
        constraints = [uniq("uniq_acc_entry_no", "number"),
            models.UniqueConstraint(fields=['company','correction_of'],condition=Q(is_deleted=False,correction_of__isnull=False),name='uniq_live_entry_correction'),
            models.CheckConstraint(condition=Q(reversal_of__isnull=True)|Q(correction_of__isnull=True),name='entry_correction_or_reversal')]
        indexes = [models.Index(fields=["company", "fiscal_year", "date"]), models.Index(fields=["journal", "date"]),
                   models.Index(fields=["status"])]

    def __str__(self):
        return self.number or "Nouvelle écriture"

    @property
    def gap(self):
        return self.total_debit - self.total_credit

    def recompute_totals(self):
        agg = self.lines.aggregate(d=models.Sum("debit"), c=models.Sum("credit"))
        self.total_debit, self.total_credit = agg["d"] or 0, agg["c"] or 0

    def save(self, *args, **kwargs):
        from apps.core.errors import BusinessError
        if self.pk and not self._state.adding:
            previous=Entry.all_objects.filter(pk=self.pk).values().first()
            if previous and previous['status']==self.VALIDATED:
                selected=kwargs.get('update_fields')
                for f in self._meta.concrete_fields:
                    if f.name in {'updated_at','updated_by','version'}:continue
                    if selected is not None and f.name not in selected and f.attname not in selected:continue
                    convert=f.target_field.to_python if f.is_relation else f.to_python
                    if convert(getattr(self,f.attname))!=previous[f.attname]:raise BusinessError('ENTRY_VALIDATED')
        if self.status==self.VALIDATED and (self.reversal_of_id or self.correction_of_id) and not 1<=len((self.correction_reason or '').strip())<=500:
            raise BusinessError('CORRECTION_REASON')
        # Garantie applicative : une écriture validée est équilibrée et compte au moins deux lignes.
        if self.status == self.VALIDATED and self.pk and not self._state.adding:
            agg = self.lines.aggregate(d=models.Sum("debit"), c=models.Sum("credit"), n=models.Count("id"))
            if (agg["d"] or 0) != (agg["c"] or 0) or (agg["n"] or 0) < 2:
                from apps.core.errors import BusinessError
                raise BusinessError("ENTRY_UNBALANCED_DB")
        super().save(*args, **kwargs)

    def delete(self,*args,**kwargs):
        if Entry.all_objects.filter(pk=self.pk,status=self.VALIDATED).exists():
            from apps.core.errors import BusinessError
            raise BusinessError('ENTRY_VALIDATED')
        return super().delete(*args,**kwargs)


class EntryLine(models.Model):
    objects = models.Manager.from_queryset(LineQuerySet)()
    entry = models.ForeignKey(Entry, on_delete=models.CASCADE, related_name="lines")
    position = models.PositiveSmallIntegerField(default=0)
    account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name="lines")
    label = models.CharField("Libellé", max_length=200, blank=True)
    debit = models.BigIntegerField(default=0)
    credit = models.BigIntegerField(default=0)

    class Meta:
        base_manager_name = "objects"
        ordering = ["position"]
        indexes = [models.Index(fields=["account", "entry"])]
        constraints = [models.CheckConstraint(
            condition=Q(debit__gte=0, credit__gte=0) & ((Q(debit=0) & Q(credit__gt=0)) | (Q(credit=0) & Q(debit__gt=0))),
            name="acc_line_one_side")]

    def _guard(self):
        """Immutabilité (§8.3) : pas d'écriture sur les lignes d'une écriture validée ou d'un exercice clôturé."""
        from apps.core.errors import BusinessError
        ids={self.entry_id}
        if self.pk:
            old=type(self).objects.filter(pk=self.pk).values_list('entry_id',flat=True).first()
            if old:ids.add(old)
        if Entry.all_objects.filter(pk__in=ids).filter(Q(status=Entry.VALIDATED)|Q(fiscal_year__status=FiscalYear.CLOSED)).exists():
            raise BusinessError("ENTRY_VALIDATED")

    def save(self, *args, **kwargs):
        self._guard()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        self._guard()
        return super().delete(*args, **kwargs)


class ImportSource(BaseModel):
    """Correspondance code producteur → compte (§9.2), complétée par les comptes portés
    par les producteurs eux-mêmes (trésoreries, types d'opération, rubriques de paie)."""
    module = models.CharField("Module", max_length=10, choices=ImportBatch.MODULES)
    source_code = models.CharField("Code source", max_length=40)
    label = models.CharField("Libellé", max_length=120, blank=True)
    account = models.CharField("Compte", max_length=12)

    class Meta:
        ordering = ["module", "source_code"]
        constraints = [uniq("uniq_acc_import_source", "source_code")]

    def __str__(self):
        return f"{self.source_code} → {self.account}"
