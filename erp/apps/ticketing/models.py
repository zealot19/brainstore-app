"""Billetterie : clients fidèles, mouvements de points, billets, verrous de siège."""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

ID_TYPES = [("CNI", "CNI"), ("PASSPORT", "Passeport"), ("RESIDENCE", "Carte de séjour"), ("CNI_RECEIPT", "Récépissé CNI"),
            ("STUDENT", "Carte d'élève"), ("CHILD", "Enfant"), ("LOSS_CERT", "Certificat de perte"), ("NONE", "Aucune pièce")]
PAYMENT_MODES = [("CASH", "Espèces"), ("MOMO", "Mobile Money"), ("TRANSFER", "Virement"), ("GIFT", "Gratuit")]


class Customer(BaseModel):
    code = models.CharField("Code", max_length=20, blank=True)
    name = models.CharField("Nom", max_length=160)
    phone = models.CharField("Téléphone", max_length=20)
    title = models.CharField("Civilité", max_length=3, choices=[("MR", "Monsieur"), ("MRS", "Madame")], default="MR")
    id_type = models.CharField("Type de pièce", max_length=12, choices=ID_TYPES, default="CNI")
    id_number = models.CharField("N° pièce", max_length=40, blank=True)
    birth_date = models.DateField("Date de naissance", null=True, blank=True)
    email = models.EmailField("E-mail", blank=True)
    points = models.IntegerField("Points", default=0, editable=False)
    last_gift_on = models.DateField("Dernier cadeau", null=True, blank=True, editable=False)
    sms_opt_out = models.BooleanField("Refuse les SMS promotionnels", default=False)

    class Meta:
        ordering = ["name"]
        constraints = [models.UniqueConstraint(fields=["company", "phone"], condition=models.Q(is_deleted=False),
                                               name="uniq_customer_phone")]

    def __str__(self):
        return self.name


class LoyaltyMove(models.Model):
    REASONS = [("TICKET", "Billet"), ("TICKET_CANCELLED", "Billet annulé"), ("GIFT", "Cadeau"), ("RESET", "Remise à zéro"),
               ("ADJUST", "Ajustement")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="moves")
    ticket = models.ForeignKey("ticketing.Ticket", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    points = models.IntegerField()
    reason = models.CharField(max_length=20, choices=REASONS)
    note = models.CharField(max_length=200, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]


class Ticket(BaseModel):
    def get_payment_mode_display(self):
        from apps.treasury.services import payment_choices
        return dict(payment_choices(self.company)).get(self.payment_mode, self.payment_mode)

    expires_at = models.DateTimeField("Valide jusqu'au", null=True, blank=True)
    fare_currency = models.CharField("Devise du tarif", max_length=3, default="XAF")
    fare_exchange_rate = models.DecimalField("Taux appliqué", max_digits=18, decimal_places=6, default=1)

    RESERVED, PAID, BOARDED, NO_SHOW, CANCELLED, REFUNDED = "RESERVED", "PAID", "BOARDED", "NO_SHOW", "CANCELLED", "REFUNDED"
    STATUS = [(RESERVED, "Réservé"), (PAID, "Payé"), (BOARDED, "Embarqué"), (NO_SHOW, "Non-partant"), (CANCELLED, "Annulé"),
              (REFUNDED, "Remboursé")]
    LIVE = (RESERVED, PAID, BOARDED, NO_SHOW)
    CANCEL_REASONS = ["Demande du voyageur", "Voyage annulé", "Erreur de saisie", "Double vente", "Libération automatique"]

    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    number = models.CharField("N° billet", max_length=30)
    trip = models.ForeignKey("trips.Trip", null=True, blank=True, on_delete=models.PROTECT, related_name="tickets",
                             verbose_name="Voyage")
    seat_number = models.PositiveSmallIntegerField("Siège", null=True, blank=True)
    customer = models.ForeignKey(Customer, null=True, blank=True, on_delete=models.SET_NULL, related_name="tickets")
    passenger_name = models.CharField("Voyageur", max_length=160)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    id_type = models.CharField("Type de pièce", max_length=12, choices=ID_TYPES, default="CNI")
    id_number = models.CharField("N° pièce", max_length=40, blank=True)
    route = models.ForeignKey("transport.Route", on_delete=models.PROTECT, related_name="+")
    from_station = models.ForeignKey("transport.Station", on_delete=models.PROTECT, related_name="+")
    to_station = models.ForeignKey("transport.Station", on_delete=models.PROTECT, related_name="+", verbose_name="Destination")
    fare_class = models.ForeignKey("transport.FareClass", on_delete=models.PROTECT, related_name="+", verbose_name="Catégorie")
    trip_type = models.CharField("Type", max_length=8, choices=[("ONE_WAY", "Aller simple"), ("RETURN", "Aller-retour")],
                                 default="ONE_WAY")
    is_return_leg = models.BooleanField(default=False)
    return_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="return_leg")
    fare = models.ForeignKey("transport.Fare", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    fare_amount = models.PositiveIntegerField(default=0)
    transit_fee = models.PositiveIntegerField(default=0)
    amount = models.PositiveIntegerField("Montant", default=0)
    vat_rate = models.DecimalField(max_digits=6, decimal_places=3, default=0)
    paid_amount = models.PositiveIntegerField("Payé", default=0)
    refunded_amount = models.PositiveIntegerField(default=0)
    penalty_amount = models.PositiveIntegerField(default=0)
    change_fees = models.PositiveIntegerField("Frais de changement", default=0)  # encaissés, non remboursables
    payment_mode = models.CharField("Mode", max_length=20, default="CASH")
    payment_ref = models.CharField(max_length=60, blank=True)
    treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                 verbose_name="Caisse")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=PAID)
    is_late = models.BooleanField(default=False)
    cancellation_reason = models.CharField(max_length=60, blank=True)
    points = models.PositiveSmallIntegerField(default=0)
    sold_at = models.DateTimeField(default=timezone.now)
    observation = models.TextField("Observation", blank=True)

    class Meta:
        ordering = ["-sold_at"]
        constraints = [
            models.UniqueConstraint(fields=["trip", "seat_number"], condition=models.Q(
                status__in=["RESERVED", "PAID", "BOARDED", "NO_SHOW"], is_deleted=False, trip__isnull=False),
                name="uniq_live_seat"),
            models.UniqueConstraint(fields=["company", "number"], name="uniq_ticket_number"),
        ]
        indexes = [models.Index(fields=["trip", "status"]), models.Index(fields=["phone"])]

    def __str__(self):
        return self.number

    @property
    def balance_due(self):
        return max(0, self.amount - self.paid_amount)

    @property
    def is_open_return(self):
        return self.is_return_leg and self.trip_id is None


class SeatHold(models.Model):
    """Verrou de siège pendant la vente (2 minutes, renouvelé par le guichet)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip = models.ForeignKey("trips.Trip", on_delete=models.CASCADE, related_name="holds")
    seat_number = models.PositiveSmallIntegerField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="+")
    expires_at = models.DateTimeField()

    class Meta:
        constraints = [models.UniqueConstraint(fields=["trip", "seat_number"], name="uniq_seat_hold")]
