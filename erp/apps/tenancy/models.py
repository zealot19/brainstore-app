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
    company_id = models.UUIDField(unique=True)
    owner_id = models.UUIDField(null=True, blank=True)
    country_code = models.CharField(max_length=2, default="CM")
    country_version = models.CharField(max_length=40, blank=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PROVISIONING)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
