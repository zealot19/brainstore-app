"""Surveillance › Historique (journal d'audit, lecture seule)."""
import csv
import io
from datetime import datetime, time

from django.core.paginator import Paginator
from django.http import HttpResponse
from django.shortcuts import render
from django.utils import timezone

from apps.audit.models import AuditEvent
from apps.iam.decorators import require_priv
from apps.iam.models import User
from apps.plateforme.models import InstalledModule


def _filtered(request):
    qs = AuditEvent.objects.filter(company=request.company).select_related("trigger")
    g = request.GET
    if g.get("st"):
        qs = qs.filter(status=g["st"])
    if g.get("mod"):
        qs = qs.filter(module_code=g["mod"])
    if g.get("user"):
        qs = qs.filter(username=g["user"])
    tz = timezone.get_current_timezone()
    for key, op, t in (("from", "gte", time.min), ("to", "lte", time.max)):
        if g.get(key):
            try:
                d = datetime.strptime(g[key], "%Y-%m-%d").date()
                qs = qs.filter(**{f"at__{op}": timezone.make_aware(datetime.combine(d, t), tz)})
            except ValueError:
                pass
    q = g.get("q", "").strip()
    if q:
        from django.db.models import Q
        qs = qs.filter(Q(label__icontains=q) | Q(action__icontains=q) | Q(username__icontains=q) |
                       Q(url__icontains=q) | Q(function__icontains=q) | Q(object_id__icontains=q))
    return qs


@require_priv("ADMIN.historique.read")
def history(request):
    qs = _filtered(request)
    page = Paginator(qs, 15).get_page(request.GET.get("page", 1))
    params = {k: v for k, v in request.GET.items() if k != "page"}
    return render(request, "audit/history.html", {
        "page": page, "params": params, "g": request.GET,
        "modules": InstalledModule.objects.filter(company=request.company),
        "users": User.all_objects.filter(company=request.company).order_by("username"),
        "page_range": list(page.paginator.get_elided_page_range(page.number, on_each_side=3, on_ends=1)),
        "can_export": request.user.has_priv("ADMIN.historique.export")})


def _safe(v):
    s = "" if v is None else str(v)
    return "'" + s if s[:1] in ("=", "+", "-", "@") else s


@require_priv("ADMIN.historique.export")
def export(request):
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";")
    w.writerow(["ID", "Date", "Libellé", "Serveur", "Utilisateur", "Module", "Action", "Fonction", "Statut", "Envoi",
                "Réception", "URL", "Navigateur", "IP"])
    n = 0
    for e in _filtered(request)[:50000]:
        w.writerow([e.pk, timezone.localtime(e.at).strftime("%d/%m/%Y %H:%M:%S"), _safe(e.label), _safe(e.site_name),
                    _safe(e.username), e.module_code, e.action, e.function, e.get_status_display(),
                    e.get_replication_out_display(), e.get_replication_in_display(), _safe(e.url), _safe(e.user_agent), e.ip or ""])
        n += 1
    from apps.audit.services import emit
    emit("ADMIN", "historique", "export", label=f"Historique exporté · {n} événement(s)")
    resp = HttpResponse("﻿" + buf.getvalue(), content_type="text/csv; charset=utf-8")
    resp["Content-Disposition"] = f'attachment; filename="historique-{timezone.localdate():%Y%m%d}.csv"'
    return resp
