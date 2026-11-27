"""Communication : compte SMS (crédit, fournisseur), recharges, modèles, listes,
campagnes et messages."""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.crypto import decrypt, encrypt
from apps.core.models_base import BaseModel

EVENTS = [("NONE", "Désactivé"), ("NEW_TICKET", "Nouvelle réservation"), ("NEW_BAGGAGE", "Nouveau bagage"),
          ("NEW_PARCEL", "Nouveau colis"), ("PARCEL_RECEIVED", "Colis reçu"), ("TRIP_LATE", "Retard voyage"),
          ("TRIP_CANCELLED", "Annulation voyage")]
VARIABLES = ["client", "ticket", "destination", "date", "heure", "siege", "voyage", "destinataire", "agence", "minutes"]


class SmsAccount(models.Model):
    PROVIDERS = [("NONE", "Aucun (messages conservés en file)"), ("HTTP", "Passerelle HTTP (agrégateur)")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.OneToOneField("core.Company", on_delete=models.CASCADE, related_name="sms_account")
    provider = models.CharField("Fournisseur", max_length=8, choices=PROVIDERS, default="NONE")
    endpoint = models.URLField("Adresse de la passerelle", blank=True)
    api_token_enc = models.BinaryField(null=True, blank=True, editable=False)
    sender_id = models.CharField("Expéditeur", max_length=11, blank=True)
    balance = models.IntegerField("Crédit", default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def set_token(self, raw):
        self.api_token_enc = encrypt(raw)

    def get_token(self):
        return decrypt(self.api_token_enc)


class SmsTopup(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    account = models.ForeignKey(SmsAccount, on_delete=models.CASCADE, related_name="topups")
    at = models.DateTimeField(default=timezone.now)
    balance_before = models.IntegerField()
    quantity = models.IntegerField()
    balance_after = models.IntegerField()
    amount_paid = models.PositiveIntegerField(default=0)
    reference = models.CharField(max_length=60, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]


class SmsTemplate(BaseModel):
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    auto_event = models.CharField("Déclencheur", max_length=16, choices=EVENTS, default="NONE")
    body = models.TextField("Message", help_text="Variables : " + " ".join("{" + v + "}" for v in VARIABLES))
    status = models.CharField("Statut", max_length=8, choices=[("ACTIVE", "Actif"), ("INACTIVE", "Inactif")], default="ACTIVE")

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_smstemplate_code")]

    def __str__(self):
        return self.label


class SmsList(BaseModel):
    TYPES = [("CREW", "Personnels"), ("CUSTOMERS", "Clients"), ("TICKETS", "Réservations"), ("SENDERS", "Expéditeurs"),
             ("RECIPIENTS", "Destinataires"), ("MANUAL", "Manuelle")]
    PERIODS = [("NONE", "Aucune"), ("CREATED", "Date de création"), ("DEPARTURE", "Date de départ"), ("ARRIVAL", "Date d'arrivée")]
    type = models.CharField("Type", max_length=10, choices=TYPES, default="MANUAL")
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    period_field = models.CharField("Période", max_length=10, choices=PERIODS, default="NONE")
    date_from = models.DateField("Début", null=True, blank=True)
    date_to = models.DateField("Fin", null=True, blank=True)
    min_points = models.PositiveIntegerField("Points minimum (clients)", default=0)
    contacts_text = models.TextField("Contacts (manuelle)", blank=True, help_text="Un contact par ligne : Nom ; téléphone")
    status = models.CharField("Statut", max_length=8, choices=[("ACTIVE", "Actif"), ("INACTIVE", "Inactif")], default="ACTIVE")

    class Meta:
        ordering = ["code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_smslist_code")]

    def __str__(self):
        return self.label


class SmsCampaign(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    sms_list = models.ForeignKey(SmsList, null=True, blank=True, on_delete=models.SET_NULL, related_name="campaigns")
    name = models.CharField(max_length=160)
    body = models.TextField()
    total = models.PositiveIntegerField(default=0)
    sent = models.PositiveIntegerField(default=0)
    failed = models.PositiveIntegerField(default=0)
    segments = models.PositiveSmallIntegerField(default=1)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)


class SmsMessage(models.Model):
    QUEUED, SENT, FAILED = "QUEUED", "SENT", "FAILED"
    STATUS = [(QUEUED, "En file"), (SENT, "Envoyé"), (FAILED, "Échec")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    campaign = models.ForeignKey(SmsCampaign, null=True, blank=True, on_delete=models.SET_NULL, related_name="messages")
    to_phone = models.CharField("Téléphone", max_length=20)
    to_name = models.CharField("Destinataire", max_length=160, blank=True)
    body = models.TextField("Message")
    segments = models.PositiveSmallIntegerField("SMS", default=1)
    auto_event = models.CharField(max_length=16, default="NONE")
    source_ref = models.CharField(max_length=60, blank=True)
    status = models.CharField("Statut", max_length=8, choices=STATUS, default=QUEUED)
    provider_message_id = models.CharField(max_length=80, blank=True)
    error = models.CharField(max_length=255, blank=True)
    queued_at = models.DateTimeField(default=timezone.now)
    sent_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        ordering = ["-queued_at"]

    @property
    def is_auto(self):
        return self.auto_event != "NONE"
