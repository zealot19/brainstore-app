"""Modules installés, licences, mises à jour, sauvegardes et maintenance."""
import uuid
import hashlib

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel
from apps.core.module_names import module_label

BACKUP_FREQ = [("NEVER", "Jamais"), ("15MIN", "Toutes les 15 minutes"), ("DAILY", "Chaque jour"), ("1W", "Après 1 semaine"), ("2W", "Après 2 semaines"),
               ("3W", "Après 3 semaines"), ("1M", "Après 1 mois"), ("2M", "Après 2 mois")]
FREQ_DAYS = {"NEVER": None, "15MIN": 1 / 96, "DAILY": 1, "1W": 7, "2W": 14, "3W": 21, "1M": 30, "2M": 60}


class InstalledModule(BaseModel):
    ACTIVE, READ_ONLY, MAINTENANCE, UNINSTALLED = "ACTIVE", "READ_ONLY", "MAINTENANCE", "UNINSTALLED"
    STATUS = [(ACTIVE, "Actif"), (READ_ONLY, "Lecture seule"), (MAINTENANCE, "Maintenance"),
              (UNINSTALLED, "Désinstallé")]

    code = models.CharField("Code", max_length=20)
    name = models.CharField("Nom", max_length=60)
    semver = models.CharField("Version", max_length=20)
    installed_at = models.DateTimeField("Installé le", default=timezone.now)
    upgraded_at = models.DateTimeField("Mis à jour le", null=True, blank=True)
    status = models.CharField("Statut", max_length=12, choices=STATUS, default=ACTIVE)
    is_system = models.BooleanField(default=False)
    licence_key_enc = models.BinaryField(null=True, blank=True, editable=False)
    licence_expires_on = models.DateField("Licence", null=True, blank=True)
    licence_max_users = models.PositiveIntegerField(null=True, blank=True)
    licence_max_branches = models.PositiveIntegerField(null=True, blank=True)
    backup_data_every = models.CharField("Sauvegarder les données", max_length=10, choices=BACKUP_FREQ, default="1W")
    backup_files_every = models.CharField("Sauvegarder les fichiers", max_length=10, choices=BACKUP_FREQ, default="1M")
    quota_max_mb = models.PositiveIntegerField("Quota max", default=500, validators=[MinValueValidator(1)])
    quota_alert_mb = models.PositiveIntegerField("Quota d'alerte", default=450, validators=[MinValueValidator(1)])
    storage_used_bytes = models.BigIntegerField(default=0)
    manifest = models.JSONField(default=dict, blank=True)

    class Meta:
        verbose_name = "Module"
        ordering = ["installed_at", "code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], name="uniq_installed_module")]

    def __str__(self):
        return self.display_name

    @property
    def display_name(self):
        return module_label(self.code, self.name)

    @property
    def licence_days(self):
        if not self.licence_expires_on:
            return None
        return (self.licence_expires_on - timezone.localdate()).days

    @property
    def licence_pct(self):
        d = self.licence_days
        if d is None:
            return 100
        return max(4, min(100, round(d / 3650 * 100)))

    @property
    def short(self):
        return self.display_name[:2]


class ModuleUpdateJob(models.Model):
    RUNNING, DONE, FAILED = "RUNNING", "DONE", "FAILED"
    STEPS = ["Vérification de la signature", "Sauvegarde automatique avant mise à jour", "Copie des fichiers",
             "Migrations de la base de données", "Mise à jour du catalogue des fonctions et privilèges",
             "Nettoyage du cache"]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    module_code = models.CharField(max_length=20, blank=True)
    package_name = models.CharField(max_length=200, blank=True)
    from_version = models.CharField(max_length=20, blank=True)
    to_version = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=10, default=RUNNING)
    step_label = models.CharField(max_length=120, blank=True)
    progress = models.PositiveSmallIntegerField(default=0)
    pre_backup = models.ForeignKey("plateforme.Backup", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    log = models.JSONField(default=list, blank=True)
    error = models.TextField(blank=True)
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")

    class Meta:
        ordering = ["-started_at"]


class Backup(models.Model):
    """Point de restauration d'un module (propre au site : jamais synchronisé)."""
    DATA, FILES = "DATA", "FILES"
    KINDS = [(DATA, "Données"), (FILES, "Fichiers")]
    ORIGINS = [("MANUAL", "Manuelle"), ("SCHEDULED", "Automatique"), ("PRE_UPDATE", "Avant mise à jour"),
               ("PRE_RESTORE", "Avant restauration"), ("IMPORTED", "Importée")]
    RUNNING, DONE, FAILED = "RUNNING", "DONE", "FAILED"
    STATUS = [(RUNNING, "En cours"), (DONE, "Terminée"), (FAILED, "Échouée")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    module_code = models.CharField("Module", max_length=20)
    kind = models.CharField("Type", max_length=6, choices=KINDS, default=DATA)
    module_version = models.CharField("Version", max_length=20, blank=True)
    size_bytes = models.BigIntegerField("Taille", default=0)
    origin = models.CharField("Origine", max_length=14, choices=ORIGINS, default="MANUAL")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=RUNNING)
    file_path = models.CharField(max_length=255, blank=True)
    file_name = models.CharField(max_length=200, blank=True)
    checksum_sha256 = models.CharField(max_length=64, blank=True)
    encryption_key_id = models.CharField(max_length=40, blank=True)
    rows = models.PositiveIntegerField(default=0)
    started_at = models.DateTimeField("Date", default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    error = models.TextField(blank=True)
    restored_at = models.DateTimeField(null=True, blank=True)
    restored_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                    related_name="+")
    legal_hold = models.BooleanField(default=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                   related_name="+")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sauvegarde"
        ordering = ["-started_at"]

    def __str__(self):
        return f"{self.module_code} · {self.get_kind_display()} · {timezone.localtime(self.started_at):%d/%m/%Y %H:%M}"

    @property
    def size_mb(self):
        return round(self.size_bytes / 1048576, 1)

    @property
    def status_ui(self):
        """Statut affiché (« Restaurée » quand restored_at est renseigné)."""
        return "RESTORED" if self.restored_at and self.status == self.DONE else self.status


class MaintenanceRun(models.Model):
    KINDS = [("CACHE", "Vider le cache"), ("LOGS", "Vider les logs"), ("DRAFTS", "Vider les brouillons")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    kind = models.CharField(max_length=10, choices=KINDS)
    freed_bytes = models.BigIntegerField(default=0)
    items = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-at"]


class BackgroundJob(models.Model):
    """Durable, at-least-once work; only explicit handlers may consume payloads."""
    QUEUED, RUNNING, SUCCEEDED, FAILED = 'QUEUED', 'RUNNING', 'SUCCEEDED', 'FAILED'
    STATUS = [(QUEUED, 'En attente'), (RUNNING, 'En cours'), (SUCCEEDED, 'Terminée'), (FAILED, 'Échouée')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey('core.Company', on_delete=models.CASCADE, related_name='+')
    task_kind = models.CharField(max_length=20, choices=[('BACKUP', 'Sauvegarde')])
    payload = models.JSONField(default=dict)
    dedupe_key = models.CharField(max_length=120)
    status = models.CharField(max_length=10, choices=STATUS, default=QUEUED)
    attempts = models.PositiveIntegerField(default=0)
    max_attempts = models.PositiveIntegerField(default=3, validators=[MinValueValidator(1)])
    next_attempt_at = models.DateTimeField(default=timezone.now)
    lock_token = models.UUIDField(null=True, editable=False)
    lease_expires_at = models.DateTimeField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    started_at = models.DateTimeField(null=True)
    finished_at = models.DateTimeField(null=True)
    updated_at = models.DateTimeField(default=timezone.now)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name='+')
    result = models.JSONField(default=dict)
    last_error = models.CharField(max_length=60, blank=True)
    history = models.JSONField(default=list)

    class Meta:
        ordering = ['-created_at']
        indexes = [models.Index(fields=['status', 'next_attempt_at'], name='background_job_due')]
        constraints = [
            models.UniqueConstraint(fields=['company', 'dedupe_key'], condition=models.Q(status__in=['QUEUED', 'RUNNING']), name='unique_active_background_job'),
            models.CheckConstraint(condition=models.Q(max_attempts__gte=1), name='background_job_positive_attempts'),
        ]


class PlatformOperatorGrant(models.Model):
    """Explicit instance-local authority; never registered for tenant synchronization."""
    user = models.OneToOneField(settings.AUTH_USER_MODEL, primary_key=True, on_delete=models.CASCADE,
                               related_name="platform_operator_grant")
    granted_at = models.DateTimeField(default=timezone.now)
    credential_fingerprint = models.CharField(max_length=64, blank=True, default="", editable=False)

    @staticmethod
    def fingerprint(user):
        material = f"{user.pk}:{user.company_id}:{user.username}:{user.work_email}:{user.password}"
        return hashlib.sha256(material.encode()).hexdigest()

    @classmethod
    def bind_credentials(cls, user):
        return cls.objects.update_or_create(user=user, defaults={"credential_fingerprint": cls.fingerprint(user)})


class CommercialPackage(models.Model):
    """Commercial catalogue only. Signed module licences remain access authority."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField("Code", max_length=20, unique=True)
    name = models.CharField("Nom", max_length=100)
    currency_code = models.CharField("Devise", max_length=3, default="XAF")
    price_monthly = models.DecimalField("Prix mensuel", max_digits=14, decimal_places=2, default=0,
                                        validators=[MinValueValidator(0)])
    price_yearly = models.DecimalField("Prix annuel", max_digits=14, decimal_places=2, default=0,
                                       validators=[MinValueValidator(0)])
    max_users = models.PositiveIntegerField("Utilisateurs prévus au contrat", default=5, validators=[MinValueValidator(1)])
    max_agencies = models.PositiveIntegerField("Agences prévues au contrat", default=1, validators=[MinValueValidator(1)])
    has_api_access = models.BooleanField("Accès API prévu au contrat", default=False)
    is_active = models.BooleanField("Offre disponible", default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["code"]
        constraints = [
            models.CheckConstraint(condition=models.Q(price_monthly__gte=0, price_yearly__gte=0), name="commercial_package_nonnegative_prices"),
            models.CheckConstraint(condition=models.Q(max_users__gte=1, max_agencies__gte=1), name="commercial_package_positive_limits"),
        ]

    def __str__(self):
        return self.name


class InstitutionCommercialProfile(models.Model):
    company = models.OneToOneField("core.Company", primary_key=True, on_delete=models.CASCADE,
                                   related_name="commercial_profile")
    package = models.ForeignKey(CommercialPackage, null=True, blank=True, on_delete=models.PROTECT,
                                related_name="institutions", verbose_name="Offre commerciale")
    updated_at = models.DateTimeField(auto_now=True)


def strictest_licence_limit(company, field):
    """(limit, module) of the tightest user/agency cap among the company's installed licences, or (None, None).

    Every licensed module must stay within its own cap, so the company-wide
    count is bounded by the smallest one.
    """
    rows = (InstalledModule.objects.filter(company=company, **{f"{field}__gt": 0})
            .exclude(status=InstalledModule.UNINSTALLED).order_by(field))
    first = rows.first()
    return (getattr(first, field), first) if first else (None, None)
