"""Points d'accès inter-instances (jeton porteur SYNC_TOKEN), sans DRF."""
import json
import logging

from django.conf import settings
from django.core.exceptions import BadRequest, PermissionDenied, ValidationError
from apps.tenancy import db as transaction
from django.http import JsonResponse
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

from apps.sync.apply import apply_change
from apps.sync.conflicts import STOCK_ENTITIES,StockBatchConflict,batch_conflict,retain_conflicts
from apps.sync.models import ChangeLog
from apps.sync.schema import schema_fingerprint
from apps.sync.security import authenticate_peer, authorize_entry, readable_entry, scoped_snapshot
from apps.sync.serializers import entry_to_dict

log = logging.getLogger(__name__)
_PULL_BATCH = 500


def peer_view(fn):
    """A scoped, unexpired credential and matching schema are both mandatory."""
    def wrapped(request, *a, **kw):
        peer = authenticate_peer(request)
        if peer is None:
            return JsonResponse({"detail": "Jeton de synchronisation invalide ou révoqué."}, status=401)
        if getattr(settings, 'NODE_ROLE', 'master') != 'master':
            return JsonResponse({"detail": "Point d'accès réservé au serveur central."}, status=403)
        if request.headers.get("X-Schema-Version", "") != schema_fingerprint():
            return JsonResponse({"detail": "Schéma incompatible entre instances."}, status=409)
        request.sync_peer = peer
        if int(request.META.get('CONTENT_LENGTH') or 0) > 4 * 1024 * 1024:
            return JsonResponse({"detail": "Lot trop volumineux."}, status=413)
        try:
            with transaction.atomic():
                from apps.agency.replication_policy import authorize_cloud_sync
                authorize_cloud_sync(peer)
                return fn(request, *a, **kw)
        except StockBatchConflict as error:
            retain_conflicts(error)
            return JsonResponse({'detail':'Conflit de stock : lot conservé en attente de réconciliation.','failed':error.batch_size},status=409)
        except PermissionDenied:
            return JsonResponse({"detail": "Ce pair ne peut pas accéder à ces données."}, status=403)
        except (ValidationError, ValueError, TypeError):
            return JsonResponse({"detail": "Données de synchronisation invalides."}, status=400)
    wrapped.__name__ = fn.__name__
    return csrf_exempt(wrapped)


def _body(request):
    try:
        data = json.loads(request.body.decode() or "{}")
    except ValueError:
        raise BadRequest("Corps JSON invalide.")
    if not isinstance(data, dict):
        raise BadRequest("Un objet JSON est requis.")
    return data


def _relog(entry):
    """Ré-journalise sur le master un changement appliqué depuis une agence, en
    conservant son origin_node → disponible au pull pour LES AUTRES agences."""
    ChangeLog.objects.create(
        entity=entry["entity"], object_id=entry["object_id"], op=entry["op"],
        payload=entry.get("payload") or {},
        version=parse_datetime(entry["version"]) if entry.get("version") else timezone.now(),
        origin_node=entry.get("origin_node") or "",
    )


@require_GET
@peer_view
def ping(request):
    return JsonResponse({"ok": True, "node": settings.NODE_ID, "role": settings.NODE_ROLE,
                         "time": timezone.now().isoformat()})


@require_POST
@peer_view
def push(request):
    changes = _body(request).get("changes", [])
    if not isinstance(changes, list) or any(not isinstance(entry, dict) for entry in changes):
        raise BadRequest("La liste des changements est invalide.")
    if len(changes) > _PULL_BATCH:
        raise BadRequest("Lot limité à 500 changements.")
    applied = failed = 0
    for entry in changes:
        authorize_entry(request.sync_peer, entry, writing=True)
        try:
            with transaction.atomic():
                outcome=apply_change(entry)
                if outcome=='conflict':raise batch_conflict(entry,changes)
                if outcome == "applied":
                    _relog(entry)   # fan-out vers les autres agences
                    applied += 1
        except StockBatchConflict:raise
        except Exception:      # une entrée défaillante ne doit pas bloquer le lot
            failed += 1
            log.exception("sync push apply failed: %s", entry.get("entity"))
    return JsonResponse({"received": len(changes), "applied": applied, "failed": failed})


@require_GET
@peer_view
def pull(request):
    try:
        since = int(request.GET.get("since", 0))
    except (TypeError, ValueError):
        since = 0
    node = request.sync_peer.node_id
    window = list(ChangeLog.objects.filter(id__gt=since).order_by("id")[:_PULL_BATCH])
    cursor = window[-1].id if window else since
    entries = [entry_to_dict(c) for c in window if c.origin_node != node and readable_entry(request.sync_peer, entry_to_dict(c))]
    for entry in entries:
        if entry["entity"] == "core.companysettings":entry["payload"].pop("replication_secret_enc", None)
    return JsonResponse({"changes": entries, "cursor": cursor})


@require_GET
@peer_view
def snapshot(request):
    entries = scoped_snapshot(request.sync_peer)
    cursor = ChangeLog.objects.order_by("-id").values_list("id", flat=True).first() or 0
    return JsonResponse({"changes": entries, "cursor": cursor})


@require_POST
@peer_view
def heartbeat(request):
    from apps.sync.presence import touch
    agency_id = _body(request).get("agency_id")
    if not agency_id:
        return JsonResponse({"detail": "agency_id requis."}, status=400)
    if str(agency_id) != str(request.sync_peer.branch_id):raise PermissionDenied
    touch(agency_id)
    return JsonResponse({"ok": True})


@require_GET
@peer_view
def jobs_poll(request):
    from apps.sync.models import OnlineBookingJob
    agency_id = request.GET.get("agency_id")
    if not agency_id:
        return JsonResponse({"detail": "agency_id requis."}, status=400)
    if str(agency_id) != str(request.sync_peer.branch_id):raise PermissionDenied
    jobs = OnlineBookingJob.objects.filter(agency_id=agency_id, status=OnlineBookingJob.PENDING,
                                           expires_at__gt=timezone.now())
    return JsonResponse({"jobs": [{
        "id": str(j.id), "trip_id": str(j.trip_id), "passenger_name": j.passenger_name,
        "passenger_phone": j.passenger_phone, "passenger_email": j.passenger_email,
        "payment_method": j.payment_method, "payment_phone": j.payment_phone} for j in jobs]})


@require_POST
@peer_view
def jobs_result(request):
    from apps.sync.models import OnlineBookingJob
    data = _body(request)
    job = OnlineBookingJob.objects.select_for_update().filter(id=data.get("job_id"), agency_id=request.sync_peer.branch_id).first()
    if not job:
        return JsonResponse({"detail": "Tâche introuvable."}, status=404)
    if data.get("status") not in (OnlineBookingJob.DONE, OnlineBookingJob.FAILED):
        return JsonResponse({"detail": "statut invalide."}, status=400)
    if job.status != OnlineBookingJob.PENDING:
        if job.status == data["status"] and job.result == (data.get("result") or {}):return JsonResponse({"ok": True})
        return JsonResponse({"detail": "Tâche déjà terminée."}, status=409)
    if job.expires_at <= timezone.now():return JsonResponse({"detail": "Tâche expirée."}, status=409)
    job.status = data["status"]
    job.result = data.get("result") or {}
    job.error = data.get("error") or ""
    job.save(update_fields=["status", "result", "error"])
    return JsonResponse({"ok": True})
