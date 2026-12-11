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


class PrintSettings(models.Model):
    """Company document appearance; physical printer assignments remain on each workstation."""
    company = models.OneToOneField('core.Company', on_delete=models.CASCADE)
    display_name = models.CharField('Nom affiché', max_length=160, blank=True)
    slogan = models.CharField('Slogan', max_length=200, blank=True)
    phone = models.CharField('Téléphones', max_length=120, blank=True)
    email = models.EmailField('Email', blank=True)
    address = models.TextField('Adresse / siège', blank=True)
    niu = models.CharField('NIU', max_length=40, blank=True)
    rccm = models.CharField('RCCM', max_length=80, blank=True)
    logo = models.ImageField('Logo', upload_to='documents/print/', blank=True)
    watermark = models.ImageField('Filigrane', upload_to='documents/print/', blank=True)
    ink_color = models.CharField('Encre', max_length=7, default='#1a1a1a')
    accent_color = models.CharField('Accent', max_length=7, default='#e6a817')
    band_color = models.CharField('Bande', max_length=7, default='#111111')
    ticket_width_mm = models.DecimalField('Largeur billet (mm)', max_digits=6, decimal_places=2, default=203)
    ticket_height_mm = models.DecimalField('Hauteur billet (mm)', max_digits=6, decimal_places=2, default=82.55)
    ticket_reverse = models.BooleanField('Verso', default=False)
    detachable_stub = models.BooleanField('Talon détachable', default=False)
    show_watermark = models.BooleanField('Filigrane', default=True)
    show_qr = models.BooleanField('QR code', default=True)
    front_note = models.TextField('Note du billet', blank=True)
    terms = models.TextField('Conditions (verso)', blank=True)
    agencies = models.JSONField('Agences', default=list, blank=True)
    trip_signatures = models.JSONField('Signatures voyages', default=list, blank=True)
    courier_signatures = models.JSONField('Signatures colis / bagages', default=list, blank=True)
    footer_text = models.TextField('Pied de page', blank=True)
    show_generated_at = models.BooleanField('Afficher la date de génération', default=True)
    show_page_numbers = models.BooleanField('Afficher les numéros de page', default=False)
    parcel_terms = models.TextField('Conditions du reçu colis', blank=True)
    baggage_note = models.TextField('Note du ticket bagage', blank=True)
    paper_sizes = models.JSONField('Formats papier', default=dict, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
