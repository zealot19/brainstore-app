"""Trésorerie : caisses et banques, sessions de vente (billetage), demandes
d'explication, journal unifié des opérations, registre des encaissements."""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

DENOMINATIONS = [("B10000", "Billet de 10 000", 10000), ("B5000", "Billet de 5 000", 5000), ("B2000", "Billet de 2 000", 2000),
                 ("B1000", "Billet de 1 000", 1000), ("B500", "Billet de 500", 500), ("P500", "Pièce de 500", 500),
                 ("P100", "Pièce de 100", 100), ("P50", "Pièce de 50", 50), ("P25", "Pièce de 25", 25)]
OTHER_VALUES = [("VOUCHER", "Bons de caisse"), ("FOREIGN", "Monnaie étrangère (contre-valeur)"),
                ("DIGITAL", "Monnaie électronique"), ("OTHER", "Autres valeurs")]


class Treasury(BaseModel):
    CASH, BANK, MOBILE_MONEY = "CASH", "BANK", "MOBILE_MONEY"
    KINDS = [(CASH, "Caisse"), (BANK, "Banque"), (MOBILE_MONEY, "Mobile Money")]
    NATURES = [("MAIN", "Principal"), ("COUNTER", "Guichet"), ("BRANCH", "Agence"), ("THIRD_PARTY", "Tiers"), ("DEPOSIT", "Dépôt")]
    kind = models.CharField("Type", max_length=12, choices=KINDS, default=CASH)
    nature = models.CharField("Nature", max_length=12, choices=NATURES, default="COUNTER")
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    code = models.CharField("Code", max_length=20)
    label = models.CharField("Désignation", max_length=120)
    gl_account = models.CharField("Compte", max_length=20, blank=True)
    journal = models.ForeignKey('accounting.Journal', verbose_name='Journal comptable', null=True, blank=True, on_delete=models.PROTECT, related_name='+')
    allow_negative_balance = models.BooleanField('Autoriser un solde négatif', default=False)
    min_balance = models.BigIntegerField("Solde minimum", default=0)
    partner = models.ForeignKey("fleet.Partner", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                verbose_name="Partenaire")
    rib = models.CharField("RIB", max_length=40, blank=True)
    merchant_number = models.CharField("N° marchand", max_length=40, blank=True)
    is_main = models.BooleanField("Principale", default=False)
    active = models.BooleanField("Active", default=True)
    managers = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name="managed_treasuries",
                                      verbose_name="Gestionnaires")
    # ── Mercantis : usages, coordonnées bancaires, solde d'ouverture, caisse fermée
    account_type = models.CharField("Type de compte", max_length=8, default="CURRENT",
                                    choices=[("CURRENT", "Courant"), ("SAVINGS", "Épargne")])
    currency = models.CharField("Devise", max_length=3, default="XAF")
    opening_balance = models.BigIntegerField("Solde d'ouverture", default=0)
    use_deposit = models.BooleanField("Dépôts", default=True)
    use_sale = models.BooleanField("Ventes", default=True)
    use_purchase = models.BooleanField("Achats", default=True)
    use_misc = models.BooleanField("Opérations diverses", default=True)
    bank_code = models.CharField("Code banque", max_length=5, blank=True)
    agency_code = models.CharField("Code agence", max_length=5, blank=True)
    account_number = models.CharField("N° de compte", max_length=11, blank=True)
    rib_key = models.CharField("Clé RIB", max_length=2, blank=True)
    swift = models.CharField("SWIFT", max_length=11, blank=True)
    iban = models.CharField("IBAN", max_length=34, blank=True)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    closed = models.BooleanField("Caisse fermée", default=False, editable=False)

    class Meta:
        ordering = ["kind", "code"]
        constraints = [models.UniqueConstraint(fields=["company", "code"], condition=models.Q(is_deleted=False),
                                               name="uniq_treasury_code")]

    def __str__(self):
        return f"{self.code} · {self.label}"


class CashSession(BaseModel):
    PLANNED = "PLANNED"
    OPEN, CLOSED, SETTLED = "OPEN", "CLOSED", "SETTLED"
    STATUS = [(PLANNED, "Planifiée"), (OPEN, "Ouverte"), (CLOSED, "Fermée"), (SETTLED, "Clôturée")]
    title = models.CharField("Titre", max_length=120, blank=True)
    scheduled_start = models.DateTimeField("Début prévu", null=True, blank=True)
    scheduled_end = models.DateTimeField("Fin prévue", null=True, blank=True)
    count_snapshot = models.JSONField(default=dict, blank=True)
    number = models.CharField("N° session", max_length=30)
    treasury = models.ForeignKey(Treasury, on_delete=models.PROTECT, related_name="sessions", verbose_name="Caisse")
    cashier = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="cash_sessions",
                                verbose_name="Caissier")
    opened_at = models.DateTimeField("Ouverture", default=timezone.now)
    opening_float = models.BigIntegerField("Fond", default=0)
    closed_at = models.DateTimeField("Fermeture", null=True, blank=True)
    settled_at = models.DateTimeField(null=True, blank=True)
    settled_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    total_tickets = models.BigIntegerField(default=0)
    total_baggage = models.BigIntegerField(default=0)
    total_parcels = models.BigIntegerField(default=0)
    total_expenses = models.BigIntegerField(default=0)
    total_receipts = models.BigIntegerField(default=0)
    total_non_cash = models.BigIntegerField(default=0)
    theoretical_balance = models.BigIntegerField("Théorique", default=0)
    counted_balance = models.BigIntegerField("Réel", default=0)
    gap = models.BigIntegerField("Écart", default=0)
    count_lines = models.JSONField(default=dict, blank=True)
    surplus_tolerance = models.BigIntegerField(default=0)
    shortage_tolerance = models.BigIntegerField(default=0)
    transfer_to = models.ForeignKey(Treasury, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    status = models.CharField("Statut", max_length=8, choices=STATUS, default=OPEN)
    observation = models.TextField("Observation", blank=True)
    reopen_count = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["-opened_at"]
        constraints = [
            models.UniqueConstraint(fields=["treasury"], condition=models.Q(status="OPEN"), name="uniq_open_session_desk"),
            models.UniqueConstraint(fields=["cashier"], condition=models.Q(status="OPEN"), name="uniq_open_session_cashier"),
        ]

    def __str__(self):
        return self.number


class ExplanationRequest(BaseModel):
    PENDING, ANSWERED, FILED = "PENDING", "ANSWERED", "FILED"
    number = models.CharField("N° demande", max_length=30)
    session = models.ForeignKey(CashSession, null=True, blank=True, on_delete=models.SET_NULL, related_name="explanations",
                                verbose_name="Session")
    treasury = models.ForeignKey(Treasury, on_delete=models.PROTECT, related_name="explanations", verbose_name="Caisse")
    requested_on = models.DateField("Date", default=timezone.localdate)
    due_hours = models.PositiveSmallIntegerField("Délai (h)", default=48)
    subject = models.CharField("Objet", max_length=200)
    body = models.TextField("Contenu", blank=True)
    answer = models.TextField("Réponse", blank=True)
    answered_on = models.DateTimeField(null=True, blank=True)
    addressed_to = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                                     verbose_name="Destinataire",
                                     related_name="explanation_requests")
    status = models.CharField("Statut", max_length=8, choices=[(PENDING, "En attente"), (ANSWERED, "Répondue"), (FILED, "Classée")],
                              default=PENDING)

    class Meta:
        ordering = ["-requested_on", "-created_at"]

    def __str__(self):
        return self.number


class Operation(BaseModel):
    EXPENSE, RECEIPT, TRANSFER = "EXPENSE", "RECEIPT", "TRANSFER"
    KINDS = [(EXPENSE, "Dépense"), (RECEIPT, "Recette"), (TRANSFER, "Transfert")]
    GROUPS = [("VEHICLE", "Véhicule"), ("BRANCH", "Agence"), ("COURIER", "Messagerie"), ("TRIP", "Voyage"),
              ("REFUND", "Remboursement"), ("TRANSFER", "Transfert"), ("PAYROLL", "Paie et personnel"),
              ("BUSINESS", "Gestion commerciale")]
    SOURCES = [("MANUAL", "Saisie"), ("ROAD_FEE_AUTO", "Frais de route automatiques"), ("REFUND", "Remboursement"),
               ("CASH_GAP", "Écart de caisse"), ("SESSION_TRANSFER", "Fermeture de caisse"), ("REVERSAL", "Contre-passation"),
               ("PAYROLL", "Paiement Talencia"), ("BUSINESS", "Mercantis"), ("MOBILE_MONEY", "Mobile Money vérifié")]
    DRAFT, VALIDATED, INVALIDATED = "DRAFT", "VALIDATED", "INVALIDATED"
    number = models.CharField("Pièce", max_length=20, blank=True)
    kind = models.CharField("Nature", max_length=8, choices=KINDS, default=EXPENSE)
    group = models.CharField("Groupe", max_length=8, choices=GROUPS, default="BRANCH")
    type = models.ForeignKey("transport.OperationType", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Opération")
    treasury = models.ForeignKey(Treasury, on_delete=models.PROTECT, related_name="operations", verbose_name="Trésorerie")
    counter_treasury = models.ForeignKey(Treasury, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                         verbose_name="Trésorerie (+)")
    vehicle = models.ForeignKey("fleet.Vehicle", null=True, blank=True, on_delete=models.SET_NULL, related_name="operations",
                                verbose_name="Véhicule")
    trip = models.ForeignKey("trips.Trip", null=True, blank=True, on_delete=models.SET_NULL, related_name="operations",
                             verbose_name="Voyage")
    partner = models.ForeignKey("fleet.Partner", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                verbose_name="Partenaire")
    session = models.ForeignKey(CashSession, null=True, blank=True, on_delete=models.SET_NULL, related_name="operations")
    date = models.DateField("Date", default=timezone.localdate)
    amount = models.BigIntegerField("Montant")
    label = models.CharField("Libellé", max_length=200, blank=True)
    detail = models.TextField("Détail", blank=True)
    source = models.CharField(max_length=16, choices=SOURCES, default="MANUAL")
    source_ref = models.CharField(max_length=60, blank=True)
    status = models.CharField("Statut", max_length=12, choices=[(DRAFT, "Brouillon"), (VALIDATED, "Validée"),
                                                                 (INVALIDATED, "Invalidée")], default=DRAFT)
    validated_at = models.DateTimeField(null=True, blank=True)
    validated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    invalidated_at = models.DateTimeField(null=True, blank=True)
    invalidation_reason = models.TextField(blank=True)
    reversal_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="reversal")

    class Meta:
        ordering = ["-date", "-created_at"]
        constraints=[models.UniqueConstraint(fields=['company','source_ref'],condition=models.Q(source='MOBILE_MONEY'),name='uniq_momo_operation_reference')]

    def __str__(self):
        return self.number or "Brouillon"


class Payment(models.Model):
    """Registre des encaissements (billets, bagages, colis, livraisons).
    Les totaux de session somment ce registre : un billet réservé dans la session A
    et soldé dans la session B compte dans chacune pour sa part."""
    SOURCES = [("TICKET", "Billet"), ("BAGGAGE", "Bagage"), ("PARCEL", "Colis"), ("DELIVERY", "Livraison")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    source = models.CharField(max_length=8, choices=SOURCES)
    ticket = models.ForeignKey("ticketing.Ticket", null=True, blank=True, on_delete=models.CASCADE, related_name="payments")
    baggage = models.ForeignKey("courier.Baggage", null=True, blank=True, on_delete=models.CASCADE, related_name="payments")
    parcel = models.ForeignKey("courier.Parcel", null=True, blank=True, on_delete=models.CASCADE, related_name="payments")
    session = models.ForeignKey(CashSession, null=True, blank=True, on_delete=models.PROTECT, related_name="payments")
    treasury = models.ForeignKey(Treasury, null=True, blank=True, on_delete=models.PROTECT, related_name="payments")
    amount = models.BigIntegerField()
    mode = models.CharField(max_length=10, default="CASH")
    reference = models.CharField(max_length=60, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-at"]
        indexes = [models.Index(fields=["session", "source"])]


class TreasurySettings(BaseModel):
    shift_hours = models.PositiveSmallIntegerField('Durée de session (heures)', default=8)
    partial_withdrawal = models.BooleanField('Retrait partiel des colis', default=False)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['company'], name='uniq_treasury_settings')]


class Denomination(BaseModel):
    code = models.CharField('Code', max_length=20)
    label = models.CharField('Libellé', max_length=100)
    value = models.PositiveIntegerField('Valeur', default=1)
    active = models.BooleanField('Actif', default=True)

    class Meta:
        ordering = ['-value']
        constraints = [models.UniqueConstraint(fields=['company', 'code'], name='uniq_cash_denomination')]

    def __str__(self):
        return self.label


class ValueType(BaseModel):
    code = models.CharField('Code', max_length=20)
    label = models.CharField('Libellé', max_length=100)
    active = models.BooleanField('Actif', default=True)

    class Meta:
        ordering = ['label']
        constraints = [models.UniqueConstraint(fields=['company', 'code'], name='uniq_cash_value_type')]

    def __str__(self):
        return self.label


class PaymentMethod(BaseModel):
    mode = models.CharField('Mode trésorerie', max_length=10, choices=[('CASH', 'Espèces'), ('MOMO', 'Mobile Money'), ('TRANSFER', 'Virement')], default='CASH')
    code = models.CharField('Code', max_length=10)
    label = models.CharField('Libellé', max_length=100)
    requires_payment = models.BooleanField('Exige un paiement', default=True)
    active = models.BooleanField('Actif', default=True)

    class Meta:
        ordering = ['label']
        constraints = [models.UniqueConstraint(fields=['company', 'code'], name='uniq_transport_payment_method')]

    def __str__(self):
        return self.label


class RefundPolicy(BaseModel):
    category = models.CharField('Catégorie', max_length=10, choices=[('TICKET', 'Billets'), ('BAGGAGE', 'Bagages'), ('PARCEL', 'Colis')])
    kind = models.CharField('Calcul', max_length=8, choices=[('PERCENT', 'Pourcentage remboursé'), ('FIXED', 'Montant remboursé')], default='PERCENT')
    value = models.PositiveIntegerField('Valeur', default=100)
    active = models.BooleanField('Actif', default=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['company', 'category'], name='uniq_transport_refund_policy')]

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.kind == 'PERCENT' and self.value > 100:
            raise ValidationError({'value': 'Le pourcentage doit être compris entre 0 et 100.'})

    def __str__(self):
        return self.get_category_display()


class MobileMoneyAccount(BaseModel):
    """Explicit merchant onboarding; disabled by default, never replicated to branches."""
    label=models.CharField('Désignation',max_length=120)
    treasury=models.OneToOneField(Treasury,on_delete=models.PROTECT,related_name='mobile_money_account')
    provider=models.CharField(max_length=12,default='MTN',choices=[('MTN','MTN MoMo')])
    enabled=models.BooleanField('Actif',default=False)
    base_url=models.URLField(default='https://momoapi.momo.africa')
    target=models.CharField(max_length=20,default='mtncameroon')
    credentials_enc=models.BinaryField(null=True,blank=True,editable=False)

    def __str__(self):return self.label


class MobileMoneyIntent(models.Model):
    """Durable reference and receipt/refund evidence, independent of HTTP delivery."""
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    company=models.ForeignKey('core.Company',on_delete=models.PROTECT,related_name='+')
    account=models.ForeignKey(MobileMoneyAccount,on_delete=models.PROTECT,related_name='intents')
    provider_reference=models.UUIDField(default=uuid.uuid4,unique=True,editable=False)
    request_key=models.CharField(max_length=64)
    request_hash=models.CharField(max_length=64,editable=False)
    kind=models.CharField(max_length=8,default='COLLECT',choices=[('COLLECT','Encaissement'),('REFUND','Remboursement')])
    amount=models.PositiveBigIntegerField('Montant')
    currency=models.CharField(max_length=3,default='XAF')
    payer_enc=models.BinaryField(editable=False)
    payer_hint=models.CharField(max_length=4,blank=True,editable=False)
    state=models.CharField('Statut',max_length=12,default='PENDING',choices=[('PENDING','En attente'),('SUCCEEDED','Confirmé'),('FAILED','Échoué'),('REVERSED','Remboursé'),('REVIEW','À vérifier')])
    provider_status=models.CharField(max_length=16,blank=True)
    financial_id=models.CharField(max_length=120,blank=True)
    operation=models.OneToOneField(Operation,null=True,blank=True,on_delete=models.PROTECT,related_name='mobile_money_intent')
    refund_of=models.OneToOneField('self',null=True,blank=True,on_delete=models.PROTECT,related_name='refund_intent')
    reason=models.CharField('Motif',max_length=500,blank=True)
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='+')
    created_at=models.DateTimeField(default=timezone.now)
    updated_at=models.DateTimeField(auto_now=True)
    submitted_at=models.DateTimeField(null=True,blank=True)
    checked_at=models.DateTimeField(null=True,blank=True)
    next_check_at=models.DateTimeField(default=timezone.now,db_index=True)
    last_error=models.CharField(max_length=32,blank=True)
    lease_token=models.UUIDField(null=True,blank=True,editable=False)
    lease_until=models.DateTimeField(null=True,blank=True,editable=False)

    @property
    def error_label(self):
        return {'SUBMISSION_UNCERTAIN':'Envoi incertain : vérifiez la même référence.',
                'STATUS_UNVERIFIED':'Résultat du prestataire indisponible.',
                'IDENTITY_MISMATCH':'Résultat incohérent : contrôle requis.',
                'POSTING_FAILED':'Confirmation reçue : comptabilisation à vérifier.'}.get(self.last_error,'')

    class Meta:
        ordering=['-created_at']
        constraints=[models.UniqueConstraint(fields=['company','request_key'],name='uniq_momo_request'),
                     models.UniqueConstraint(fields=['account','financial_id'],condition=~models.Q(financial_id=''),name='uniq_momo_financial_id'),
                     models.CheckConstraint(condition=models.Q(amount__gt=0),name='momo_positive_amount')]
