"""Pilotage de la réplication depuis l'écran Surveillance › Réplication et par
`manage.py sync_once` (boucle ~90 s sur les agences)."""
import time

from django.conf import settings
from apps.tenancy import db as transaction
from apps.tenancy.db import connection
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from apps.sync.apply import apply_change
from apps.sync.client import request_json
from apps.sync.models import ChangeLog, Site, SyncBatch, SyncConflict, SyncCursor
from apps.sync.serializers import entry_to_dict

BATCH = 500


def node_id():
    return getattr(settings, "NODE_ID", "") or getattr(settings, "NODE_ROLE", "")


def is_master():
    return getattr(settings, "NODE_ROLE", "master") != "agency"


def master_endpoint(company=None):
    """URL du master : Paramétrage › Réplication › Adresse, sinon SYNC_MASTER_URL."""
    url = ""
    if company is not None:
        s = getattr(company, "settings", None)
        url = getattr(s, "replication_url", "") or ""
    url = url or getattr(settings, "SYNC_MASTER_URL", "") or ""
    if url and not url.startswith(("http://", "https://")):
        url = "https://" + url
    url = url.rstrip("/")
    if url and not url.endswith("/api/v1"):
        url += "/api/v1"
    return url


def token(company=None):
    from apps.core.crypto import decrypt
    s = getattr(company, "settings", None) if company is not None else None
    t = decrypt(getattr(s, "replication_secret_enc", None)) if s is not None else ""
    return t or getattr(settings, "SYNC_TOKEN", "")


def central_site(company=None):
    s = getattr(company, "settings", None) if company is not None else None
    code = "central-"+company.pk.hex if company is not None else "central"
    site, _ = Site.objects.get_or_create(code=code, defaults={"name": "Serveur central", "is_central": True,"company":company})
    url = master_endpoint(company)
    if url and site.url != url:
        site.url = url
        site.save(update_fields=["url", "updated_at"])
    return site


def _pending_node_rows(company):
    rows = ChangeLog.objects.filter(synced_at__isnull=True, origin_node=node_id()).order_by("id")
    return (row for row in rows.iterator() if not isinstance(row.payload, dict)
            or row.payload.get("company_id") in (None, str(company.pk)))


def outbound_changes(company):
    from types import SimpleNamespace
    from apps.core.models import Branch
    from apps.sync.security import _WRITABLE, readable_entry
    branch_id = getattr(settings, 'NODE_AGENCY_ID', '')
    branch = Branch.objects.filter(pk=branch_id,company=company).first() if branch_id else None
    if branch is None:
        raise SyncUnavailable("NODE_AGENCY_ID doit désigner une agence de cette société.")
    from apps.sync.guard import unsupported_financial_entry
    # Do not separate historical cash/reversal/session legs from incomplete
    # source documents. Keep this node's entire outbound queue for review.
    if any(unsupported_financial_entry(entry_to_dict(row)) for row in _pending_node_rows(company)):
        return iter(())
    peer = SimpleNamespace(company_id=company.pk,branch_id=branch.pk,read_entities=_WRITABLE)
    rows = ChangeLog.objects.filter(synced_at__isnull=True,origin_node=node_id(),entity__in=_WRITABLE).order_by('id')
    return (row for row in rows.iterator() if readable_entry(peer,entry_to_dict(row)))


def pending_summary(company=None):
    """Count retained source evidence even when it cannot pass upload policy.

    An excluded entity is blocked work, never an acknowledgement. Explicit
    foreign-company payloads and other nodes are outside this company's queue.
    Rows without resolvable ownership remain visible for operator review.
    """
    if company is None or is_master():
        return {"total": 0, "uploadable": 0, "blocked": 0}
    total = sum(1 for _ in _pending_node_rows(company))
    try:
        uploadable = sum(1 for row in outbound_changes(company))
    except SyncUnavailable:
        uploadable = 0
    return {"total": total, "uploadable": uploadable, "blocked": max(0, total - uploadable)}


def pending_count(company=None):
    return pending_summary(company)["total"]


def status(company,user=None):
    from django.core.exceptions import PermissionDenied
    if user is not None and (user.company_id!=company.pk or not user.is_active or not user.has_priv('ADMIN.replication.read')):raise PermissionDenied
    from django.db.models import Q
    from apps.transport.scope import all_branches
    site = central_site(company)
    batches=SyncBatch.objects.filter(Q(company=company)|Q(company__isnull=True,user__company=company))
    conflicts=SyncConflict.objects.filter(company=company)
    if user is not None and not all_branches(user):
        branches=user.branches.all()
        batches=batches.filter(branch__in=branches);conflicts=conflicts.filter(branch__in=branches)
    queue = pending_summary(company)
    return {
        "enabled": getattr(settings, "SYNC_ENABLED", False),
        "role": getattr(settings, "NODE_ROLE", "master"),
        "master": is_master(),
        "endpoint": master_endpoint(company),
        "has_token": bool(token(company)),
        "site": site,
        "pending": queue["total"],
        "blocked_count": queue["blocked"],
        "queue_state": "BLOCKED" if queue["blocked"] else "READY",
        "cursor": SyncCursor.get(company).pull_cursor,
        "batches": list(batches[:20]),
        "conflicts": conflicts.filter(resolved_at__isnull=True).count(),
        "conflict_rows":list(conflicts.order_by("-created_at")[:50]),
        "last_sync": site.last_sync_at,
    }


class SyncUnavailable(Exception):
    pass


def _require_peer(company):
    if is_master():
        raise SyncUnavailable("Ce site est le serveur central : ce sont les agences qui envoient et reçoivent.")
    url, tok = master_endpoint(company), token(company)
    if not url or not tok:
        raise SyncUnavailable("Adresse du serveur central ou jeton de synchronisation non configuré.")
    return url, tok


def test_connection(company):
    site = central_site(company)
    try:
        url, tok = _require_peer(company)
        t0 = time.monotonic()
        request_json(f"{url}/sync/ping/", tok, timeout=10)
        site.last_latency_ms = int((time.monotonic() - t0) * 1000)
        site.status, site.last_error = Site.CONNECTED, ""
    except SyncUnavailable as e:
        site.status, site.last_error = Site.DISCONNECTED, str(e)
    except Exception as e:  # réseau, HTTP, schéma…
        site.status, site.last_error = Site.ERROR, _err(e)
    site.save(update_fields=["status", "last_error", "last_latency_ms", "updated_at"])
    return site


def _err(e):
    detail = getattr(e, "reason", None) or getattr(e, "msg", None) or str(e)
    code = getattr(e, "code", None)
    return (f"HTTP {code} · " if code else "") + str(detail)


def _finish(batch, site, ok, err, error=""):
    batch.ops_ok, batch.ops_error = ok, err
    batch.finished_at = timezone.now()
    batch.error = error
    if error and not ok:
        batch.status = SyncBatch.FAILED
    elif err:
        batch.status = SyncBatch.PARTIAL
    else:
        batch.status = SyncBatch.SUCCESS
    batch.save()
    if batch.status != SyncBatch.FAILED:
        site.last_sync_at = batch.finished_at
        site.status = Site.CONNECTED
        site.last_error = ""
    else:
        site.status = Site.ERROR
        site.last_error = error
    site.save(update_fields=["last_sync_at", "status", "last_error", "updated_at"])
    if batch.status == SyncBatch.FAILED:
        from apps.core.services.notifications import notify_admins
        if batch.company_id:
            notify_admins(batch.company, "REPLICATION_ERROR", "Erreur de réplication", error[:500],
                          link="/surveillance/replication/")
    return batch


def push(company, user=None):
    """PUSH : envoie les changements locaux non synchronisés (lots de 500)."""
    url, tok = _require_peer(company)
    site = central_site(company)
    from itertools import islice
    pending = list(islice(outbound_changes(company), BATCH))
    batch = SyncBatch.objects.create(company=company,branch_id=getattr(settings,"NODE_AGENCY_ID","") or None,direction=SyncBatch.SEND, ops_count=len(pending), user=user)
    if not pending:
        return _finish(batch, site, 0, 0)
    try:
        resp = request_json(f"{url}/sync/push/", tok, "POST", {"changes": [entry_to_dict(c) for c in pending]})
    except Exception as e:
        return _finish(batch, site, 0, len(pending), _err(e))
    failed = int(resp.get("failed", 0) or 0)
    # The peer reports a batch-level failure count, not which entries failed.
    # Retry the whole idempotent batch rather than permanently losing failures.
    if not failed:
        ChangeLog.objects.filter(id__in=[c.id for c in pending]).update(synced_at=timezone.now())
    return _finish(batch, site, len(pending) - failed, failed)


def apply_batch(changes, batch=None):
    """Applique un lot tiré du master (FK vérifiées au commit) ; un « skipped »
    (ligne locale plus récente) est consigné comme conflit LOCAL_WINS."""
    from apps.sync.conflicts import STOCK_ENTITIES,batch_conflict,StockBatchConflict,retain_conflicts
    if any(entry.get('entity') in STOCK_ENTITIES for entry in changes):
        try:
            with transaction.atomic():
                for entry in changes:
                    if apply_change(entry)=='conflict':raise batch_conflict(entry,changes)
        except StockBatchConflict as error:
            retain_conflicts(error);return 0,len(changes)
        except Exception:return 0,len(changes)
        return len(changes),0
    ok = err = 0
    for entry in changes:
        try:
            with transaction.atomic():
                r = apply_change(entry)
            ok += 1
            if r == "skipped":
                SyncConflict.objects.create(
                    batch=batch, entity=entry.get("entity", ""), object_id=str(entry.get("object_id", "")),
                    remote_version=parse_datetime(entry["version"]) if entry.get("version") else None,
                    resolution=SyncConflict.LOCAL_WINS, details={"reason": "ligne locale plus récente"})
        except Exception:
            err += 1
    return ok, err


def pull(company, user=None):
    """PULL : tire les changements depuis le curseur et les applique."""
    url, tok = _require_peer(company)
    site = central_site(company)
    cursor = SyncCursor.get(company)
    batch = SyncBatch.objects.create(company=company,branch_id=getattr(settings,"NODE_AGENCY_ID","") or None,direction=SyncBatch.RECEIVE, user=user)
    try:
        resp = request_json(f"{url}/sync/pull/?since={cursor.pull_cursor}&node={node_id()}", tok)
    except Exception as e:
        return _finish(batch, site, 0, 0, _err(e))
    changes = resp.get("changes", [])
    batch.ops_count = len(changes)
    ok, err = apply_batch(changes, batch)
    new_cursor = resp.get("cursor", cursor.pull_cursor)
    if not err and new_cursor != cursor.pull_cursor:
        cursor.pull_cursor = new_cursor
        cursor.save(update_fields=["pull_cursor", "updated_at"])
    return _finish(batch, site, ok, err)


def bootstrap(company=None):
    url, tok = _require_peer(company)
    resp = request_json(f"{url}/sync/snapshot/", tok, timeout=120)
    changes = resp.get("changes", [])
    from apps.sync.conflicts import StockBatchConflict,batch_conflict,retain_conflicts
    try:
        with transaction.atomic():
            with connection.constraint_checks_disabled():
                for entry in changes:
                    if apply_change(entry)=='conflict':raise batch_conflict(entry,changes)
    except StockBatchConflict as error:
        retain_conflicts(error)
        raise SyncUnavailable("Instantané bloqué par un conflit de stock ; réconciliez les tentatives avant de reprendre.") from None
    cursor = SyncCursor.get(company)
    cursor.pull_cursor = resp.get("cursor", 0)
    cursor.save(update_fields=["pull_cursor", "updated_at"])
    return len(changes)
