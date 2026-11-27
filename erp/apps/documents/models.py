"""Gabarits d'impression de tous les modules (en-têtes, pieds, tickets, bulletins…)."""
import uuid

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel


class DocumentTemplate(BaseModel):
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    module_code = models.CharField("Module", max_length=20)
    doc_type = models.CharField("Type de document", max_length=30)
    label = models.CharField("Libellé", max_length=120)
    copied_from = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                    verbose_name="Créer à partir de")
    header_template = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="En-tête de page")
    footer_template = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="Pied de page")
    params = models.TextField("Paramètres", blank=True, default="orientation=portrait;marges=10",
                              help_text="clé=valeur;… — orientation (portrait/paysage), marges (mm), police, copies, papier")
    width_px = models.PositiveIntegerField("Largeur (px)", default=750, validators=[MinValueValidator(1)])
    height_px = models.PositiveIntegerField("Longueur (px)", default=1060, validators=[MinValueValidator(1)])
    source = models.TextField("Source", blank=True)
    current_version = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    users = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="+",
                                   verbose_name="Utilisateurs autorisés (vide = tous)")

    class Meta:
        verbose_name = "Modèle de document"
        ordering = ["module_code", "doc_type", "label"]

    def __str__(self):
        return self.label

    @property
    def params_dict(self):
        out = {}
        for part in (self.params or "").split(";"):
            if "=" in part:
                k, v = part.split("=", 1)
                out[k.strip()] = v.strip()
        return out


class DocumentTemplateVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    template = models.ForeignKey(DocumentTemplate, on_delete=models.CASCADE, related_name="versions")
    version = models.PositiveIntegerField()
    source = models.TextField(blank=True)
    params = models.TextField(blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-version"]
        constraints = [models.UniqueConstraint(fields=["template", "version"], name="uniq_template_version")]
