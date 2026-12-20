"""G-Business — gestion commerciale (spécification §5 à §11) : paramétrage et numérotation,
partenaires, catalogue, stock par lots, documents commerciaux (une table, tous les types,
achats et ventes), règlements, opérations diverses, point de vente.

Les banques, Mobile Money et caisses sont celles de la Trésorerie partagée (treasury.Treasury) :
chaque mouvement d'argent commercial y est posté (source BUSINESS)."""
import uuid
from decimal import Decimal

from django.conf import settings as dj_settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

from apps.core.models_base import BaseModel

Q3 = dict(max_digits=14, decimal_places=3)      # quantités
P2 = dict(max_digits=18, decimal_places=2)      # prix unitaires
R2 = dict(max_digits=5, decimal_places=2)       # taux
D0 = Decimal(0)

PAY_MODES = [("CASH", "Espèces"), ("CHEQUE", "Chèque"), ("TRANSFER", "Virement"), ("DEPOSIT", "Versement"),
             ("MOBILE_MONEY", "Mobile Money"), ("BILL", "Effet de commerce")]
CURRENCIES = [("XAF", "XAF"), ("USD", "USD"), ("EUR", "EUR"), ("GBP", "GBP")]
SALE, PURCHASE = "SALE", "PURCHASE"
DIRECTIONS = [(SALE, "Vente"), (PURCHASE, "Achat")]


def uniq(name, *fields, cond=None):
    q = Q(is_deleted=False) & (cond or Q())
    return models.UniqueConstraint(fields=["company", *fields], condition=q, name=name)


# ─── Paramétrage et numérotation (§5) ───────────────────────────────────────
class BizSettings(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.OneToOneField("core.Company", on_delete=models.CASCADE, related_name="biz_settings")
    vat_rate = models.DecimalField("TVA (%)", default=Decimal("19.25"), validators=[MinValueValidator(0), MaxValueValidator(100)], **R2)
    precompte_registered = models.DecimalField("Précompte, tiers inscrit (%)", default=Decimal("1"), **R2)
    precompte_unregistered = models.DecimalField("Précompte, tiers non inscrit (%)", default=Decimal("5"), **R2)
    excise_rate = models.DecimalField("Droit d'accise (%)", default=Decimal("25"), **R2)
    default_payment_days = models.PositiveSmallIntegerField("Délai de paiement par défaut (jours)", default=30,
                                                            validators=[MaxValueValidator(365)])
    default_credit_limit = models.BigIntegerField("Seuil d'endettement client par défaut (XAF)", default=5_000_000,
                                                  validators=[MinValueValidator(0)])
    allow_over_limit = models.BooleanField("Autoriser une vente au-delà du seuil", default=False)
    allow_negative_stock = models.BooleanField("Autoriser le stock négatif", default=False)
    stock_alerts = models.BooleanField("Alertes de stock", default=True)
    default_location = models.CharField("Localisation par défaut", max_length=20, default="A1")
    currency = models.CharField("Devise", max_length=3, default="XAF")
    archive_request = models.DateField("Demandes", null=True, blank=True)
    archive_quote = models.DateField("Devis", null=True, blank=True)
    archive_order = models.DateField("Commandes", null=True, blank=True)
    archive_delivery = models.DateField("Livraisons", null=True, blank=True)
    archive_return = models.DateField("Retours", null=True, blank=True)
    archive_invoice = models.DateField("Factures DOIT", null=True, blank=True)
    archive_credit_note = models.DateField("Factures AVOIR", null=True, blank=True)
    archive_settlement = models.DateField("Règlements", null=True, blank=True)
    archive_operation = models.DateField("Opérations diverses", null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    version = models.PositiveIntegerField(default=1)


class BizSettingsVersion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    settings = models.ForeignKey(BizSettings, on_delete=models.CASCADE, related_name="versions")
    data = models.JSONField()
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    at = models.DateTimeField(default=timezone.now)


NUMBERING_KEYS = [  # clé, libellé, format, taille, mode
    ("client", "Client", "CLT-%n", 3, "AUTO"), ("fsseur", "Fournisseur", "SUP-%n", 3, "AUTO"),
    ("commercial", "Commercial", "COM-%n", 3, "AUTO"), ("banque", "Banque", "BANK-%n", 3, "MANUAL"),
    ("caisse", "Caisse", "CASH-%n", 3, "SEMI"), ("article", "Article", "ART-%n", 3, "AUTO"),
    ("emballage", "Emballage", "EMB-%n", 3, "AUTO"), ("magasin", "Magasin", "MAG-%n", 3, "AUTO"),
    ("demande", "Demande de prix", "DP%n/%Y", 3, "AUTO"), ("devis", "Devis", "DV%n/%Y", 3, "AUTO"),
    ("commande", "Commande", "BC%n/%Y", 3, "AUTO"), ("livraison", "Livraison", "BL%n/%Y", 3, "AUTO"),
    ("retour", "Retour", "RET-%n", 3, "AUTO"), ("facture", "Facture DOIT", "INV-%n", 3, "AUTO"),
    ("avoir", "Facture AVOIR", "NOTE-%n", 3, "AUTO"), ("contrat", "Contrat d'abonnement", "CT%n/%Y", 3, "AUTO"),
    ("depense", "Dépense", "EXP-%n", 3, "AUTO"), ("recette", "Recette", "INC-%n", 3, "AUTO"),
    ("transfert", "Transfert", "TRF-%n", 3, "AUTO"), ("regclt", "Opération client", "REG-%n", 3, "AUTO"),
    ("regfss", "Opération fournisseur", "RGF-%n", 3, "AUTO"), ("recu", "Reçu de règlement", "%n/%Y", 5, "AUTO"),
    ("virement", "Ordre de virement", "OV%n/%Y", 3, "AUTO")]
NUMBERING_LABEL = {k: l for k, l, *_ in NUMBERING_KEYS}


class Numbering(models.Model):
    """« Config génération » : mode Manuel / Automatique / Semi-automatique, format et taille par objet."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    key = models.CharField(max_length=12)
    mode = models.CharField(max_length=6, default="AUTO",
                            choices=[("MANUAL", "Manuel"), ("AUTO", "Automatique"), ("SEMI", "Semi-automatique")])
    format = models.CharField(max_length=40)
    size = models.PositiveSmallIntegerField(default=3, validators=[MinValueValidator(1), MaxValueValidator(10)])

    class Meta:
        unique_together = [("company", "key")]
        ordering = ["id"]


# ─── Partenaires (§6) ───────────────────────────────────────────────────────
class SalesRep(BaseModel):
    code = models.CharField("Code", max_length=20, blank=True)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    last_name = models.CharField("Nom", max_length=80)
    first_name = models.CharField("Prénom", max_length=80, blank=True)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    address = models.TextField("Adresse", blank=True)
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                             verbose_name="Compte utilisateur")
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["last_name"]
        constraints = [uniq("uniq_biz_rep", "code")]

    def __str__(self):
        return f"{self.last_name} {self.first_name}".strip()


class Partner(BaseModel):
    CUSTOMER, SUPPLIER = "CUSTOMER", "SUPPLIER"
    role = models.CharField(max_length=8, choices=[(CUSTOMER, "Client"), (SUPPLIER, "Fournisseur")], editable=False)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    code = models.CharField("Code", max_length=20, blank=True)
    name = models.CharField("Désignation", max_length=160)
    person_type = models.CharField("Type de personne", max_length=7, default="LEGAL",
                                   choices=[("LEGAL", "Morale"), ("NATURAL", "Physique")])
    credit_limit = models.BigIntegerField("Seuil d'endettement", default=0, validators=[MinValueValidator(0)],
                                          help_text="0 = aucun plafond.")
    account_code = models.CharField("Compte comptable", max_length=12, blank=True)
    phone = models.CharField("Téléphone", max_length=20, blank=True)
    email = models.EmailField("E-mail", max_length=120, blank=True)
    po_box = models.CharField("Boîte postale", max_length=40, blank=True)
    niu = models.CharField("N° contribuable", max_length=20, blank=True)
    rccm = models.CharField("Registre de commerce", max_length=40, blank=True)
    registered = models.BooleanField("Inscrit au fichier des contribuables", default=True)
    address = models.TextField("Adresse", blank=True)
    sales_rep = models.ForeignKey(SalesRep, null=True, blank=True, on_delete=models.SET_NULL, related_name="customers",
                                  verbose_name="Commercial")
    payment_mode = models.CharField("Mode de paiement", max_length=12, choices=PAY_MODES, default="CASH")
    payment_days = models.PositiveSmallIntegerField("Délai de paiement", default=30, validators=[MaxValueValidator(365)])
    currency = models.CharField("Devise", max_length=3, choices=CURRENCIES, default="XAF")
    bank_name = models.CharField("Banque", max_length=80, blank=True)
    bank_account = models.CharField("N° de compte", max_length=40, blank=True)
    delivery_mode = models.CharField("Mode de livraison", max_length=60, blank=True)
    delivery_days = models.PositiveSmallIntegerField("Délai de livraison", null=True, blank=True)
    delivery_name = models.CharField("Destinataire", max_length=120, blank=True)
    delivery_address = models.CharField("Adresse de livraison", max_length=200, blank=True)
    delivery_phone = models.CharField("Téléphone livraison", max_length=20, blank=True)
    managers = models.ManyToManyField(dj_settings.AUTH_USER_MODEL, blank=True, related_name="biz_partners",
                                      verbose_name="Gestionnaires")
    counter_customer = models.BooleanField(default=False, editable=False)
    status = models.CharField("Statut", max_length=8, default="ACTIVE", editable=False,
                              choices=[("ACTIVE", "Actif"), ("TRASHED", "Corbeille")])

    class Meta:
        ordering = ["name"]
        constraints = [uniq("uniq_biz_partner", "role", "code")]
        indexes = [models.Index(fields=["company", "role", "name"])]

    def __str__(self):
        return self.name


# ─── Catalogue (§8) ─────────────────────────────────────────────────────────
class Family(BaseModel):
    code = models.CharField("Code", max_length=20)
    name = models.CharField("Désignation", max_length=120)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_biz_family", "code")]

    def __str__(self):
        return self.name


class Unit(BaseModel):
    code = models.CharField("Code", max_length=10)
    name = models.CharField("Désignation", max_length=60)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_biz_unit", "code")]

    def __str__(self):
        return self.name


class Promotion(BaseModel):
    kind = models.CharField("Type", max_length=10, default="PROMOTION", choices=[("PROMOTION", "Promotion"), ("SALE", "Soldes")])
    code = models.CharField("Code", max_length=20)
    rate = models.DecimalField("Remise", validators=[MinValueValidator(Decimal("0.01")), MaxValueValidator(90)], **R2)
    start_date = models.DateField("Date début")
    end_date = models.DateField("Date fin")

    class Meta:
        ordering = ["-start_date"]
        constraints = [uniq("uniq_biz_promo", "code")]

    def __str__(self):
        return f"{self.code} · {self.rate:g} %"

    def state(self, on=None):
        on = on or timezone.localdate()
        return "UPCOMING" if on < self.start_date else "ENDED" if on > self.end_date else "ACTIVE"


class Article(BaseModel):
    GOODS, RAW, PRODUCT, SERVICE = "GOODS", "RAW_MATERIAL", "PRODUCT", "SERVICE"
    kind = models.CharField("Type d'article", max_length=12, default=GOODS,
                            choices=[(GOODS, "Marchandise"), (RAW, "Matière première"), (PRODUCT, "Produit"), (SERVICE, "Service")])
    family = models.ForeignKey(Family, null=True, blank=True, on_delete=models.PROTECT, related_name="articles",
                               verbose_name="Famille")
    unit = models.ForeignKey(Unit, null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Unité")
    ref = models.CharField("Référence", max_length=30, blank=True)
    replacement_ref = models.CharField("Référence de remplacement", max_length=30, blank=True)
    symbol = models.CharField("Symbole", max_length=20, blank=True)
    name = models.CharField("Désignation", max_length=160)
    dimensions = models.CharField("Dimensions (cm)", max_length=40, blank=True)
    weight = models.DecimalField("Poids (kg)", null=True, blank=True, **Q3)
    manufacturer = models.CharField("Fabricant", max_length=80, blank=True)
    supplier = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                 verbose_name="Fournisseur habituel", limit_choices_to={"role": "SUPPLIER"})
    warranty_months = models.PositiveSmallIntegerField("Garantie (mois)", null=True, blank=True)
    purchase_price = models.DecimalField("Prix unitaire d'achat", default=D0, validators=[MinValueValidator(0)], **P2)
    sale_price = models.DecimalField("Prix unitaire de vente", default=D0, validators=[MinValueValidator(0)], **P2)
    min_price = models.DecimalField("Prix minimal de vente", null=True, blank=True, validators=[MinValueValidator(0)], **P2)
    max_price = models.DecimalField("Prix maximal de vente", null=True, blank=True, validators=[MinValueValidator(0)], **P2)
    promotion = models.ForeignKey(Promotion, null=True, blank=True, on_delete=models.SET_NULL, related_name="articles",
                                  verbose_name="Promotion / solde")
    alert_qty = models.DecimalField("Stock d'alerte", default=D0, **Q3)
    expires = models.BooleanField("Se périme", default=False)
    shelf_life_months = models.PositiveSmallIntegerField("Durée de stockage (mois)", null=True, blank=True)
    recurring = models.BooleanField("Récurrent (abonnement)", default=False)
    period = models.CharField("Périodicité", max_length=5, default="MONTH", blank=True,
                              choices=[("DAY", "Jour"), ("WEEK", "Semaine"), ("MONTH", "Mois"), ("YEAR", "Année")])
    period_count = models.PositiveSmallIntegerField("Nombre de périodes", null=True, blank=True)
    prorata = models.BooleanField("Prorata", default=False)
    excise_liable = models.BooleanField("Soumis au droit d'accise", default=False)
    account_stock = models.CharField("Compte de stock", max_length=12, blank=True)
    account_variation = models.CharField("Compte de variation", max_length=12, blank=True)
    account_sale = models.CharField("Compte de vente", max_length=12, blank=True)
    account_purchase = models.CharField("Compte d'achat", max_length=12, blank=True)
    active = models.BooleanField("Actif", default=True)
    is_system = models.BooleanField(default=False, editable=False)

    class Meta:
        ordering = ["ref"]
        constraints = [uniq("uniq_biz_article", "ref")]

    def __str__(self):
        return f"{self.ref} · {self.name}"

    @property
    def stocked(self):
        return self.kind != self.SERVICE


class PriceRange(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="price_ranges")
    min_qty = models.DecimalField(**Q3)
    max_qty = models.DecimalField(**Q3)
    kind = models.CharField(max_length=11, choices=[("PERCENT", "Remise (%)"), ("FIXED_PRICE", "Prix fixe")], default="PERCENT")
    rate = models.DecimalField(default=D0, **R2)
    price = models.DecimalField(null=True, blank=True, **P2)

    class Meta:
        ordering = ["min_qty"]


class Packaging(BaseModel):
    kind = models.CharField("Type d'emballage", max_length=14, default="RETURNABLE",
                            choices=[("RETURNABLE", "Récupérable"), ("NON_RETURNABLE", "Non récupérable")])
    family = models.ForeignKey(Family, null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Famille")
    ref = models.CharField("Référence", max_length=30, blank=True)
    name = models.CharField("Désignation", max_length=120)
    unit = models.ForeignKey(Unit, null=True, blank=True, on_delete=models.PROTECT, related_name="+", verbose_name="Unité")
    deposit_price = models.DecimalField("Prix unitaire (consigne)", default=D0, validators=[MinValueValidator(0)], **P2)
    alert_qty = models.DecimalField("Stock d'alerte", default=D0, **Q3)
    manufacturer = models.CharField("Fabricant", max_length=80, blank=True)
    account_stock = models.CharField("Compte de stock", max_length=12, blank=True)
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["ref"]
        constraints = [uniq("uniq_biz_packaging", "ref")]

    def __str__(self):
        return f"{self.ref} · {self.name}"


# ─── Stock (§9) ─────────────────────────────────────────────────────────────
class Warehouse(BaseModel):
    code = models.CharField("Code", max_length=20, blank=True)
    name = models.CharField("Nom", max_length=120)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    keeper = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Responsable")
    address = models.CharField("Adresse", max_length=200, blank=True)
    managers = models.ManyToManyField(dj_settings.AUTH_USER_MODEL, blank=True, related_name="biz_warehouses",
                                      verbose_name="Gestionnaires")
    active = models.BooleanField("Actif", default=True)

    class Meta:
        ordering = ["code"]
        constraints = [uniq("uniq_biz_warehouse", "code")]

    def __str__(self):
        return f"{self.code} · {self.name}"


class StockLot(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    article = models.ForeignKey(Article, null=True, blank=True, on_delete=models.PROTECT, related_name="lots")
    packaging = models.ForeignKey(Packaging, null=True, blank=True, on_delete=models.PROTECT, related_name="lots")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name="lots")
    location = models.CharField("Emplacement", max_length=20, default="A1")
    qty_on_hand = models.DecimalField(default=D0, **Q3)
    unit_cost = models.DecimalField(default=D0, **P2)
    deposit_date = models.DateField(default=timezone.localdate)
    expiry_date = models.DateField("Date de péremption", null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["warehouse__code", "location"]
        indexes = [models.Index(fields=["article", "warehouse", "expiry_date", "deposit_date"])]
        constraints = [models.CheckConstraint(condition=Q(article__isnull=False, packaging__isnull=True) |
                                              Q(article__isnull=True, packaging__isnull=False), name="biz_lot_one_item")]

    @property
    def item(self):
        return self.article or self.packaging

    @property
    def state(self):
        if self.qty_on_hand <= 0:
            return "EMPTY"
        if self.expiry_date and self.expiry_date < timezone.localdate():
            return "EXPIRED"
        return "AVAILABLE"


MOVE_ORIGINS = [("OPENING", "Stock initial"), ("DELIVERY", "Livraison"), ("RETURN", "Retour"),
                ("DIRECT_INVOICE", "Facture directe"), ("POS", "Vente comptoir"), ("MANUAL_IN", "Entrée manuelle"),
                ("MANUAL_OUT", "Sortie manuelle"), ("TRANSFORMATION", "Transformation"), ("COUNT", "Inventaire"),
                ("DEPOSIT", "Consigne d'emballages"), ("REVERSAL", "Annulation")]


class StockMove(models.Model):
    """Journal de stock, en ajout seul : un mouvement ne se modifie pas, il se contre-passe."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    lot = models.ForeignKey(StockLot, on_delete=models.PROTECT, related_name="moves")
    date = models.DateField("Date", default=timezone.localdate)
    direction = models.CharField("Sens", max_length=3, choices=[("IN", "Entrée"), ("OUT", "Sortie")])
    qty = models.DecimalField("Quantité", validators=[MinValueValidator(Decimal("0.001"))], **Q3)
    unit_cost = models.DecimalField("Coût unitaire", default=D0, **P2)
    unit_price = models.DecimalField("Prix unitaire", null=True, blank=True, **P2)
    margin = models.BigIntegerField("Marge", default=0)
    origin = models.CharField("Origine", max_length=14, choices=MOVE_ORIGINS)
    document = models.ForeignKey("Document", null=True, blank=True, on_delete=models.SET_NULL, related_name="stock_moves")
    reference = models.CharField("Référence", max_length=30, blank=True)
    stock_before = models.DecimalField("Stock avant", default=D0, **Q3)
    stock_after = models.DecimalField("Stock après", default=D0, **Q3)
    reason = models.CharField("Motif", max_length=200, blank=True)
    reversal_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="reversal")
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-date", "-created_at"]
        indexes = [models.Index(fields=["lot", "date"]), models.Index(fields=["document"])]

    def save(self, *a, **kw):
        if not self._state.adding:
            raise ValueError("Un mouvement de stock est immuable : contre-passez-le.")
        super().save(*a, **kw)


class StockCount(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    number = models.CharField(max_length=20)
    date = models.DateField(default=timezone.localdate)
    warehouse = models.ForeignKey(Warehouse, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    lines = models.JSONField(default=list)
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)


class Transformation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    reference = models.CharField(max_length=30)
    date = models.DateField(default=timezone.localdate)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name="+")
    from_article = models.ForeignKey(Article, on_delete=models.PROTECT, related_name="+")
    from_qty = models.DecimalField(**Q3)
    to_article = models.ForeignKey(Article, on_delete=models.PROTECT, related_name="+")
    to_qty = models.DecimalField(**Q3)
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)


# ─── Documents commerciaux (§10) ────────────────────────────────────────────
KINDS = [("REQUEST", "Demande de prix"), ("QUOTE", "Devis"), ("ORDER", "Commande"), ("DELIVERY", "Livraison"),
         ("RETURN", "Retour"), ("INVOICE", "Facture"), ("CREDIT_NOTE", "Avoir"), ("CONTRACT", "Contrat d'abonnement"),
         ("TEMP_INVOICE", "Facture temporaire")]
KIND_LABEL = dict(KINDS)
STATUSES = {
    "REQUEST": [("OPEN", "Non traitée"), ("PROCESSED", "Traitée"), ("CANCELLED", "Annulée")],
    "QUOTE": [("DRAFT", "Non validé"), ("VALIDATED", "Validé"), ("CANCELLED", "Annulé")],
    "ORDER": [("NOT_DELIVERED", "Non livrée"), ("PARTIALLY_DELIVERED", "Partiellement livrée"), ("DELIVERED", "Livrée"),
              ("CANCELLED", "Annulée")],
    "DELIVERY": [("NOT_DELIVERED", "Non livrée"), ("DELIVERED", "Livrée"), ("CANCELLED", "Annulée")],
    "RETURN": [("NOT_RETURNED", "Non retourné"), ("RETURNED", "Retourné"), ("CANCELLED", "Annulé")],
    "INVOICE": [("UNPAID", "Non réglée"), ("PARTIALLY_PAID", "Partiellement réglée"), ("PAID", "Réglée"), ("CANCELLED", "Annulée")],
    "CREDIT_NOTE": [("UNPAID", "Non réglé"), ("PAID", "Réglé"), ("CANCELLED", "Annulé")],
    "CONTRACT": [("ACTIVE", "En cours"), ("SUSPENDED", "Suspendu"), ("TERMINATED", "Terminé")],
    "TEMP_INVOICE": [("TO_VALIDATE", "À valider"), ("FINAL", "Définitive")],
}
STATUS_CHOICES = sorted({c: l for v in STATUSES.values() for c, l in v}.items())
STATUS_STYLES = {"OPEN": "out", "PROCESSED": "solid", "DRAFT": "out", "VALIDATED": "solid", "NOT_DELIVERED": "out",
                 "PARTIALLY_DELIVERED": "dash", "DELIVERED": "solid", "NOT_RETURNED": "out", "RETURNED": "solid",
                 "UNPAID": "out", "PARTIALLY_PAID": "dash", "PAID": "solid", "CANCELLED": "mute", "ACTIVE": "solid",
                 "SUSPENDED": "dash", "TERMINATED": "mute", "TO_VALIDATE": "out", "FINAL": "solid"}
NUMBER_KEY = {"REQUEST": "demande", "QUOTE": "devis", "ORDER": "commande", "DELIVERY": "livraison", "RETURN": "retour",
              "INVOICE": "facture", "CREDIT_NOTE": "avoir", "CONTRACT": "contrat"}


class Document(BaseModel):
    direction = models.CharField(max_length=8, choices=DIRECTIONS, editable=False)
    kind = models.CharField(max_length=12, choices=KINDS, editable=False)
    number = models.CharField("Numéro", max_length=30, blank=True)
    external_number = models.CharField("N° du fournisseur", max_length=40, blank=True)
    date = models.DateField("Date", default=timezone.localdate)
    branch = models.ForeignKey("core.Branch", on_delete=models.PROTECT, related_name="+", verbose_name="Agence")
    partner = models.ForeignKey(Partner, on_delete=models.PROTECT, related_name="documents", verbose_name="Tiers")
    source = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="children",
                               verbose_name="Document d'origine")
    status = models.CharField("Statut", max_length=20, choices=STATUS_CHOICES)
    discount_type = models.CharField("Type de remise", max_length=7, default="PERCENT",
                                     choices=[("PERCENT", "Pourcentage"), ("AMOUNT", "Montant fixe")])
    discount = models.DecimalField("Remise", default=D0, **P2)
    rebate_rate = models.DecimalField("Rabais (%)", default=D0, **R2)
    cash_discount_rate = models.DecimalField("Escompte (%)", default=D0, **R2)
    vat_rate = models.DecimalField("TVA (%)", default=D0, **R2)
    precompte_rate = models.DecimalField("Précompte (%)", default=D0, **R2)
    excise_rate = models.DecimalField("Droit d'accise (%)", default=D0, **R2)
    abatement_rate = models.DecimalField("Abattement (%)", default=Decimal("10"), **R2)
    transport_fee = models.BigIntegerField("Frais de transport", default=0, validators=[MinValueValidator(0)])
    currency = models.CharField("Devise", max_length=3, default="XAF")
    validity_days = models.PositiveSmallIntegerField("Validité (jours)", null=True, blank=True)
    delivery_mode = models.CharField("Mode de livraison", max_length=60, blank=True)
    delivery_name = models.CharField("Destinataire", max_length=120, blank=True)
    delivery_address = models.CharField("Adresse de livraison", max_length=200, blank=True)
    delivery_phone = models.CharField("Téléphone", max_length=20, blank=True)
    packaging_mode = models.CharField("Emballages", max_length=7, default="NONE",
                                      choices=[("NONE", "Aucun"), ("DEPOSIT", "Emballages consignés"), ("SOLD", "Emballages vendus")])
    deposit_days = models.PositiveSmallIntegerField("Délai de consignation (jours)", null=True, blank=True)
    warehouse = models.ForeignKey(Warehouse, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                  verbose_name="Magasin")
    payment_mode = models.CharField("Mode de paiement", max_length=12, choices=PAY_MODES, default="CASH")
    payment_days = models.PositiveSmallIntegerField("Délai de paiement", default=0)
    advance = models.BigIntegerField("Avance", default=0, validators=[MinValueValidator(0)])
    advance_treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT,
                                         related_name="+", verbose_name="Trésorerie de l'avance")
    advance_operation = models.ForeignKey("treasury.Operation", null=True, blank=True, on_delete=models.SET_NULL,
                                          related_name="+", editable=False)
    reason = models.CharField("Motif", max_length=20, blank=True,
                              choices=[("RETURNED_GOODS", "Retour d'articles"), ("PACKAGING", "Emballages"),
                                       ("OFF_INVOICE_DISCOUNT", "Réductions hors facture")])
    comment = models.TextField("Observation", blank=True)
    cancel_reason = models.CharField(max_length=200, blank=True, editable=False)
    locked = models.BooleanField(default=False, editable=False)
    stock_moved = models.BooleanField(default=False, editable=False)
    pos_session = models.ForeignKey("PosSession", null=True, blank=True, on_delete=models.SET_NULL, related_name="sales",
                                    editable=False)
    contract = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="contract_invoices",
                                 editable=False)
    period_start = models.DateField("Début", null=True, blank=True)
    period_end = models.DateField("Fin", null=True, blank=True)
    contract_type = models.CharField("Type de contrat", max_length=8, default="PREPAID", blank=True,
                                     choices=[("PREPAID", "Prépayé"), ("POSTPAID", "Postpayé")])
    periodicity = models.CharField("Périodicité", max_length=5, default="MONTH", blank=True,
                                   choices=[("DAY", "Jour"), ("WEEK", "Semaine"), ("MONTH", "Mois"), ("YEAR", "Année")])
    period_count = models.PositiveSmallIntegerField("Nombre de périodes", null=True, blank=True)
    reference_date = models.DateField("Date de référence", null=True, blank=True)
    invoice_offset_days = models.SmallIntegerField("Décalage de facturation (jours)", default=0)
    exported_at = models.DateTimeField(null=True, blank=True, editable=False)
    archived = models.BooleanField(default=False, editable=False)
    # totaux en cache (recalculés à chaque enregistrement, Annexe C)
    gross = models.BigIntegerField(default=0, editable=False)
    discount_amount = models.BigIntegerField(default=0, editable=False)
    rebate_amount = models.BigIntegerField(default=0, editable=False)
    cash_discount_amount = models.BigIntegerField(default=0, editable=False)
    net_ht = models.BigIntegerField(default=0, editable=False)
    excise_amount = models.BigIntegerField(default=0, editable=False)
    vat_amount = models.BigIntegerField(default=0, editable=False)
    precompte_amount = models.BigIntegerField(default=0, editable=False)
    total_ttc = models.BigIntegerField(default=0, editable=False)
    paid_amount = models.BigIntegerField(default=0, editable=False)

    class Meta:
        ordering = ["-date", "-created_at"]

        indexes = [models.Index(fields=["company", "direction", "kind", "status", "date"]),
                   models.Index(fields=["partner", "kind", "status"])]

    def __str__(self):
        return self.number or "Brouillon"

    @property
    def rest(self):
        return max(0, self.total_ttc - self.paid_amount) if self.kind in ("INVOICE", "CREDIT_NOTE") else 0

    @property
    def due_date(self):
        from datetime import timedelta
        return self.date + timedelta(days=self.payment_days or 0)

    @property
    def is_first_status(self):
        return self.status == STATUSES[self.kind][0][0]

    def status_label(self):
        return dict(STATUSES[self.kind]).get(self.status, self.status)


class DocumentLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="lines")
    position = models.PositiveSmallIntegerField(default=0)
    article = models.ForeignKey(Article, null=True, blank=True, on_delete=models.PROTECT, related_name="lines")
    packaging = models.ForeignKey(Packaging, null=True, blank=True, on_delete=models.PROTECT, related_name="lines")
    label = models.CharField(max_length=200)
    qty = models.DecimalField(validators=[MinValueValidator(Decimal("0.001"))], **Q3)
    unit_price = models.DecimalField(default=D0, validators=[MinValueValidator(0)], **P2)
    line_discount_rate = models.DecimalField(default=D0, validators=[MinValueValidator(0), MaxValueValidator(100)], **R2)
    line_total = models.BigIntegerField(default=0)
    qty_delivered = models.DecimalField(default=D0, **Q3)
    qty_returned = models.DecimalField(default=D0, **Q3)
    source_line = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    promotion = models.ForeignKey(Promotion, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")

    class Meta:
        ordering = ["position"]

    @property
    def item(self):
        return self.article or self.packaging


class ContractEvent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contract = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="events")
    event = models.CharField(max_length=20, choices=[("CREATED", "Créé"), ("SUSPENDED", "Suspendu"), ("RESUMED", "Repris"),
                                                     ("TERMINATED", "Terminé"), ("INVOICES_GENERATED", "Factures générées")])
    date = models.DateField(default=timezone.localdate)
    reason = models.CharField(max_length=200, blank=True)
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["date", "created_at"]


# ─── Règlements et opérations diverses (§11) ────────────────────────────────
SETTLEMENT_STATUS = [("PORTFOLIO", "En portefeuille"), ("REMITTED", "Remis à l'encaissement"), ("CASHED", "Encaissé"),
                     ("CANCELLED", "Annulé")]


class Settlement(BaseModel):
    direction = models.CharField(max_length=8, choices=DIRECTIONS, editable=False)
    number = models.CharField("N° reçu / bordereau", max_length=30, blank=True)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    partner = models.ForeignKey(Partner, on_delete=models.PROTECT, related_name="settlements", verbose_name="Tiers")
    kind = models.CharField("Type de règlement", max_length=16, default="INVOICES",
                            choices=[("INVOICES", "Règlement de factures"), ("ACCOUNT_DEPOSIT", "Dépôt sur compte tiers"),
                                     ("REFUND", "Remboursement d'avoir"), ("OFFSET", "Compensation d'avoir")])
    mode = models.CharField("Mode", max_length=12, choices=PAY_MODES + [("OFFSET", "Compensation")], default="CASH")
    date = models.DateField("Date", default=timezone.localdate)
    treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Trésorerie")
    amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
    bank_fee = models.BigIntegerField("Frais", default=0, validators=[MinValueValidator(0)])
    withholding = models.BigIntegerField("Retenue à la source", default=0, validators=[MinValueValidator(0)])
    status = models.CharField("Statut", max_length=10, choices=SETTLEMENT_STATUS, default="CASHED")
    due_date = models.DateField("Échéance (effet)", null=True, blank=True)
    remit_date = models.DateField(null=True, blank=True, editable=False)
    credit_note = models.ForeignKey(Document, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                    editable=False)
    pos_session = models.ForeignKey("PosSession", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                    editable=False)
    request_key = models.CharField(max_length=64, blank=True, editable=False)
    request_hash = models.CharField(max_length=64, blank=True, editable=False)
    cancel_reason = models.CharField(max_length=200, blank=True, editable=False)
    treasury_operations = models.ManyToManyField("treasury.Operation", blank=True, related_name="+", editable=False)

    class Meta:
        ordering = ["-date", "-created_at"]
        constraints = [models.UniqueConstraint(fields=["company", "request_key"],
                       condition=~models.Q(request_key=""), name="uniq_settlement_request")]

    def __str__(self):
        return self.number or "Règlement"

    @property
    def allocated(self):
        return sum(a.amount for a in self.allocations.all())


class Allocation(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    settlement = models.ForeignKey(Settlement, on_delete=models.CASCADE, related_name="allocations")
    document = models.ForeignKey(Document, on_delete=models.PROTECT, related_name="allocations")
    amount = models.BigIntegerField(validators=[MinValueValidator(1)])


class OperationNature(BaseModel):
    kind = models.CharField("Type", max_length=8, default="EXPENSE", choices=[("EXPENSE", "Dépense"), ("INCOME", "Recette")])
    group = models.CharField("Groupe", max_length=20)
    label = models.CharField("Libellé", max_length=120)
    account_code = models.CharField("Compte comptable", max_length=12, blank=True)
    default_amount = models.BigIntegerField("Montant par défaut", default=0, validators=[MinValueValidator(0)])
    active = models.BooleanField("Active", default=True)

    class Meta:
        ordering = ["kind", "group", "label"]
        constraints = [uniq("uniq_biz_nature", "group", "label")]

    def __str__(self):
        return self.label


OP_KINDS = [("EXPENSE", "Dépense"), ("INCOME", "Recette"), ("TRANSFER", "Transfert"), ("CUSTOMER", "Opération client"),
            ("SUPPLIER", "Opération fournisseur")]
OP_NUMBER_KEY = {"EXPENSE": "depense", "INCOME": "recette", "TRANSFER": "transfert", "CUSTOMER": "regclt", "SUPPLIER": "regfss"}


class Operation(BaseModel):
    kind = models.CharField(max_length=8, choices=OP_KINDS, editable=False)
    number = models.CharField("N° pièce", max_length=30, blank=True)
    date = models.DateField("Date", default=timezone.localdate)
    branch = models.ForeignKey("core.Branch", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                               verbose_name="Agence")
    treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                 verbose_name="Trésorerie")
    counter_treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT,
                                         related_name="+", verbose_name="Contrepartie")
    nature = models.ForeignKey(OperationNature, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                               verbose_name="Nature")
    partner = models.ForeignKey(Partner, null=True, blank=True, on_delete=models.PROTECT, related_name="operations",
                                verbose_name="Tiers")
    side = models.CharField("Sens", max_length=8, default="INCREASE", blank=True,
                            choices=[("INCREASE", "Augmente le solde"), ("DECREASE", "Diminue le solde")])
    label = models.CharField("Libellé", max_length=200)
    amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
    vat_rate = models.DecimalField("TVA", default=D0, **R2)
    currency = models.CharField("Devise", max_length=3, choices=CURRENCIES, default="XAF")
    detail = models.TextField("Détail", blank=True)
    status = models.CharField("Statut", max_length=12, default="DRAFT",
                              choices=[("DRAFT", "Brouillon"), ("VALIDATED", "Validée"), ("INVALIDATED", "Invalidée")])
    invalidate_reason = models.CharField(max_length=200, blank=True, editable=False)
    treasury_operations = models.ManyToManyField("treasury.Operation", blank=True, related_name="+", editable=False)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return self.number or "Brouillon"


class CashCount(models.Model):
    """Billetage d'une caisse : billets et pièces comptés, solde comptable, écart."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    DENOMINATIONS = [("b10000", "Billet de 10 000", 10000), ("b5000", "Billet de 5 000", 5000), ("b2000", "Billet de 2 000", 2000),
                     ("b1000", "Billet de 1 000", 1000), ("b500", "Billet de 500", 500), ("p500", "Pièce de 500", 500),
                     ("p100", "Pièce de 100", 100), ("p50", "Pièce de 50", 50), ("p25", "Pièce de 25", 25)]
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    treasury = models.ForeignKey("treasury.Treasury", on_delete=models.CASCADE, related_name="biz_counts")
    counted_at = models.DateTimeField(default=timezone.now)
    user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    counts = models.JSONField(default=dict)
    counted_total = models.BigIntegerField(default=0)
    book_balance = models.BigIntegerField(default=0)
    gap = models.BigIntegerField(default=0)
    comment = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["-counted_at"]


class PosSession(models.Model):
    """Journée de vente d'une caisse au comptoir."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    treasury = models.ForeignKey("treasury.Treasury", on_delete=models.PROTECT, related_name="+")
    date = models.DateField(default=timezone.localdate)
    opened_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    closed_by = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
    closed_at = models.DateTimeField(null=True, blank=True)
    sales_count = models.PositiveIntegerField(default=0)
    sales_total = models.BigIntegerField(default=0)
    cash_total = models.BigIntegerField(default=0)
    credit_total = models.BigIntegerField(default=0)

    class Meta:
        unique_together = [("treasury", "date")]


class BankStatement(models.Model):
    """Imported evidence only; reconciliation never creates financial movements."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey('core.Company', on_delete=models.PROTECT)
    treasury = models.ForeignKey('treasury.Treasury', on_delete=models.PROTECT)
    date = models.DateField()
    opening_balance = models.BigIntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)
    created_by = models.ForeignKey('iam.User', on_delete=models.PROTECT)


class BankStatementLine(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    statement = models.ForeignKey(BankStatement, on_delete=models.CASCADE, related_name='lines')
    date = models.DateField()
    amount = models.BigIntegerField()
    reference = models.CharField(max_length=120)
    operation = models.ForeignKey('treasury.Operation', null=True, blank=True, on_delete=models.PROTECT)
    payment = models.ForeignKey('treasury.Payment', null=True, blank=True, on_delete=models.PROTECT)
    matched_by = models.ForeignKey('iam.User', null=True, blank=True, on_delete=models.PROTECT)
    matched_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['date', 'reference']
        constraints = [
            models.UniqueConstraint(fields=['statement', 'reference'], name='biz_statement_reference'),
            models.UniqueConstraint(fields=['operation', 'statement'], condition=models.Q(operation__isnull=False),
                                    name='biz_statement_operation'),
            models.CheckConstraint(condition=~(models.Q(operation__isnull=False) & models.Q(payment__isnull=False)),
                                   name='biz_statement_one_movement'),
        ]


class PosCheckout(models.Model):
    """Durable local checkout identity, retained even when the browser loses its reply."""
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    company=models.ForeignKey('core.Company',on_delete=models.PROTECT,related_name='+')
    user=models.ForeignKey(dj_settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='+')
    treasury=models.ForeignKey('treasury.Treasury',on_delete=models.PROTECT,related_name='+')
    request_key=models.CharField(max_length=64)
    request_hash=models.CharField(max_length=64)
    document=models.ForeignKey('business.Document',null=True,on_delete=models.PROTECT,related_name='+')
    change=models.PositiveBigIntegerField(default=0)
    created_at=models.DateTimeField(default=timezone.now)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['company','request_key'],name='uniq_pos_checkout_key')]
