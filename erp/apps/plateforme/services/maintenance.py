"""Maintenance (tableau de bord) : vider le cache, les logs techniques, les brouillons.
« Vider les logs » ne touche JAMAIS l'Historique (audit_event)."""
import pickle
import time
from datetime import timedelta
from pathlib import Path

from django.conf import settings
from apps.tenancy.storage import log_root
from django.core.cache import cache
from django.utils import timezone

from apps.audit.services import emit
from apps.core.models import Draft
from apps.plateforme.models import MaintenanceRun


def cache_size():
    store = getattr(cache, "_cache", None)
    if not isinstance(store, dict):
        return 0, 0
    try:
        from apps.tenancy.context import current_scope
        scope = current_scope()
        values = list(store.values())
        if scope is not None and scope.mode == "tenant":
            prefix = cache.make_key("")
            values = [value for key, value in store.items() if str(key).startswith(prefix)]
        return sum(len(v) if isinstance(v, (bytes, bytearray)) else len(pickle.dumps(v)) for v in values), len(values)
    except Exception:
        return 0, 0


def log_files(older_than_days=None):
    root = log_root()
    if not root.exists():
        return []
    limit = time.time() - older_than_days * 86400 if older_than_days is not None else None
    return [p for p in root.rglob("*") if p.is_file() and (limit is None or p.stat().st_mtime < limit)]


def logs_size():
    return sum(p.stat().st_size for p in log_files())


def old_drafts(company):
    from apps.messagerie.models import InternalMessage, MailMessage
    d = Draft.objects.filter(company=company, updated_at__lt=timezone.now() - timedelta(days=30))
    m = MailMessage.objects.filter(account__company=company, folder="DRAFTS",
                                   sent_at__lt=timezone.now() - timedelta(days=90))
    i = InternalMessage.objects.filter(company=company, is_draft=True,
                                       sent_at__lt=timezone.now() - timedelta(days=90))
    return d, m, i


def drafts_count(company):
    from apps.messagerie.models import InternalMessage, MailMessage
    return (Draft.objects.filter(company=company).count()
            + MailMessage.objects.filter(account__company=company, folder="DRAFTS").count()
            + InternalMessage.objects.filter(company=company, is_draft=True).count())


def clear_cache(company, user):
    from apps.tenancy.context import current_scope, database_alias, TenantContextError
    database_alias()
    scope = current_scope()
    if scope is not None and scope.mode != "tenant":
        raise TenantContextError("Company maintenance cannot clear the platform cache")
    size, n = cache_size()
    if scope is not None and scope.mode == "tenant":
        from apps.tenancy.cache import invalidate_company_cache
        invalidate_company_cache(company.pk)
    else:
        cache.clear()
    MaintenanceRun.objects.create(company=company, kind="CACHE", freed_bytes=size, items=n, user=user)
    emit("ADMIN", "maintenance", "delete", label="Cache vidé", response={"freed_bytes": size, "items": n})
    return size, n


def clear_logs(company, user):
    files = log_files(older_than_days=7)
    size = 0
    for p in files:
        try:
            size += p.stat().st_size
            p.unlink()
        except OSError:
            pass
    MaintenanceRun.objects.create(company=company, kind="LOGS", freed_bytes=size, items=len(files), user=user)
    emit("ADMIN", "maintenance", "delete", label="Logs techniques vidés", response={"freed_bytes": size})
    return size, len(files)


def clear_drafts(company, user):
    d, m, i = old_drafts(company)
    n = d.count() + m.count() + i.count()
    d.delete()
    m.delete()
    for x in i:
        x.delete()
    MaintenanceRun.objects.create(company=company, kind="DRAFTS", items=n, user=user)
    emit("ADMIN", "maintenance", "delete", label="Brouillons vidés", response={"items": n})
    return 0, n
