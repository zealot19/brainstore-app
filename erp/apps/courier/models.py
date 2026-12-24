"""Bagages en soute et colis (messagerie) avec leur suivi."""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel
from apps.ticketing.models import ID_TYPES

PAYMENT_MODES = [("CASH", "Espèces"), ("MOMO", "Mobile Money"), ("TRANSFER", "Virement"), ("GIFT", "Gratuit")]


class Baggage(BaseModel):
    REGISTERED, LOADED, ARRIVED, WITHDRAWN, CANCELLED = "REGISTERED", "LOADED", "ARRIVED", "WITHDRAWN", "CANCELLED"
    STATUS = [(REGISTERED, "Enregistré"), (LOADED, "Chargé"), (ARRIVED, "Arrivé"), (WITHDRAWN, "Retiré"), (CANCELLED, "Annulé")]
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    number = models.CharField("N° ticket", max_length=30)
    trip = models.ForeignKey("trips.Trip", on_delete=models.PROTECT, related_name="baggage", verbose_name="Voyage")
    ticket = models.ForeignKey("ticketing.Ticket", null=True, blank=True, on_delete=models.SET_NULL, related_name="baggage",
                               verbose_name="Billet du voyageur")
    owner_name = models.CharField("Voyageur", max_length=160)
    phone = models.CharField("Téléphone", max_length=20)
    type = models.ForeignKey("transport.ParcelType", on_delete=models.PROTECT, related_name="+", verbose_name="Type")
    volume_m3 = models.DecimalField('Volume (m³)', max_digits=12, decimal_places=3, null=True, blank=True)
    count = models.PositiveSmallIntegerField("Nombre", default=1)
    weight_kg = models.DecimalField("Poids (kg)", max_digits=9, decimal_places=3, null=True, blank=True)
    declared_value = models.PositiveIntegerField("Valeur déclarée", default=0)
    price = models.PositiveIntegerField("Montant", default=0)
    description = models.CharField("Description", max_length=200, blank=True)
    payment_mode = models.CharField("Mode", max_length=10, default="CASH")
    treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                 verbose_name="Caisse")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=REGISTERED)
    withdrawn_at = models.DateTimeField(null=True, blank=True)
    withdrawn_by_id_number = models.CharField(max_length=40, blank=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["company", "number"], name="uniq_baggage_number")]

    def get_payment_mode_display(self):
        from apps.treasury.services import payment_choices
        return dict(payment_choices(self.company, include_arrival=True)).get(self.payment_mode, self.payment_mode)

    def __str__(self):
        return self.number


class Parcel(BaseModel):
    REGISTERED, SHIPPED, RECEIVED, DELIVERED = "REGISTERED", "SHIPPED", "RECEIVED", "DELIVERED"
    CANCELLED, LOST, DAMAGED = "CANCELLED", "LOST", "DAMAGED"
    STATUS = [(REGISTERED, "Enregistré"), (SHIPPED, "Expédié"), (RECEIVED, "Reçu"), (DELIVERED, "Livré"),
              (CANCELLED, "Annulé"), (LOST, "Perdu"), (DAMAGED, "Endommagé")]
    MODES = PAYMENT_MODES + [("ON_ARRIVAL", "Payé à l'arrivée")]
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    number = models.CharField("N° colis", max_length=30)
    route = models.ForeignKey("transport.Route", on_delete=models.PROTECT, related_name="+", verbose_name="Trajet")
    to_station = models.ForeignKey("transport.Station", on_delete=models.PROTECT, related_name="+", verbose_name="Destination")
    type = models.ForeignKey("transport.ParcelType", on_delete=models.PROTECT, related_name="+", verbose_name="Type")
    nature = models.ForeignKey("transport.ParcelNature", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Nature")
    sender_name = models.CharField("Expéditeur", max_length=160)
    sender_phone = models.CharField("Téléphone expéditeur", max_length=20)
    sender_id_type = models.CharField("Type de pièce de l’expéditeur", max_length=12, choices=ID_TYPES, blank=True, default="")
    sender_id_number = models.CharField("Pièce de l'expéditeur", max_length=40, blank=True)
    recipient_name = models.CharField("Destinataire", max_length=160)
    recipient_phone = models.CharField("Téléphone destinataire", max_length=20)
    recipient_id_number = models.CharField("CNI du destinataire", max_length=40, blank=True)
    volume_m3 = models.DecimalField('Volume (m³)', max_digits=12, decimal_places=3, null=True, blank=True)
    count = models.PositiveSmallIntegerField("Nombre", default=1)
    declared_value = models.PositiveIntegerField("Valeur déclarée", default=0)
    weight = models.DecimalField("Poids", max_digits=9, decimal_places=3, default=1)
    weight_unit = models.CharField("Unité", max_length=2, choices=[("kg", "kg"), ("g", "g")], default="kg")
    weight_kg = models.DecimalField(max_digits=9, decimal_places=3, default=1, editable=False)
    description = models.CharField("Description", max_length=200)
    content = models.CharField("Contenu", max_length=200, blank=True)
    price = models.PositiveIntegerField("Montant", default=0)
    payment_mode = models.CharField("Mode", max_length=10, default="CASH")
    treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                 verbose_name="Caisse")
    trip = models.ForeignKey("trips.Trip", null=True, blank=True, on_delete=models.SET_NULL, related_name="parcels",
                             verbose_name="Voyage")
    delivered_count = models.PositiveSmallIntegerField(default=0)
    received_count = models.PositiveSmallIntegerField(default=0)
    lost_count = models.PositiveSmallIntegerField(default=0)
    damaged_count = models.PositiveSmallIntegerField(default=0)
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=REGISTERED)
    received_at = models.DateTimeField(null=True, blank=True)
    delivered_at = models.DateTimeField(null=True, blank=True)
    delivered_to_name = models.CharField(max_length=160, blank=True)
    delivered_to_id_number = models.CharField(max_length=40, blank=True)
    home_delivery_address = models.CharField(max_length=200, blank=True)
    home_delivery_fee = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.UniqueConstraint(fields=["company", "number"], name="uniq_parcel_number")]

    def get_payment_mode_display(self):
        from apps.treasury.services import payment_choices
        return dict(payment_choices(self.company, include_arrival=True)).get(self.payment_mode, self.payment_mode)

    def __str__(self):
        return self.number

    @property
    def expected_pieces(self):
        """Pieces still expected at the destination."""
        return max(0, self.count - self.received_count - self.lost_count - self.damaged_count)


class ParcelEvent(models.Model):
    KINDS = [("REGISTERED", "Enregistré"), ("SHIPPED", "Expédié"), ("UNLOADED", "Déchargé"), ("TRANSFERRED", "Transbordé"),
             ("RECEIVED", "Reçu"), ("DELIVERED", "Livré"), ("CANCELLED", "Annulé"), ("INCIDENT", "Incident")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    parcel = models.ForeignKey(Parcel, on_delete=models.CASCADE, related_name="events")
    kind = models.CharField(max_length=12, choices=KINDS)
    trip = models.ForeignKey("trips.Trip", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    note = models.CharField(max_length=200, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["at"]


class ParcelHandover(models.Model):
    RECIPIENT, MANDATED = 'RECIPIENT', 'MANDATED'
    COLLECTORS = [(RECIPIENT, 'Destinataire'), (MANDATED, 'Mandataire')]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    parcel = models.ForeignKey(Parcel, on_delete=models.PROTECT, related_name='handovers')
    quantity = models.PositiveSmallIntegerField()
    collector = models.CharField('Retiré par', max_length=10, choices=COLLECTORS, default=RECIPIENT)
    recipient_name = models.CharField(max_length=160)
    phone = models.CharField('Téléphone', max_length=20, blank=True)
    id_type = models.CharField('Type de pièce', max_length=12, blank=True, default='')
    id_number = models.CharField(max_length=40)
    relationship = models.CharField('Lien avec le destinataire', max_length=80, blank=True)
    home_address = models.CharField(max_length=200, blank=True)
    home_fee = models.PositiveIntegerField(default=0)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['at']
