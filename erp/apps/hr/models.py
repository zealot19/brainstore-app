"""G-HR — configuration (paramétrage, structure, référentiels, moteur de calcul),
personnel, contrats et événements RH (congés, absences, carrière, missions…).

Montants en XAF entiers (BigInteger) ; taux en Decimal(7,4)."""
import uuid
from datetime import date

from django.conf import settings as dj_settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models_base import BaseModel

MONTHS = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre",
          "Décembre"]
MONTHS_SHORT = ["Janv", "Févr", "Mars", "Avr", "Mai", "Juin", "Juil", "Août", "Sept", "Oct", "Nov", "Déc"]
PAY_MODES = [("CASH", "Paiement espèce"), ("TRANSFER", "Virement bancaire"), ("CHEQUE", "Chèque bancaire")]
PAY_MODES_PAYROLL = PAY_MODES + [("PAYROLL", "Élément de salaire")]
SEXES = [("M", "Masculin"), ("F", "Féminin")]
ACTIVE_STATUS = [("ACTIVE", "Actif"), ("INACTIVE", "Inactif")]


def uniq(name, *fields):
    return models.UniqueConstraint(fields=["company", *fields], condition=Q(is_deleted=False), name=name)


class PayTarget(models.Model):
    """Mode de paiement + trésorerie (banque si virement/chèque, caisse si espèces)."""
    pay_mode = models.CharField("Mode de paiement", max_length=10, choices=PAY_MODES, default="TRANSFER")
    bank = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Banque", limit_choices_to={"kind": "BANK"})
    cash = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Caisse", limit_choices_to={"kind": "CASH"})

    class Meta:
        abstract = True

    @property
    def treasury(self):
        return self.cash if self.pay_mode == "CASH" else self.bank if self.pay_mode in ("TRANSFER", "CHEQUE") else None


# ═══ Paramétrage ════════════════════════════════════════════════════════════
class HrSettings(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.OneToOneField("core.Company", on_delete=models.CASCADE, related_name="hr_settings")
    # Immatriculation
    matricule_mode = models.CharField("Mode d'attribution", max_length=6, choices=[("AUTO", "Automatique"), ("MANUAL", "Manuel")],
                                      default="AUTO")
    matricule_format = models.CharField("Format du numéro", max_length=30, default="MAT{0000}",
                                        help_text="Le bloc {0000} est remplacé par le numéro.")
    matricule_size = models.PositiveSmallIntegerField("Taille du numéro", default=4,
                                                      validators=[MinValueValidator(3), MaxValueValidator(8)])
    matricule_last = models.PositiveIntegerField("Dernier numéro attribué", default=0)
    # Sécurité sociale employeur
    employer_cnps_no = models.CharField("N° CNPS employeur", max_length=20, blank=True)
    employer_cnps_date = models.DateField("Date d'immatriculation", null=True, blank=True)
    employer_cnps_centre = models.CharField("Centre d'enregistrement", max_length=80, blank=True)
    # Salaire
    period_first_day = models.PositiveSmallIntegerField("Premier jour de la période", default=1,
                                                        validators=[MinValueValidator(1), MaxValueValidator(28)])
    cnps_ceiling = models.PositiveIntegerField("Plafond cotisable (XAF)", default=750000, validators=[MinValueValidator(1)])
    thirteenth_month = models.BooleanField("13e mois", default=False)
    auto_base_salary = models.BooleanField("Salaire de base automatique (grille)", default=True)
    use_salary_grid = models.BooleanField("Utiliser la grille salariale", default=True,
                                          help_text="Un salaire inférieur au minimum catégoriel est bloquant.")
    # Heures supplémentaires
    ot_rate_holiday = models.DecimalField("Jours non ouvrables (%)", max_digits=5, decimal_places=2, default=50)
    ot_rate_sunday = models.DecimalField("Dimanches (%)", max_digits=5, decimal_places=2, default=40)
    ot_rate_night = models.DecimalField("Heures de nuit (%)", max_digits=5, decimal_places=2, default=50)
    night_range = models.CharField("Plage de nuit", max_length=11, default="22h00-06h00")
    # Congé annuel
    leave_ref_month = models.PositiveSmallIntegerField("Mois de référence", default=1,
                                                       choices=[(i + 1, m) for i, m in enumerate(MONTHS)])
    leave_days_per_month = models.DecimalField("Droit au congé (jours / mois)", max_digits=4, decimal_places=2, default=1.5)
    leave_enjoy_after_months = models.PositiveSmallIntegerField("Début de jouissance (mois)", default=12)
    leave_allowance_pct = models.DecimalField("Allocation (%)", max_digits=5, decimal_places=2, default=100,
                                              validators=[MinValueValidator(0), MaxValueValidator(100)])
    leave_allowance_method = models.CharField(
        "Calcul de l'allocation", max_length=12, default="AVERAGE_12M",
        choices=[("AVERAGE_12M", "Moyenne des 12 derniers mois (légal)"), ("CURRENT", "Salaire actuel")],
        help_text="Moyenne de l'assiette SALCONGE des bulletins clôturés ; à défaut d'historique, salaire actuel.")
    # Fiche de présence
    report_absences = models.BooleanField("Absences", default=True)
    report_leaves = models.BooleanField("Congés", default=True)
    report_missions = models.BooleanField("Missions", default=True)
    report_trainings = models.BooleanField("Formations", default=False)
    report_holidays = models.BooleanField("Jours non ouvrables", default=True)
    # Notifications
    notif_contract_end_days = models.PositiveSmallIntegerField("Fin de contrat (jours)", default=30)
    notif_trial_end_days = models.PositiveSmallIntegerField("Fin d'essai (jours)", default=15)
    notif_birthday_days = models.PositiveSmallIntegerField("Anniversaire (jours)", default=3)
    notif_doc_expiry_days = models.PositiveSmallIntegerField("Expiration documents (jours)", default=30)
    notif_leave_start_days = models.PositiveSmallIntegerField("Départ en congé (jours)", default=7)
    notif_retirement_months = models.PositiveSmallIntegerField("Départ retraite (mois)", default=6)
    notif_step_days = models.PositiveSmallIntegerField("Avancement d'échelon (jours)", default=30)
    step_delay_years = models.PositiveSmallIntegerField("Délai avancement d'échelon (ans)", default=2)
    retirement_age = models.PositiveSmallIntegerField("Âge de la retraite (ans)", default=60)
    # Garde-fous
    loan_max_ratio = models.DecimalField("Quotité cessible (part du salaire de base)", max_digits=5, decimal_places=4,
                                         default=0.3333)
    internship_max_months = models.PositiveSmallIntegerField("Durée maximale d'un stage (mois)", default=6)
    disciplinary_max_days = models.PositiveSmallIntegerField("Mise à pied maximale (jours)", default=8)
    sod_payroll_payment = models.BooleanField(
        "Séparation des tâches paie / paiement", default=True,
        help_text="Celui qui a validé les bulletins d'un mois ne peut pas valider leur paiement.")
    updated_at = models.DateTimeField(auto_now=True)


class HrSettingsVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    settings = models.ForeignKey(HrSettings, on_delete=models.CASCADE, related_name="versions")
    data = models.JSONField()
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]


# ═══ Structure ══════════════════════════════════════════════════════════════
class Department(BaseModel):
    code = models.CharField("Code", max_length=12)
    name = models.CharField("Nom du département", max_length=80)
    parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.PROTECT, related_name="children",
                               verbose_name="Département hiérarchique parent")

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_dept_code", "code")]

    def __str__(self):
        return self.name


class SalaryCategory(BaseModel):
    """Grille salariale (convention collective) : minimum par catégorie."""
    code = models.CharField("Catégorie", max_length=10)
    min_salary = models.BigIntegerField("Salaire minimum")
    sector = models.CharField("Convention", max_length=40, blank=True, default="Transport")
    sort_order = models.PositiveSmallIntegerField("Ordre d'affichage", default=0)

    class Meta:
        ordering = ["sort_order", "code"]
        constraints = [uniq("uniq_hr_cat_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.min_salary:,} XAF".replace(",", " ")


class WorkSchedule(BaseModel):
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=80)
    weekly_hours = models.DecimalField("Heures normales / semaine", max_digits=5, decimal_places=2, default=40)
    night_work = models.BooleanField("Travail de nuit", default=False)
    is_system = models.BooleanField(default=False, editable=False)
    slots = models.JSONField("Horaires", default=dict, blank=True,
                             help_text="{1..7: ['08h00-12h00', …]} — 4 plages par jour au plus")

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_sched_code", "code")]

    def __str__(self):
        return self.label


class Position(BaseModel):
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=80)
    category = models.ForeignKey(SalaryCategory, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Catégorie")
    schedule = models.ForeignKey(WorkSchedule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Emploi du temps")
    department = models.ForeignKey(Department, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                   verbose_name="Département habituel")
    tasks = models.TextField("Tâches", blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_pos_code", "code")]

    def __str__(self):
        return self.label


class Grade(BaseModel):
    label = models.CharField("Libellé", max_length=60)
    sort_order = models.PositiveSmallIntegerField("Ordre", validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["sort_order"]
        constraints = [uniq("uniq_hr_grade_order", "sort_order")]

    def __str__(self):
        return self.label


class Partner(PayTarget, BaseModel):
    """Organismes bénéficiaires des retenues (CNPS, impôts, mutuelles) et sociétés de mise à disposition."""
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=120)
    bank_domiciliation = models.CharField("Domiciliation bancaire", max_length=80, blank=True)
    account_number = models.CharField("N° de compte", max_length=40, blank=True)
    address = models.TextField("Adresse", blank=True)
    gl_account = models.CharField("Compte de tiers", max_length=12, blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_partner_code", "code")]

    def __str__(self):
        return self.label


class ContractType(BaseModel):
    code = models.CharField("Code", max_length=10)
    label = models.CharField("Libellé", max_length=80)
    kind = models.CharField("Type", max_length=10, choices=[("PERMANENT", "Permanent"), ("TEMPORARY", "Temporaire")],
                            default="PERMANENT")
    months = models.PositiveSmallIntegerField("Nombre de mois", null=True, blank=True)
    renewals = models.CharField("Renouvellement", max_length=10, default="NONE",
                                choices=[("NONE", "Non renouvelable"), ("ONCE", "1 fois"), ("TWICE", "2 fois"), ("UNLIMITED", "Illimité")])
    max_total_months = models.PositiveSmallIntegerField("Durée maximale cumulée (mois)", null=True, blank=True)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_ctype_code", "code")]

    def __str__(self):
        return self.label

    @property
    def max_renewals(self):
        return {"NONE": 0, "ONCE": 1, "TWICE": 2}.get(self.renewals)


class ExpenseType(BaseModel):
    label = models.CharField("Libellé", max_length=80)
    gl_account = models.CharField("Compte comptable", max_length=12)
    system_code = models.CharField(max_length=20, blank=True, editable=False)

    class Meta:
        ordering = ["label"]

    def __str__(self):
        return self.label

    @property
    def is_system(self):
        return bool(self.system_code)


# ═══ Moteur de calcul ═══════════════════════════════════════════════════════
class Scale(BaseModel):
    """Barème par tranches. Mode progressif (Σ tranches × taux) ou forfaitaire (indice de la tranche)."""
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=120)
    brackets = models.JSONField("Plages", default=list, help_text="[{low, high, rate, fixed}] triées et continues")

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_scale_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"

    @property
    def mode(self):
        return "FIXED" if all(float(b.get("rate") or 0) == 0 for b in self.brackets) else "PROGRESSIVE"


class Rule(BaseModel):
    """Réglementation : formule scriptable (langage restreint, voir rules.py), versionnée."""
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=120)
    active = models.BooleanField("Actif", default=True)
    scale = models.ForeignKey(Scale, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                              verbose_name="Barème")
    params = models.CharField("Paramètres (clé=valeur;…)", max_length=200, blank=True)
    source = models.TextField("Code source")
    current_version = models.PositiveIntegerField(default=1, editable=False)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_rule_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class RuleVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    rule = models.ForeignKey(Rule, on_delete=models.CASCADE, related_name="versions")
    version = models.PositiveIntegerField()
    source = models.TextField()
    params = models.CharField(max_length=200, blank=True)
    created_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-version"]
        unique_together = [("rule", "version")]


ALLOWANCE_KINDS = [("BASE_SALARY", "Salaire Base"), ("OVERTIME", "Heure supplémentaire"), ("BONUS", "Prime"),
                   ("INDEMNITY", "Indemnité"), ("EXCEPTIONAL", "Élément exceptionnel"), ("IN_KIND", "Avantage en nature")]
ATTRIBUTION = [("MANUAL", "Manuel"), ("AUTO", "Automatique")]


class Allowance(BaseModel):
    """Avantage de salaire (rubrique de gain)."""
    kind = models.CharField("Type d'avantage", max_length=12, choices=ALLOWANCE_KINDS, default="BONUS")
    attribution = models.CharField("Attribution", max_length=6, choices=ATTRIBUTION, default="MANUAL")
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=80)
    period_unit = models.CharField("Base salaire", max_length=6, default="MONTH",
                                   choices=[("MONTH", "Mois"), ("WEEK", "Semaine"), ("DAY", "Jour"), ("HOUR", "Heure"),
                                            ("TASK", "Tâche")])
    is_permanent = models.BooleanField("Permanent", default=True)
    is_variable = models.BooleanField("Variable", default=False)
    prorata = models.BooleanField("Prorata temporis", default=False, help_text="Réduit au prorata des jours payés.")
    taxable = models.BooleanField("Imposable", default=True)
    rule = models.ForeignKey(Rule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Réglementation (formule)")
    gl_third = models.CharField("Compte de tiers", max_length=12, blank=True)
    gl_charge1 = models.CharField("Compte de charge 1", max_length=12, blank=True)
    gl_charge2 = models.CharField("Compte de charge 2", max_length=12, blank=True)
    sort_order = models.PositiveSmallIntegerField("Ordre au bulletin", default=50)
    is_system = models.BooleanField(default=False, editable=False)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["sort_order", "code"]
        constraints = [uniq("uniq_hr_allow_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class SalaryBase(BaseModel):
    """Assiette : somme des gains inclus, plafonnée."""
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=80)
    ceiling = models.BigIntegerField("Plafond", null=True, blank=True)
    allowances = models.ManyToManyField(Allowance, blank=True, related_name="bases", verbose_name="Avantages de salaire inclus")
    is_system = models.BooleanField(default=False, editable=False)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_hr_base_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class Deduction(BaseModel):
    """Retenue sur salaire : part salariale (retenue) et part patronale (charge)."""
    kind = models.CharField("Type de retenue", max_length=8, default="SOCIAL",
                            choices=[("TAX", "Impôt"), ("LEVY", "Taxe"), ("SOCIAL", "Cotisation sociale"), ("LOAN", "Prêts / avances")])
    attribution = models.CharField("Attribution", max_length=6, choices=ATTRIBUTION, default="AUTO")
    code = models.CharField("Code", max_length=12)
    label = models.CharField("Libellé", max_length=120)
    beneficiary = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                    verbose_name="Bénéficiaire")
    base = models.ForeignKey(SalaryBase, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Base de calcul")
    depends_on = models.CharField("Calculée sur la retenue", max_length=12, blank=True,
                                  help_text="Ex. CAC = 10 % de l'IRPP : base = montant de la retenue IRPP.")
    scale = models.ForeignKey(Scale, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                              verbose_name="Barème de calcul")
    rule = models.ForeignKey(Rule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Réglementation")
    rate_employee = models.DecimalField("Taux salarial", max_digits=7, decimal_places=4, default=0)
    rate_employer = models.DecimalField("Taux patronal", max_digits=7, decimal_places=4, default=0)
    params = models.CharField("Paramètres", max_length=200, blank=True)
    gl_third = models.CharField("Compte de tiers", max_length=12, blank=True)
    gl_charge1 = models.CharField("Compte de charge 1", max_length=12, blank=True)
    gl_charge2 = models.CharField("Compte de charge 2", max_length=12, blank=True)
    sort_order = models.PositiveSmallIntegerField("Ordre de calcul", default=50)
    is_system = models.BooleanField(default=False, editable=False)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["sort_order", "code"]
        constraints = [uniq("uniq_hr_ded_code", "code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class LeavePermission(BaseModel):
    label = models.CharField("Libellé", max_length=80)
    days = models.PositiveSmallIntegerField("Nombre de jours", validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["label"]

    def __str__(self):
        return f"{self.label} ({self.days} j)"


class Holiday(BaseModel):
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    reason = models.CharField("Motif", max_length=120)
    comments = models.TextField("Commentaires", blank=True)
    is_legal = models.BooleanField("Fête légale", default=True)

    class Meta:
        ordering = ["start_date"]

    def __str__(self):
        return self.reason

    @property
    def days(self):
        return (self.end_date - self.start_date).days + 1


# ═══ Personnel ══════════════════════════════════════════════════════════════
COUNTRIES = [("CM", "Cameroun"), ("TD", "Tchad"), ("CF", "RCA"), ("NG", "Nigeria"), ("GA", "Gabon"), ("CG", "Congo"),
             ("GQ", "Guinée équatoriale"), ("FR", "France"), ("XX", "Autre")]
MARITAL = [("SINGLE", "Célibataire"), ("MARRIED", "Marié(e)"), ("DIVORCED", "Divorcé(e)"), ("WIDOWED", "Veuf(ve)")]


class Person(BaseModel):
    matricule = models.CharField("Matricule", max_length=20, blank=True, help_text="Généré automatiquement si vide.")
    last_name = models.CharField("Nom", max_length=60)
    first_name = models.CharField("Prénom", max_length=80)
    birth_country = models.CharField("Pays de naissance", max_length=2, choices=COUNTRIES, default="CM")
    birth_date = models.DateField("Date de naissance")
    birth_place = models.CharField("Lieu de naissance", max_length=80, blank=True)
    sex = models.CharField("Sexe", max_length=1, choices=SEXES, default="M")
    marital_status = models.CharField("Statut civil", max_length=10, choices=MARITAL, default="SINGLE")
    children_count = models.PositiveSmallIntegerField("Nombre d'enfants", default=0)
    id_card_no = models.CharField("CNI / Titre de séjour", max_length=30, blank=True)
    id_card_issued_at = models.CharField("Délivrée à", max_length=60, blank=True)
    id_card_issued_on = models.DateField("Délivrée le", null=True, blank=True)
    id_card_expires_on = models.DateField("Expire le", null=True, blank=True)
    passport_no = models.CharField("Passeport", max_length=30, blank=True)
    passport_expires_on = models.DateField("Passeport : expire le", null=True, blank=True)
    driving_licence_no = models.CharField("Permis de conduire", max_length=30, blank=True)
    driving_licence_expires_on = models.DateField("Permis : expire le", null=True, blank=True)
    cnps_no = models.CharField("N° sécurité sociale (CNPS)", max_length=20, blank=True)
    cnps_registered_on = models.DateField("Date d'immatriculation", null=True, blank=True)
    cnps_centre = models.CharField("Centre d'enregistrement", max_length=80, blank=True)
    bank = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                             verbose_name="Banque", limit_choices_to={"kind": "BANK"})
    bank_account = models.CharField("Compte principal (RIB)", max_length=40, blank=True)
    phone1 = models.CharField("Téléphone 1", max_length=20)
    phone2 = models.CharField("Téléphone 2", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    address = models.CharField("Adresse", max_length=200, blank=True)
    father_name = models.CharField("Nom du père", max_length=120, blank=True)
    mother_name = models.CharField("Nom de la mère", max_length=120, blank=True)
    spouse_name = models.CharField("Nom du conjoint", max_length=120, blank=True)
    emergency_contact = models.CharField("Personne à prévenir", max_length=160, blank=True)
    comments = models.TextField("Commentaires", blank=True)
    status = models.CharField("Statut", max_length=8, choices=ACTIVE_STATUS, default="ACTIVE")

    class Meta:
        ordering = ["last_name", "first_name"]
        constraints = [uniq("uniq_hr_matricule", "matricule")]

    def __str__(self):
        return f"{self.full_name} · {self.matricule}"

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"

    def age(self, on=None):
        on = on or timezone.localdate()
        b = self.birth_date
        return on.year - b.year - ((on.month, on.day) < (b.month, b.day))

    @property
    def active_contract(self):
        return self.contracts.exclude(status="STOPPED").first()


class PersonExperience(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="experiences")
    employer = models.CharField("Entreprise", max_length=120)
    position = models.CharField("Poste", max_length=80)
    start_month = models.DateField("Début")
    end_month = models.DateField("Fin", null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-start_month"]


class PersonEducation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="educations")
    diploma = models.CharField("Diplôme", max_length=80)
    school = models.CharField("École", max_length=120)
    year = models.PositiveSmallIntegerField("Année")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-year"]


class PersonChild(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="children")
    full_name = models.CharField("Nom", max_length=120)
    birth_date = models.DateField("Naissance")
    sex = models.CharField("Sexe", max_length=1, choices=SEXES, default="M")
    is_dependent = models.BooleanField("À charge", default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["birth_date"]


DOC_TYPES = [("SIGNED_CONTRACT", "Contrat signé"), ("ID_CARD", "CNI"), ("DIPLOMA", "Diplôme"),
             ("MEDICAL_CERT", "Certificat médical"), ("OTHER", "Autre")]


class PersonDocument(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name="documents")
    doc_type = models.CharField("Type", max_length=16, choices=DOC_TYPES, default="OTHER")
    file = models.FileField(upload_to="hr/documents/%Y/%m/")
    file_name = models.CharField("Fichier", max_length=200)
    size = models.PositiveIntegerField(default=0)
    expires_on = models.DateField("Expire le", null=True, blank=True)
    uploaded_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    uploaded_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-uploaded_at"]


# ═══ Contrats ═══════════════════════════════════════════════════════════════
PAY_KINDS = [("MONTHLY", "Salaire mensuel"), ("HOURLY", "Salaire horaire"), ("DAILY", "Salaire journalier"),
             ("WEEKLY", "Salaire hebdomadaire"), ("TASK", "Salaire à la tâche")]
STOP_REASONS = [("RESIGNATION", "Démission"), ("DISMISSAL", "Licenciement"), ("END_OF_FIXED_TERM", "Fin de CDD"),
                ("RETIREMENT", "Retraite"), ("DEATH", "Décès"), ("MUTUAL", "Rupture conventionnelle")]


class Contract(PayTarget, BaseModel):
    ACTIVE, SUSPENDED, STOPPED = "ACTIVE", "SUSPENDED", "STOPPED"
    person = models.ForeignKey(Person, on_delete=models.PROTECT, related_name="contracts", verbose_name="Personnel")
    contract_type = models.ForeignKey(ContractType, on_delete=models.PROTECT, related_name="+", verbose_name="Type de contrat")
    grade = models.ForeignKey(Grade, null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Grade")
    hired_on = models.DateField("Date d'embauche")
    start_date = models.DateField("Début du contrat")
    trial_end_date = models.DateField("Fin de période d'essai", null=True, blank=True)
    end_date = models.DateField("Fin du contrat", null=True, blank=True)
    is_retired = models.BooleanField("En retraite", default=False)
    leave_days_per_month = models.DecimalField("Droit congé (j/mois)", max_digits=4, decimal_places=2, default=1.5)
    leave_allowance_pct = models.DecimalField("Allocation congé (%)", max_digits=5, decimal_places=2, default=100)
    branch = models.ForeignKey("core.Branch", on_delete=models.PROTECT, related_name="+", verbose_name="Agence")
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="contracts", verbose_name="Département")
    position = models.ForeignKey(Position, on_delete=models.PROTECT, related_name="contracts", verbose_name="Poste")
    schedule = models.ForeignKey(WorkSchedule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Emploi du temps")
    pay_kind = models.CharField("Rémunération", max_length=8, choices=PAY_KINDS, default="MONTHLY")
    category = models.ForeignKey(SalaryCategory, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Catégorie")
    base_salary = models.BigIntegerField("Salaire de base", validators=[MinValueValidator(1)])
    monthly_hours = models.DecimalField("Taux mensuel (heures)", max_digits=6, decimal_places=2, default=173.33)
    status = models.CharField("Statut", max_length=10, default=ACTIVE,
                              choices=[(ACTIVE, "En cours"), (SUSPENDED, "Suspendu"), (STOPPED, "Arrêté")])
    stop_reason = models.CharField("Motif d'arrêt", max_length=20, choices=STOP_REASONS, blank=True)
    stopped_on = models.DateField("Date d'arrêt", null=True, blank=True)
    suspend_reason = models.TextField("Motif de suspension", blank=True)
    renewal_count = models.PositiveSmallIntegerField(default=0, editable=False)
    previous_contract = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                          editable=False)
    extra_deductions = models.ManyToManyField(Deduction, blank=True, related_name="+", verbose_name="Retenues souscrites",
                                              help_text="Retenues à attribution manuelle (mutuelle…).",
                                              limit_choices_to={"attribution": "MANUAL"})

    class Meta:
        ordering = ["person__last_name"]
        constraints = [models.UniqueConstraint(fields=["company", "person"], condition=Q(is_deleted=False) & ~Q(status="STOPPED"),
                                               name="uniq_hr_live_contract")]

    def __str__(self):
        return f"{self.person.full_name} · {self.contract_type.code}"

    def seniority(self, on):
        return round((on - self.hired_on).days / 365.25, 2)


class ContractAllowance(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contract = models.ForeignKey(Contract, on_delete=models.CASCADE, related_name="allowances")
    allowance = models.ForeignKey(Allowance, on_delete=models.PROTECT, related_name="+")
    amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("contract", "allowance")]


EXT_STATUS = [("PENDING", "En attente"), ("ACTIVE", "En cours"), ("ENDED", "Terminé")]
EXT_PAY = [("NONE", "Aucune"), ("PERIODIC", "Périodique"), ("LUMP_SUM", "Forfaitaire")]


class ExternalStaff(PayTarget, BaseModel):
    matricule = models.CharField("Matricule", max_length=20, blank=True)
    display_name = models.CharField("Personne / équipe", max_length=120)
    status = models.CharField("Statut", max_length=8, choices=EXT_STATUS, default="PENDING")
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    pay_kind = models.CharField("Rémunération", max_length=10, choices=EXT_PAY, default="PERIODIC")
    amount = models.BigIntegerField("Montant", default=0)
    kind = models.CharField("Type", max_length=14, default="TEMP_WORKER",
                            choices=[("TEMP_WORKER", "Intérimaire"), ("CONSULTANT", "Consultant"),
                                     ("SUBCONTRACTOR", "Sous-traitant"), ("LENT", "Personnel prêté"),
                                     ("SECONDED", "Personnel détaché")])
    qualification = models.CharField("Qualification", max_length=80, blank=True)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    partner = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                verbose_name="Entreprise")
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    address = models.CharField("Adresse", max_length=200, blank=True)
    tasks = models.TextField("Tâches", blank=True)

    class Meta:
        ordering = ["-start_date"]
        constraints = [uniq("uniq_hr_ext_mat", "matricule")]

    def __str__(self):
        return f"{self.display_name} · {self.matricule}"


class Internship(PayTarget, BaseModel):
    matricule = models.CharField("Matricule", max_length=20, blank=True)
    full_name = models.CharField("Nom et prénom", max_length=120)
    status = models.CharField("Statut", max_length=8, choices=EXT_STATUS, default="PENDING")
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    pay_kind = models.CharField("Gratification", max_length=10, choices=EXT_PAY, default="NONE")
    amount = models.BigIntegerField("Montant", default=0)
    school = models.CharField("École", max_length=120)
    diploma = models.CharField("Diplôme préparé", max_length=60, blank=True)
    study_field = models.CharField("Filière", max_length=80, blank=True)
    specialty = models.CharField("Spécialité", max_length=80, blank=True)
    level = models.CharField("Niveau", max_length=20, blank=True)
    topic = models.CharField("Thème du stage", max_length=200, blank=True)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    supervisor = models.ForeignKey(Person, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                   verbose_name="Encadreur")
    comments = models.TextField("Commentaires", blank=True)

    class Meta:
        ordering = ["-start_date"]
        constraints = [uniq("uniq_hr_intern_mat", "matricule")]

    def __str__(self):
        return f"{self.full_name} · {self.matricule}"


# ═══ Événements RH ══════════════════════════════════════════════════════════
class PayPeriodField(models.Model):
    """Mois de paie (AAAA-MM) visé par un élément payé « sur salaire »."""
    pay_period = models.CharField("Mois de paie", max_length=7, blank=True, help_text="AAAA-MM")

    class Meta:
        abstract = True


LEAVE_TYPES = [("ANNUAL", "Congé annuel"), ("MATERNITY", "Congé maternité"), ("SICK", "Congé maladie"),
               ("ACCIDENT", "Congé accident"), ("TRAINING", "Congé formation"), ("UNPAID", "Congé sans solde")]


class LeaveRequest(PayTarget, PayPeriodField, BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="leaves", verbose_name="Personne")
    leave_type = models.CharField("Type de congé", max_length=10, choices=LEAVE_TYPES, default="ANNUAL")
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    days = models.DecimalField("Nb jours", max_digits=5, decimal_places=1, default=0)
    allowance = models.BigIntegerField("Allocation", default=0)
    comments = models.TextField("Commentaires", blank=True)
    reject_reason = models.TextField(blank=True, editable=False)
    status = models.CharField("Statut", max_length=8, default="PENDING",
                              choices=[("PENDING", "En attente"), ("APPROVED", "Validé"), ("PAID", "Payé"), ("REJECTED", "Rejeté")])
    pay_mode = models.CharField("Mode de paiement", max_length=10, choices=PAY_MODES_PAYROLL, default="PAYROLL")

    class Meta:
        ordering = ["-start_date"]


class Absence(BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="absences", verbose_name="Personne")
    permission = models.ForeignKey(LeavePermission, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                   verbose_name="Permission")
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    days = models.DecimalField("Nb jours", max_digits=5, decimal_places=1, default=1)
    charged_to_leave = models.BooleanField("Imputer sur le congé", default=False)
    paid = models.BooleanField("Payée", default=False)
    justified = models.BooleanField("Justifiée", default=False)
    reason = models.CharField("Motif", max_length=200)
    comments = models.TextField("Commentaires", blank=True)
    status = models.CharField("Statut", max_length=10, default="ENTERED",
                              choices=[("ENTERED", "Saisie"), ("VALIDATED", "Validée")])

    class Meta:
        ordering = ["-start_date"]


class Suspension(PayPeriodField, BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="suspensions", verbose_name="Personne")
    suspension_date = models.DateField("Date de suspension")
    days = models.PositiveSmallIntegerField("Nb jours", validators=[MinValueValidator(1)])
    reason = models.CharField("Motif", max_length=200)
    details = models.TextField("Plus de détails", blank=True)
    status = models.CharField("Statut", max_length=8, default="ACTIVE", choices=[("ACTIVE", "En cours"), ("LIFTED", "Levée")])

    class Meta:
        ordering = ["-suspension_date"]


MOVE_STATUS = [("PENDING", "En attente"), ("APPLIED", "Appliquée"), ("CANCELLED", "Annulée")]


class CareerMove(BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="career_moves", verbose_name="Personne")
    kind = models.CharField("Type", max_length=16, default="PROMOTION",
                            choices=[("PROMOTION", "Promotion"), ("DEMOTION", "Rétrogradation"), ("ACTING", "Intérim"),
                                     ("ROTATION", "Rotation"), ("RECLASSIFICATION", "Reclassement")])
    effective_date = models.DateField("Date d'effet")
    schedule = models.ForeignKey(WorkSchedule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Emploi du temps")
    position = models.ForeignKey(Position, on_delete=models.PROTECT, related_name="+", verbose_name="Poste")
    grade = models.ForeignKey(Grade, null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Grade")
    pay_kind = models.CharField("Rémunération", max_length=8, choices=PAY_KINDS, default="MONTHLY")
    category = models.ForeignKey(SalaryCategory, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Catégorie")
    base_salary = models.BigIntegerField("Nouveau salaire de base", validators=[MinValueValidator(1)])
    monthly_hours = models.DecimalField("Taux mensuel", max_digits=6, decimal_places=2, default=173.33)
    comments = models.TextField("Commentaires", blank=True)
    previous_values = models.JSONField(null=True, blank=True, editable=False)
    applied_on_contract = models.BooleanField(default=False, editable=False)
    status = models.CharField("Statut", max_length=10, choices=MOVE_STATUS, default="PENDING")

    class Meta:
        ordering = ["-effective_date"]


class Transfer(BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="transfers", verbose_name="Personne")
    kind = models.CharField("Type", max_length=12, default="MUTATION",
                            choices=[("MUTATION", "Mutation"), ("ASSIGNMENT", "Affectation"), ("SECONDMENT", "Détachement")])
    transfer_date = models.DateField("Date du transfert")
    schedule = models.ForeignKey(WorkSchedule, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Emploi du temps")
    branch = models.ForeignKey("core.Branch", on_delete=models.PROTECT, related_name="+", verbose_name="Agence d'arrivée")
    department = models.ForeignKey(Department, on_delete=models.PROTECT, related_name="+", verbose_name="Département")
    comments = models.TextField("Commentaires", blank=True)
    previous_values = models.JSONField(null=True, blank=True, editable=False)
    applied_on_contract = models.BooleanField(default=False, editable=False)
    status = models.CharField("Statut", max_length=10, default="PENDING",
                              choices=[("PENDING", "En attente"), ("APPLIED", "Appliqué"), ("CANCELLED", "Annulé")])

    class Meta:
        ordering = ["-transfer_date"]


class Mission(PayTarget, PayPeriodField, BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="missions", verbose_name="Personne")
    order_no = models.CharField("N° d'ordre", max_length=20, blank=True, help_text="Auto si vide.")
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    fees = models.BigIntegerField("Frais de mission", default=0, validators=[MinValueValidator(0)])
    transport_mode = models.CharField("Mode de transport", max_length=60, blank=True)
    place = models.CharField("Lieu de mission", max_length=80)
    reason = models.CharField("Motif", max_length=200)
    comments = models.TextField("Commentaires", blank=True)
    status = models.CharField("Statut", max_length=10, default="DRAFT",
                              choices=[("DRAFT", "Brouillon"), ("VALIDATED", "Validée"), ("PAID", "Payée"), ("CANCELLED", "Annulée")])
    pay_mode = models.CharField("Mode de paiement", max_length=10, choices=PAY_MODES_PAYROLL, default="CASH")

    class Meta:
        ordering = ["-start_date"]
        constraints = [uniq("uniq_hr_mission_no", "order_no")]


class Training(BaseModel):
    contract = models.ForeignKey(Contract, on_delete=models.PROTECT, related_name="trainings", verbose_name="Personne")
    kind = models.CharField("Type", max_length=10, default="INTERNAL",
                            choices=[("INTERNAL", "Formation interne"), ("EXTERNAL", "Formation externe")])
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")
    title = models.CharField("Intitulé de la formation", max_length=160)
    trainer = models.CharField("Formateur", max_length=120, blank=True)
    trainer_contact = models.CharField("Contact", max_length=60, blank=True)
    fees = models.BigIntegerField("Frais de formation", default=0, validators=[MinValueValidator(0)])
    certificate = models.BooleanField("Certificat", default=False)
    place = models.CharField("Lieu de formation", max_length=120, blank=True)
    comments = models.TextField("Commentaires", blank=True)
    status = models.CharField("Statut", max_length=12, default="PLANNED",
                              choices=[("PLANNED", "Planifiée"), ("IN_PROGRESS", "En cours"), ("DONE", "Terminée"),
                                       ("CANCELLED", "Annulée")])

    class Meta:
        ordering = ["-start_date"]


def period_key(d: date):
    return f"{d.year:04d}-{d.month:02d}"


class RuleSchedule(models.Model):
    """Future dated overlay; the legacy rule remains the fallback baseline."""
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    rule=models.ForeignKey(Rule,on_delete=models.PROTECT,related_name='schedules')
    version=models.OneToOneField(RuleVersion,on_delete=models.PROTECT,related_name='schedule')
    supersedes=models.ForeignKey('self',null=True,blank=True,on_delete=models.PROTECT,related_name='successors')
    effective_from=models.DateField("Date d'effet")
    effective_until=models.DateField("Dernier jour d'effet",null=True,blank=True)
    active=models.BooleanField('Réglementation active',default=True)
    status=models.CharField(max_length=10,default='SCHEDULED',choices=[('SCHEDULED','Programmée'),('CANCELLED','Annulée')])
    reason=models.CharField('Motif',max_length=500)
    created_by=models.ForeignKey(dj_settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='+')
    created_at=models.DateTimeField(default=timezone.now)
    cancelled_at=models.DateTimeField(null=True,blank=True)
    cancelled_by=models.ForeignKey(dj_settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    cancellation_reason=models.CharField(max_length=500,blank=True)

    class Meta:
        ordering=['effective_from','created_at']
        constraints=[models.CheckConstraint(condition=Q(effective_until__isnull=True)|Q(effective_until__gte=models.F('effective_from')),name='hr_rule_schedule_dates'),
            models.UniqueConstraint(fields=['rule','effective_from'],condition=Q(status='SCHEDULED'),name='uniq_hr_rule_schedule_start')]
