"""Company export is queued; sensitive files require a fresh password check."""
import uuid
from django import forms
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.http import FileResponse, Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_POST
from apps.iam import mfa
from .context import current_scope, TenantScope, tenant_scope
from .exports import authorize_export, export_company, export_path, _audit
from .keys import recovery_material
from .models import Tenant, ExportJob


class ExportRequestForm(forms.Form):
    password = forms.CharField(label="Votre mot de passe", widget=forms.PasswordInput(attrs={"autocomplete": "current-password", "class": "in", "style": "max-width:320px;display:block;margin:6px 0 12px"}))
    request_key = forms.UUIDField(widget=forms.HiddenInput)


def _private(response):
    response["Cache-Control"] = "private, no-store"
    response["Referrer-Policy"] = "same-origin"
    return response


def _tenant(request, pk=None):
    scope = current_scope()
    if scope is None:
        raise Http404
    if scope.mode == "control":
        tenant = get_object_or_404(Tenant, pk=pk)
    elif scope.mode == "tenant" and pk is None:
        tenant = get_object_or_404(Tenant, pk=scope.tenant_id)
    else:
        raise PermissionDenied
    authorize_export(tenant, request.user)
    return tenant


class ExportAssuranceError(PermissionDenied):
    pass


def _assurance(request, password):
    if not request.user.check_password(password or ""):
        raise ExportAssuranceError("Confirmez votre mot de passe actuel")
    if mfa.requires_mfa(request.user) and not mfa.assured(request):
        raise ExportAssuranceError("Terminez la vérification MFA")


def _base():
    return "tenancy/base.html" if current_scope().mode == "control" else "ui/base.html"


@login_required
@sensitive_post_parameters("password")
def company_exports(request, pk=None):
    tenant = _tenant(request, pk)
    form = ExportRequestForm(request.POST if request.method == "POST" else None,
                             initial={"request_key": uuid.uuid4()})
    if request.method == "POST" and form.is_valid():
        try:
            _assurance(request, form.cleaned_data["password"])
            job = export_company(tenant, request.user, request_key=form.cleaned_data["request_key"])
        except ExportAssuranceError as error:
            form.add_error("password", str(error))
        except ValidationError as error:
            form.add_error(None, "; ".join(error.messages))
        else:
            route = "platform-export-detail" if current_scope().mode == "control" else "company-export-detail"
            return _private(redirect(route, pk=job.pk))
    jobs = ExportJob.objects.filter(tenant=tenant).order_by("-created_at")[:50]
    return _private(render(request, "tenancy/exports.html", {"base_template": _base(), "tenant": tenant, "form": form, "jobs": jobs}))


@login_required
def export_detail(request, pk):
    job = get_object_or_404(ExportJob.objects.select_related("tenant"), pk=pk)
    authorize_export(job.tenant, request.user)
    download_route = "platform-export-download" if current_scope().mode == "control" else "company-export-download"
    return _private(render(request, "tenancy/export_detail.html", {"base_template": _base(), "job": job, "download_route": download_route}))


@login_required
@require_POST
@sensitive_post_parameters("password")
def export_download(request, pk):
    job = get_object_or_404(ExportJob.objects.select_related("tenant"), pk=pk)
    authorize_export(job.tenant, request.user)
    _assurance(request, request.POST.get("password"))
    kind = request.POST.get("kind")
    if kind not in {"package", "recovery"}:
        raise Http404
    path = export_path(job, request.user)
    if kind == "package":
        response = FileResponse(path.open("rb"), as_attachment=True, filename=job.tenant.slug+"-"+job.pk.hex+".bsc")
    else:
        _audit(request.user, job.tenant, "export_recovery_download", export_id=str(job.pk))
        with tenant_scope(TenantScope(job.tenant_id, job.tenant.slug, job.tenant.database_alias)):
            response = HttpResponse(recovery_material(), content_type="application/json")
        response["Content-Disposition"] = 'attachment; filename="'+job.tenant.slug+'-recovery.json"'
    response["X-Content-Type-Options"] = "nosniff"
    return _private(response)
