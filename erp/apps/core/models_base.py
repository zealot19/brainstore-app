"""Conventions communes à toutes les tables métier.

- PK UUID (indispensable à la synchronisation hors-ligne : pas de collision entre sites)
- company (multi-société), created/updated at/by, version (verrou optimiste)
- suppression logique : `objects` masque les lignes supprimées, `all_objects` les voit
"""
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core import context


class LiveQuerySet(models.QuerySet):
    def for_company(self, company):
        return self.filter(company=company)

    def soft_delete(self):
        """Suppression logique en masse. On passe par save() ligne à ligne (et non
        `.update()`, qui contournerait les signaux) pour que la synchro (CDC) capture
        chaque changement."""
        n = 0
        for obj in self:
            obj.is_deleted = True
            obj.deleted_at = timezone.now()
            obj.save(update_fields=["is_deleted", "deleted_at", "updated_at", "version"])
            n += 1
        return n


class LiveManager(models.Manager.from_queryset(LiveQuerySet)):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class AllManager(models.Manager.from_queryset(LiveQuerySet)):
    pass


class BaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.PROTECT, related_name="+",
                                verbose_name="Société")
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, editable=False,
                                   on_delete=models.SET_NULL, related_name="+")
    updated_at = models.DateTimeField(auto_now=True)
    updated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, editable=False,
                                   on_delete=models.SET_NULL, related_name="+")
    version = models.PositiveIntegerField(default=1, editable=False)
    is_deleted = models.BooleanField(default=False, editable=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True, editable=False)

    objects = LiveManager()
    all_objects = AllManager()

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        user = context.get_user()
        uid = getattr(user, "pk", None) if user is not None else None
        if self._state.adding:
            if not self.company_id:
                c = context.get_company()
                if c is not None:
                    self.company = c
            if uid and not self.created_by_id:
                self.created_by_id = uid
        else:
            self.version = (self.version or 0) + 1
            uf = kwargs.get("update_fields")
            if uf is not None:
                kwargs["update_fields"] = set(uf) | {"version", "updated_at", "updated_by"}
        if uid:
            self.updated_by_id = uid
        super().save(*args, **kwargs)

    def soft_delete(self):
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])
