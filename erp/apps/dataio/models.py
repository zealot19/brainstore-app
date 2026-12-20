"""Routines de reprise de données : correspondance colonnes de fichier → champs."""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel


class ImportRoutine(BaseModel):
    module_code = models.CharField("Module", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    main_table = models.CharField("Table principale", max_length=60)
    parent_tables = models.CharField("Tables parents", max_length=200, blank=True,
                                     help_text="Séparées par des virgules ; résolution des clés par code naturel")
    child_tables = models.CharField("Tables enfants", max_length=200, blank=True)
    headers = models.TextField("En-têtes du fichier (ordre des colonnes)")
    defaults = models.TextField("Valeurs par défaut (table.champ=valeur,…)", blank=True,
                                help_text="Constantes, now(), current_user, current_branch")
    last_run_at = models.DateTimeField("Dernière exécution", null=True, blank=True)

    class Meta:
        verbose_name = "Routine d'import"
        ordering = ["module_code", "label"]

    def __str__(self):
        return self.label

    @property
    def header_list(self):
        return [h.strip() for h in (self.headers or "").replace(";", ",").split(",") if h.strip()]


class ImportRoutineField(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    routine = models.ForeignKey(ImportRoutine, on_delete=models.CASCADE, related_name="fields")
    position = models.PositiveSmallIntegerField(default=0)
    source_column = models.CharField("Colonne", max_length=60)
    target_field = models.CharField("Champ cible", max_length=120)
    transform = models.CharField("Transformation", max_length=80, blank=True,
                                 help_text="date:DD/MM/YYYY · upper · map:M=MASCULIN,F=FEMININ · lookup:table.champ")
    is_ignored = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["position"]


def job_file_path(instance, filename):
    return f"imports/{instance.routine.company_id}/{instance.pk}/{filename}"


class ImportJob(models.Model):
    UPLOADED, VALIDATED, RUNNING, DONE, FAILED, CANCELLED = "UPLOADED", "VALIDATED", "RUNNING", "DONE", "FAILED", "CANCELLED"
    STATUS = [(UPLOADED, "Déposé"), (VALIDATED, "Contrôlé"), (RUNNING, "En cours"), (DONE, "Terminé"),
              (FAILED, "Échoué"), (CANCELLED, "Annulé")]
    VALID_ONLY, ALL_OR_NOTHING = "VALID_ONLY", "ALL_OR_NOTHING"
    MODES = [(VALID_ONLY, "Importer les lignes valides seulement"), (ALL_OR_NOTHING, "Tout ou rien (annuler si une erreur)")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    routine = models.ForeignKey(ImportRoutine, on_delete=models.CASCADE, related_name="jobs")
    file = models.FileField(upload_to=job_file_path, max_length=255)
    file_name = models.CharField(max_length=200)
    mode = models.CharField(max_length=16, choices=MODES, default=VALID_ONLY)
    status = models.CharField(max_length=12, choices=STATUS, default=UPLOADED)
    rows_total = models.PositiveIntegerField(default=0)
    rows_ok = models.PositiveIntegerField(default=0)
    rows_error = models.PositiveIntegerField(default=0)
    preview = models.JSONField(default=dict, blank=True)
    report = models.TextField(blank=True)
    pre_backup = models.ForeignKey("plateforme.Backup", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]


class ExportJob(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    routine = models.ForeignKey(ImportRoutine, on_delete=models.CASCADE, related_name="exports")
    filters = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=10, default="DONE")
    rows = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)


class PortabilityArchive(models.Model):
    """Encrypted inspection artifact; importing never activates operational records."""
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    company=models.ForeignKey('core.Company',on_delete=models.PROTECT,related_name='+')
    checksum=models.CharField(max_length=64)
    artifact_path=models.CharField(max_length=500,editable=False)
    size_bytes=models.PositiveBigIntegerField(default=0)
    manifest=models.JSONField(default=dict)
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='+')
    created_at=models.DateTimeField(default=timezone.now)

    class Meta:
        ordering=['-created_at']
        constraints=[models.UniqueConstraint(fields=['company','checksum'],name='uniq_portability_archive')]
