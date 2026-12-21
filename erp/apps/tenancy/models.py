"""Central directory: scalar IDs deliberately avoid cross-database relations."""
import uuid

from django.db import models
from django.utils import timezone


class Tenant(models.Model):
    class Status(models.TextChoices):
        PROVISIONING = "PROVISIONING", "Provisioning"
        READY = "READY", "Ready"
        SUSPENDED = "SUSPENDED", "Suspended"
        FAILED = "FAILED", "Failed"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=200)
    database_alias = models.CharField(max_length=80, unique=True)
    company_code = models.CharField(max_length=20, unique=True, null=True, blank=True)
    requested_modules = models.JSONField(default=list, blank=True)
    cache_epoch = models.PositiveBigIntegerField(default=0)
    company_id = models.UUIDField(unique=True)
    owner_id = models.UUIDField(null=True, blank=True)
    country_code = models.CharField(max_length=2, default="CM")
    country_version = models.CharField(max_length=40, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PROVISIONING)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class PlatformAuthority(models.Model):
    """One designated General Administrator, referring to a control IAM user."""
    id = models.PositiveSmallIntegerField(primary_key=True, default=1, editable=False)
    user_id = models.UUIDField(unique=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        constraints = [models.CheckConstraint(condition=models.Q(id=1), name="one_platform_authority")]


class ProvisioningJob(models.Model):
    """Durable phases with short control transactions and an expiring worker lease."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.OneToOneField(Tenant, on_delete=models.PROTECT, related_name="provisioning_job")
    request_key = models.UUIDField(unique=True)
    actor_id = models.UUIDField()
    payload = models.JSONField()
    status = models.CharField(max_length=12, default="QUEUED")
    phase = models.CharField(max_length=24, default="QUEUED")
    completed_phases = models.JSONField(default=list, blank=True)
    lease_token = models.UUIDField(null=True, blank=True)
    lease_expires_at = models.DateTimeField(null=True, blank=True)
    attempts = models.PositiveIntegerField(default=0)
    last_error = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)


class OwnerInvitation(models.Model):
    """The reusable record contains a digest; raw one-use proof is never stored."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.PROTECT, related_name="owner_invitations")
    owner_id = models.UUIDField()
    issued_by_id = models.UUIDField()
    token_hash = models.CharField(max_length=64, unique=True)
    status = models.CharField(max_length=12, default="ISSUED")
    expires_at = models.DateTimeField()
    claimed_at = models.DateTimeField(null=True, blank=True)
    used_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)


class SupportSession(models.Model):
    """Central one-use permission for a named, expiring company support visit."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.PROTECT, related_name="support_sessions")
    actor_id = models.UUIDField()
    actor_username = models.CharField(max_length=30)
    reason = models.CharField(max_length=500)
    token_hash = models.CharField(max_length=64, unique=True)
    mfa_generation = models.CharField(max_length=36, blank=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    revoked_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now, editable=False)


class ExportJob(models.Model):
    """Durable native company capture; scalar actor identity spans databases."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.PROTECT, related_name="exports")
    request_key = models.UUIDField(unique=True)
    actor_id = models.UUIDField()
    actor_kind = models.CharField(max_length=12)
    status = models.CharField(max_length=12, default="QUEUED")
    lease_token = models.UUIDField(null=True, blank=True)
    lease_expires_at = models.DateTimeField(null=True, blank=True)
    file_path = models.TextField(blank=True)
    checksum_sha256 = models.CharField(max_length=64, blank=True)
    manifest = models.JSONField(default=dict, blank=True)
    last_error = models.CharField(max_length=160, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    finished_at = models.DateTimeField(null=True, blank=True)


class MigrationActivation(models.Model):
    """Explicit, fenced adoption of one verified unpublished company copy."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.OneToOneField(Tenant, on_delete=models.PROTECT, related_name="migration_activation")
    report_sha256 = models.CharField(max_length=64, unique=True)
    source_fingerprint = models.CharField(max_length=64)
    actor_id = models.UUIDField()
    owner_id = models.UUIDField()
    reason = models.CharField(max_length=500)
    status = models.CharField(max_length=20, default="PREPARING")
    lease_token = models.UUIDField(null=True, blank=True)
    lease_expires_at = models.DateTimeField(null=True, blank=True)
    local_receipt_id = models.UUIDField(null=True, blank=True)
    last_error = models.CharField(max_length=160, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)
