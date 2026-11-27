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
    st = services.status(request.company)
    return render(request, "sync/replication.html", {"st": st, "s": request.company.settings,
                                                      "can": {k: request.user.has_priv(f"ADMIN.replication.{k}")
                                                              for k in ("connect", "push", "pull")}})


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
