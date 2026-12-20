"""Surveillance › Réplication : état, test de connexion, envoi (push), réception (pull)."""
from django.urls import path, reverse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from apps.audit.services import emit
from apps.iam.decorators import require_priv
from apps.sync import services
from apps.ui.crud import done, fail


@require_priv("ADMIN.replication.read")
def replication(request):
    st = services.status(request.company,request.user)
    return render(request, "sync/replication.html", {"st": st, "s": request.company.settings,
                                                      "can": {k: request.user.has_priv(f"ADMIN.replication.{k}")
                                                              for k in ("connect", "push", "pull", "review")}})


@require_POST
@require_priv("ADMIN.replication.connect")
def test(request):
    site = services.test_connection(request.company)
    emit("ADMIN", "replication", "update", label=f"Test de connexion au serveur central : {site.get_status_display()}",
         status="SUCCESS" if site.status == site.CONNECTED else "ERROR", response={"error": site.last_error})
    url = reverse("sync-ui:replication")
    if site.status == site.CONNECTED:
        return done(request, url, f"Serveur joignable · latence {site.last_latency_ms} ms", "bolt")
    return fail(request, site.last_error or "Serveur injoignable", url)


def _run(request, fn, label):
    url = reverse("sync-ui:replication")
    try:
        b = fn(request.company, request.user)
    except services.SyncUnavailable as e:
        return fail(request, str(e), url)
    emit("ADMIN", "replication", "update", label=f"{label} : {b.ops_ok}/{b.ops_count} opération(s)",
         status="SUCCESS" if b.status != b.FAILED else "ERROR", response={"status": b.status, "error": b.error})
    if b.status == b.FAILED:
        return fail(request, f"{label} en échec : {b.error}", url)
    return done(request, url, f"{label} terminé · {b.ops_ok} opération(s)" + (f" · {b.ops_error} erreur(s)" if b.ops_error else ""),
                "up" if b.direction == b.SEND else "down")


@require_POST
@require_priv("ADMIN.replication.push")
def push(request):
    return _run(request, services.push, "Envoi")


@require_POST
@require_priv("ADMIN.replication.pull")
def pull(request):
    return _run(request, services.pull, "Réception")


app_name = "sync-ui"
urlpatterns = [
    path("surveillance/replication/", replication, name="replication"),
    path("surveillance/replication/tester/", test, name="test"),
    path("surveillance/replication/exporter/", push, name="push"),
    path("surveillance/replication/importer/", pull, name="pull"),
]


def _conflict(request,pk):
    from django.shortcuts import get_object_or_404
    from apps.sync.models import SyncConflict
    from apps.transport.scope import all_branches
    qs=SyncConflict.objects.filter(company=request.company)
    if not all_branches(request.user):qs=qs.filter(branch__in=request.user.branches.all())
    return get_object_or_404(qs,pk=pk)


@require_priv('ADMIN.replication.read','ADMIN.replication.review')
def conflict_json(request,pk):
    from django.http import JsonResponse
    obj=_conflict(request,pk)
    event=emit('ADMIN','replication','export',obj=obj,company=obj.company,user=request.user,force=True,label='Export des tentatives de stock')
    if event is None:return JsonResponse({'detail':'Audit indisponible : export annulé.'},status=503)
    response=JsonResponse({'id':str(obj.pk),'company_id':str(obj.company_id),'branch_id':str(obj.branch_id),
        'entity':obj.entity,'object_id':obj.object_id,'created_at':obj.created_at,'details':obj.details,
        'resolved_at':obj.resolved_at,'resolution_reason':obj.resolution_reason},json_dumps_params={'ensure_ascii':False})
    response['Content-Disposition']='attachment; filename="stock-conflict-'+str(obj.pk)+'.json"'
    return response


@require_POST
@require_priv('ADMIN.replication.read','ADMIN.replication.review')
def reject_conflict(request,pk):
    from apps.sync.conflicts import reject_stock_attempts
    from apps.core.errors import BusinessError
    obj=_conflict(request,pk);target=reverse('sync-ui:replication')
    if request.POST.get('confirmed')!='1':return fail(request,'Confirmez le contrôle du stock physique et des pièces associées.',target)
    try:reject_stock_attempts(obj,request.user,request.POST.get('reason',''))
    except BusinessError as error:return fail(request,error.message,target)
    return done(request,target,'Décision enregistrée. Les tentatives rejetées restent conservées pour audit.')


urlpatterns += [
    path('surveillance/replication/conflits/<uuid:pk>/',conflict_json,name='conflict'),
    path('surveillance/replication/conflits/<uuid:pk>/rejeter/',reject_conflict,name='reject-conflict'),
]
