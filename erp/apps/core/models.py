"""Socle : société, paramétrage, agences, devises, numérotation, notifications,
pièces jointes et brouillons — tables partagées par tous les modules."""
import uuid
from decimal import Decimal

from django.conf import settings as dj_settings
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import AllManager, BaseModel, LiveManager

COUNTRIES = [("CM", "Cameroun"), ("TD", "Tchad"), ("CF", "RCA"), ("GA", "Gabon"),
             ("CG", "Congo"), ("GQ", "Guinée équatoriale"), ("NG", "Nigeria"), ("FR", "France")]
LANGUAGES = [("fr-FR", "Français"), ("en-GB", "English")]
DATE_FORMATS = [("DD/MM/YYYY", "JJ/MM/AAAA"), ("YYYY-MM-DD", "AAAA-MM-JJ")]
TIMEZONES = [("Africa/Douala", "Africa/Douala (UTC+1)"), ("Africa/Lagos", "Africa/Lagos (UTC+1)"),
             ("Africa/Ndjamena", "Africa/Ndjamena (UTC+1)"), ("Africa/Abidjan", "Africa/Abidjan (UTC+0)"),
             ("Europe/Paris", "Europe/Paris")]


class Company(models.Model):
    """Locataire (tenant). Les informations d'identité vivent dans CompanySettings."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField("Code", max_length=20, unique=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Société"

    def __str__(self):
        s = getattr(self, "settings", None)
        return s.name if s else self.code


niu_validator = RegexValidator(r"^[A-Za-z0-9]{14}$", "Le NIU compte 14 caractères alphanumériques (format DGI).")


class CompanySettings(models.Model):
    """Paramétrage : une ligne par société, versionnée à chaque enregistrement."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.OneToOneField(Company, on_delete=models.CASCADE, related_name="settings")
    # Entreprise
    name = models.CharField("Nom de l'entreprise", max_length=120)
    short_name = models.CharField("Sigle", max_length=20, blank=True)
    legal_name = models.CharField("Raison sociale", max_length=150)
    slogan = models.CharField("Slogan", max_length=255, blank=True)
    legal_form = models.CharField("Forme juridique", max_length=40, blank=True)
    cnps_number = models.CharField("Numéro CNPS", max_length=50, blank=True)
    vat_number = models.CharField("Numéro TVA", max_length=50, blank=True)
    postal_code = models.CharField("Code postal", max_length=20, blank=True)
    business_activity = models.CharField("Activité", max_length=150, blank=True)
    share_capital = models.DecimalField("Capital social", max_digits=16, decimal_places=0, null=True, blank=True,
                                        validators=[MinValueValidator(0)])
    rccm = models.CharField("RCCM", max_length=40, blank=True)
    niu = models.CharField("NIU", max_length=20, blank=True, validators=[niu_validator])
    local_currency_code = models.CharField("Devise locale", max_length=3, default="XAF")
    # Coordonnées
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    fax = models.CharField("Fax", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    website = models.CharField("Site web", max_length=120, blank=True)
    po_box = models.CharField("Boîte postale", max_length=40, blank=True)
    address = models.CharField("Adresse", max_length=200, blank=True)
    city = models.CharField("Ville", max_length=60, blank=True)
    country_code = models.CharField("Pays", max_length=2, choices=COUNTRIES, default="CM")
    logo = models.ImageField("Logo", upload_to="company/logo/", null=True, blank=True)
    # Sécurité des sessions
    lock_after_minutes = models.PositiveSmallIntegerField("Verrouillage après inactivité (min)", default=30)
    password_min_length = models.PositiveSmallIntegerField("Longueur minimale du mot de passe", default=8,
                                                           validators=[MinValueValidator(8)])
    password_expiry_days = models.PositiveSmallIntegerField("Expiration du mot de passe (jours)", default=90)
    max_failed_logins = models.PositiveSmallIntegerField("Échecs avant verrouillage du compte", default=5,
                                                         validators=[MinValueValidator(1)])
    max_concurrent_sessions = models.PositiveSmallIntegerField("Sessions simultanées par utilisateur", default=3,
                                                               validators=[MinValueValidator(1)])
    # Only the General Administrator switches it, from the platform console; off by default.
    require_mfa = models.BooleanField("Vérification en deux étapes obligatoire", default=False)
    # Régionalisation
    default_language = models.CharField("Langue des documents imprimés", max_length=5, choices=LANGUAGES, default="fr-FR",
                                        help_text="Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette "
                                                  "langue, quelle que soit la langue d'interface de l'utilisateur.")
    timezone = models.CharField("Fuseau horaire", max_length=40, choices=TIMEZONES, default="Africa/Douala")
    date_format = models.CharField("Format de date", max_length=12, choices=DATE_FORMATS, default="DD/MM/YYYY")
    phone_calling_code = models.CharField("Indicatif téléphonique", max_length=4, default="+237",
        validators=[RegexValidator(r"^\+[1-9][0-9]{0,2}$", "Indicatif international invalide")])
    phone_national_digits = models.PositiveSmallIntegerField("Chiffres du numéro national", default=9,
        validators=[MinValueValidator(1), MaxValueValidator(14)])
    country_profile_version = models.CharField(max_length=40, blank=True, editable=False)
    country_profile_data = models.JSONField(default=dict, blank=True, editable=False)
    # Réplication
    replication_server_name = models.CharField("Nom du serveur", max_length=60, blank=True)
    replication_url = models.CharField("Adresse", max_length=200, blank=True)
    replication_site_code = models.CharField("Identifiant du site", max_length=40, blank=True)
    replication_secret_enc = models.BinaryField(null=True, blank=True, editable=False)
    storage_quota_mb = models.PositiveIntegerField("Espace disque (quota, Mo)", default=1000)
    updated_at = models.DateTimeField(auto_now=True)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = "Paramétrage"

    def __str__(self):
        return self.legal_name or self.name

    @property
    def full_address(self):
        return ", ".join(x for x in [self.address, self.city] if x)


class CompanySettingsVersion(models.Model):
    """Historique : un instantané JSON à chaque enregistrement du Paramétrage."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    settings = models.ForeignKey(CompanySettings, on_delete=models.CASCADE, related_name="versions")
    data = models.JSONField()
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]


class Branch(BaseModel):
    """Agence / site de l'entreprise (référentiel partagé par tous les modules)."""
    ACTIVE, INACTIVE = "ACTIVE", "INACTIVE"
    STATUS = [(ACTIVE, "Active"), (INACTIVE, "Inactive")]

    code = models.CharField("Sigle de l'agence", max_length=12)
    name = models.CharField("Nom de l'agence", max_length=80)
    country_code = models.CharField("Pays", max_length=2, choices=COUNTRIES, default="CM")
    city = models.CharField("Ville", max_length=60)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    address = models.TextField("Adresse", blank=True)
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=ACTIVE)
    site = models.ForeignKey("sync.Site", null=True, blank=True, on_delete=models.SET_NULL, related_name="branches",
                             verbose_name="Site de réplication")
    analytic_code = models.CharField("Code analytique", max_length=20, blank=True)

    class Meta:
        verbose_name = "Agence"
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False), name="uniq_branch_code")]

    def __str__(self):
        return self.name


class Currency(BaseModel):
    code = models.CharField("Symbole / code ISO", max_length=3)
    name = models.CharField("Nom de la devise", max_length=60)
    symbol = models.CharField("Symbole d'affichage", max_length=5, blank=True)
    is_local = models.BooleanField("Devise locale", default=False)
    is_active = models.BooleanField("Active", default=True)

    class Meta:
        verbose_name = "Devise"
        ordering = ["-is_local", "code"]
        constraints = [
            models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False), name="uniq_currency_code"),
            models.UniqueConstraint(fields=["company"], condition=models.Q(is_local=True, is_deleted=False),
                                    name="uniq_local_currency"),
        ]

    def __str__(self):
        return f"{self.name} ({self.code})"

    @property
    def rate(self):
        """Taux courant : dernier taux daté ≤ maintenant (1 pour la devise locale)."""
        if self.is_local:
            return Decimal(1)
        r = self.rates.filter(valid_from__lte=timezone.now()).order_by("-valid_from").first()
        return r.rate if r else None


class ExchangeRate(models.Model):
    MANUAL, BEAC = "MANUAL", "BEAC"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    currency = models.ForeignKey(Currency, on_delete=models.CASCADE, related_name="rates")
    rate = models.DecimalField("Taux", max_digits=18, decimal_places=6, validators=[MinValueValidator(Decimal("0.000001"))])
    valid_from = models.DateTimeField(default=timezone.now)
    source = models.CharField(max_length=20, default=MANUAL, choices=[(MANUAL, "Saisie"), (BEAC, "BEAC")])
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-valid_from"]


class NumberSequence(models.Model):
    """Compteurs de numérotation (matricules, numéros de documents) — propres à l'instance."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="+")
    key = models.CharField(max_length=60)
    prefix = models.CharField(max_length=20, blank=True)
    padding = models.PositiveSmallIntegerField(default=3)
    next_value = models.PositiveIntegerField(default=1)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["company", "key"], name="uniq_sequence_key")]


class Notification(models.Model):
    KINDS = [
        ("LICENCE_EXPIRY", "Licence bientôt expirée"), ("QUOTA_ALERT", "Quota de stockage"),
        ("BACKUP_FAILED", "Sauvegarde échouée"), ("ACCOUNT_LOCKED", "Compte verrouillé"),
        ("REPLICATION_ERROR", "Erreur de réplication"), ("MAIL_SERVER_DOWN", "Serveur de messagerie injoignable"),
        ("TASK_DUE", "Tâche à échéance"), ("NEW_MESSAGE", "Nouveau message"), ("INFO", "Information"),
        ("MODULE_RESTORED", "Module restauré"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="+")
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    kind = models.CharField(max_length=30, choices=KINDS, default="INFO")
    title = models.CharField(max_length=160)
    body = models.TextField(blank=True)
    link = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    read_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]


def attachment_path(instance, filename):
    return f"attachments/{instance.company_id}/{instance.object_type}/{instance.object_id}/{filename}"


class Attachment(models.Model):
    """Pièce jointe rattachée à n'importe quel enregistrement (type + id)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="+")
    object_type = models.CharField(max_length=60, db_index=True)
    object_id = models.UUIDField(db_index=True)
    file = models.FileField(upload_to=attachment_path, max_length=500)
    file_name = models.CharField(max_length=200)
    size = models.BigIntegerField(default=0)
    mime = models.CharField(max_length=100, blank=True)
    uploaded_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]


class Draft(models.Model):
    """Formulaire non enregistré (tous modules) — purgé par « Vider les brouillons »."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="+")
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="drafts")
    screen = models.CharField(max_length=60)
    object_id = models.UUIDField(null=True, blank=True)
    data = models.JSONField(default=dict)
    updated_at = models.DateTimeField(default=timezone.now)


class CompanyOwnership(models.Model):
    """One designated administrator in the company's own database."""
    company = models.OneToOneField(Company, primary_key=True, on_delete=models.PROTECT, related_name="ownership")
    owner = models.OneToOneField(dj_settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="owned_company")
    activated_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)


class OwnerActivationReceipt(models.Model):
    """Local durable proof committed together with the initial owner password."""
    id = models.UUIDField(primary_key=True, editable=False)
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name="owner_activation_receipts")
    tenant_id = models.UUIDField()
    owner_id = models.UUIDField()
    accepted_at = models.DateTimeField(default=timezone.now, editable=False)
    central_acknowledged_at = models.DateTimeField(null=True, blank=True)


class OwnershipTransferReceipt(models.Model):
    """Local handover history and recoverable directory acknowledgement."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name="ownership_transfers")
    tenant_id = models.UUIDField()
    previous_owner_id = models.UUIDField()
    owner_id = models.UUIDField()
    reason = models.CharField(max_length=500)
    accepted_at = models.DateTimeField(default=timezone.now, editable=False)
    central_acknowledged_at = models.DateTimeField(null=True, blank=True)


class SupportAccess(models.Model):
    """Local technical identity for one support visit; never a company owner."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    central_session_id = models.UUIDField(unique=True)
    tenant_id = models.UUIDField()
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name="support_visits")
    user = models.OneToOneField(dj_settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="support_access")
    actor_id = models.UUIDField()
    actor_username = models.CharField(max_length=30)
    reason = models.CharField(max_length=500)
    expires_at = models.DateTimeField()
    app_session_id = models.UUIDField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
