"""Queue for the offline agencies the online changes made while capture was off."""
from datetime import timedelta

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db.models import ForeignKey

from apps.sync import capture, membership
from apps.sync.models import ChangeLog, SyncPeer


def backfill(since=None):
    """Record an upsert for every syncable row changed since the oldest active
    agency was paired; its bootstrap snapshot already holds anything older.
    Agencies skip rows they already hold at the same version."""
    peers = SyncPeer.objects.filter(revoked_at__isnull=True)
    if since is None:
        oldest = peers.order_by("created_at").values_list("created_at", flat=True).first()
        if oldest is None:
            return 0
        since = oldest - timedelta(minutes=10)
    count = 0
    for model in membership.syncable_models():
        rows = model._base_manager.all()
        if any(f.name == "updated_at" for f in model._meta.concrete_fields):
            rows = rows.filter(updated_at__gte=since)
        for instance in rows.iterator():
            if capture.record_change(instance, ChangeLog.OP_UPSERT) is not None:
                count += 1
    for through in membership.syncable_m2m_throughs():
        fks = [f for f in through._meta.concrete_fields if isinstance(f, ForeignKey)]
        if len(fks) != 2:
            continue
        for row in through._default_manager.all().iterator():
            ids = {f.attname: str(getattr(row, f.attname)) for f in fks}
            if capture.record_m2m(through, ids, ChangeLog.OP_UPSERT) is not None:
                count += 1
    return count


class Command(BaseCommand):
    help = "Re-send to the paired agencies every online change made since they were paired."

    def add_arguments(self, parser):
        parser.add_argument("--tenant", help="Only this company slug.")

    def handle(self, *args, **options):
        if getattr(settings, "NODE_ROLE", "master") != "master" or not getattr(settings, "SYNC_ENABLED", False):
            raise CommandError("Run on the platform with SYNC_ENABLED.")
        if getattr(settings, "SAAS_ENABLED", False):
            from apps.tenancy.workers import for_each_tenant
            total = sum(value or 0 for value in for_each_tenant(lambda _tenant=None: backfill(),
                                                                  slug=options.get("tenant")))
        else:
            total = backfill()
        self.stdout.write(f"{total} change(s) queued for the agencies")
