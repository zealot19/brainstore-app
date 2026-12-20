"""Moteur de synchronisation (porté d'ERP-master) + suivi pour l'écran Réplication."""
import uuid
from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone


class ChangeLog(models.Model):
    """Append-only outbox of local row changes (CDC) for multi-instance sync.

    Instance-local infrastructure — never synced itself (hence a plain integer PK).
    `version` (the row's updated_at) drives last-write/master-wins conflict
    resolution; `created_at`/`id` is the local push cursor.
    """
    OP_UPSERT = "upsert"
    OP_DELETE = "delete"
    OP_CHOICES = [(OP_UPSERT, "upsert"), (OP_DELETE, "delete")]

    entity = models.CharField(max_length=100, db_index=True)   # "app_label.modelname"
    object_id = models.UUIDField(db_index=True)
    op = models.CharField(max_length=10, choices=OP_CHOICES)
    payload = models.JSONField(default=dict, blank=True)       # full-row snapshot (upsert)
    version = models.DateTimeField()                            # row updated_at (conflict)
    origin_node = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    synced_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["created_at", "id"]
        indexes = [models.Index(fields=["synced_at", "id"])]

    def __str__(self):
        return f"{self.op} {self.entity}:{self.object_id}"


class SyncCursor(models.Model):
    company=models.OneToOneField("core.Company",null=True,blank=True,on_delete=models.PROTECT,related_name="sync_cursor")
    """Agency-side watermark: last ChangeLog id pulled from the master."""
    pull_cursor = models.BigIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    @classmethod
    def get(cls,company=None):
        obj, _ = cls.objects.get_or_create(company=company)
        return obj


class Site(models.Model):
    company=models.ForeignKey("core.Company",null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    """Site de réplication (agence ou serveur central) — « Bafoussam(2) »."""
    CONNECTED, DISCONNECTED, ERROR = "CONNECTED", "DISCONNECTED", "ERROR"
    STATUS = [(CONNECTED, "Connecté"), (DISCONNECTED, "Déconnecté"), (ERROR, "Erreur")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=40, unique=True)
    name = models.CharField(max_length=60)
    number = models.PositiveSmallIntegerField(default=1)
    url = models.CharField(max_length=200, blank=True)
    is_central = models.BooleanField(default=False)
    status = models.CharField(max_length=12, choices=STATUS, default=DISCONNECTED)
    last_sync_at = models.DateTimeField(null=True, blank=True)
    last_latency_ms = models.PositiveIntegerField(null=True, blank=True)
    last_error = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}({self.number})"


class AgencyPresence(models.Model):
    """Master-side liveness of each agency node (heartbeat)."""
    agency = models.OneToOneField("core.Branch", on_delete=models.CASCADE, related_name="sync_presence")
    last_seen = models.DateTimeField(auto_now=True)


class OnlineBookingJob(models.Model):
    """Relais master → agence pour la réservation en ligne (utilisé par G-Booking)."""
    PENDING, DONE, FAILED, EXPIRED = "pending", "done", "failed", "expired"
    STATUS = [(PENDING, "pending"), (DONE, "done"), (FAILED, "failed"), (EXPIRED, "expired")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    trip_id = models.UUIDField()
    agency = models.ForeignKey("core.Branch", on_delete=models.CASCADE, related_name="online_booking_jobs")
    passenger_name = models.CharField(max_length=150)
    passenger_phone = models.CharField(max_length=30)
    passenger_email = models.EmailField(blank=True)
    payment_method = models.CharField(max_length=20, blank=True)
    payment_phone = models.CharField(max_length=30, blank=True)
    status = models.CharField(max_length=10, choices=STATUS, default=PENDING, db_index=True)
    result = models.JSONField(default=dict, blank=True)
    error = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    class Meta:
        ordering = ["created_at"]

    def save(self, *args, **kwargs):
        if not self.expires_at:
            ttl = getattr(settings, "SYNC_JOB_TIMEOUT", 15) * 2
            self.expires_at = timezone.now() + timedelta(seconds=ttl)
        super().save(*args, **kwargs)


class SyncBatch(models.Model):
    company=models.ForeignKey("core.Company",null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    branch=models.ForeignKey("core.Branch",null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    """Journal « Derniers lots » de l'écran Réplication."""
    SEND, RECEIVE = "SEND", "RECEIVE"
    DIRECTIONS = [(SEND, "Envoi"), (RECEIVE, "Réception")]
    RUNNING, SUCCESS, PARTIAL, FAILED = "RUNNING", "SUCCESS", "PARTIAL", "FAILED"
    STATUS = [(RUNNING, "En cours"), (SUCCESS, "Succès"), (PARTIAL, "Partiel"), (FAILED, "Échec")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    direction = models.CharField(max_length=8, choices=DIRECTIONS)
    started_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)
    ops_count = models.PositiveIntegerField(default=0)
    ops_ok = models.PositiveIntegerField(default=0)
    ops_error = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=8, choices=STATUS, default=RUNNING)
    error = models.TextField(blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                             related_name="+")

    class Meta:
        ordering = ["-started_at"]

    @property
    def status_text(self):
        if self.status == self.PARTIAL:
            return f"Partiel · {self.ops_error} erreur(s)"
        return self.get_status_display()


class SyncConflict(models.Model):
    company=models.ForeignKey("core.Company",null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    branch=models.ForeignKey("core.Branch",null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    fingerprint=models.CharField(max_length=64,blank=True,default='')
    resolved_at=models.DateTimeField(null=True,blank=True)
    resolved_by=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.PROTECT,related_name='+')
    resolution_reason=models.CharField(max_length=500,blank=True)
    REMOTE_WINS, LOCAL_WINS, MANUAL = "REMOTE_WINS", "LOCAL_WINS", "MANUAL"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    batch = models.ForeignKey(SyncBatch, null=True, on_delete=models.SET_NULL, related_name="conflicts")
    entity = models.CharField(max_length=100)
    object_id = models.CharField(max_length=40)
    local_version = models.DateTimeField(null=True)
    remote_version = models.DateTimeField(null=True)
    resolution = models.CharField(max_length=12, default=LOCAL_WINS)
    details = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    @property
    def entity_label(self):
        return {'business.stocklot':'Lot de stock','business.stockmove':'Mouvement de stock',
                'business.stockcount':'Inventaire','business.transformation':'Transformation'}.get(self.entity,self.entity)

    class Meta:
        constraints=[models.UniqueConstraint(fields=['fingerprint'],condition=~models.Q(fingerprint=''),name='uniq_sync_conflict_fingerprint')]


class SyncPeer(models.Model):
    """Locally provisioned replica identity; the raw bearer credential is never stored."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey('core.Company', on_delete=models.PROTECT, related_name='sync_peers')
    branch = models.ForeignKey('core.Branch', on_delete=models.PROTECT, related_name='sync_peers')
    node_id = models.CharField(max_length=100, unique=True)
    token_digest = models.CharField(max_length=64, unique=True, editable=False)
    read_entities = models.JSONField(default=list, blank=True)
    write_entities = models.JSONField(default=list, blank=True)
    expires_at = models.DateTimeField()
    revoked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['branch'], condition=models.Q(revoked_at__isnull=True), name='uniq_live_peer_branch')]

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.branch_id and self.company_id and self.branch.company_id != self.company_id:
            raise ValidationError('Peer branch must belong to its company.')
        for field in ('read_entities', 'write_entities'):
            value = getattr(self, field)
            if not isinstance(value, list) or any(not isinstance(v, str) for v in value):
                raise ValidationError({field: 'An explicit list of model labels is required.'})
        if not set(self.write_entities).issubset(self.read_entities):
            raise ValidationError('Writable entities must also be readable.')


class RejectedStockAttempt(models.Model):
    fingerprint=models.CharField(primary_key=True,max_length=64)
    conflict=models.ForeignKey(SyncConflict,on_delete=models.PROTECT,related_name='rejected_attempts')
    created_at=models.DateTimeField(default=timezone.now)
