"""General Administrator tasks use central metadata and explicit services only."""
from datetime import timedelta
from functools import wraps
import uuid

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.tenancy import db as transaction
from .authorization import require_general_admin
from .countries import country_profile
from .forms import CompanyProvisionForm
from .invitations import issue_owner_invite
from .models import OwnerInvitation, ProvisioningJob, Tenant
from .provisioning import provision_company


def general_only(view):
    @login_required
    @wraps(view)
    def guarded(request, *args, **kwargs):
        require_general_admin(request.user)
        return view(request, *args, **kwargs)
    return guarded


@general_only
def companies(request):
    page = Paginator(Tenant.objects.select_related("provisioning_job").order_by("-created_at"), 50).get_page(request.GET.get("page"))
    from apps.core.services.company import settings_for
    return render(request, "tenancy/companies.html", {"page": page,
                  "mfa_required": settings_for(request.user.company).require_mfa})


@general_only
@require_POST
def platform_mfa(request):
    """Two-step verification for the platform's own privileged accounts; off by default."""
    from apps.audit.services import emit
    from apps.core.services.company import settings_for
    with transaction.atomic():
        current = settings_for(request.user.company)
        current.require_mfa = request.POST.get("required") == "1"
        current.save(update_fields=["require_mfa"])
        emit("ADMIN", "institutions", "attrib", obj=request.user, user=request.user, company=request.user.company,
             security=True, label="Vérification en deux étapes de la plateforme : "
             + ("obligatoire" if current.require_mfa else "facultative"))
    messages.success(request, "Opération enregistrée.")
    return redirect("platform-home")


@general_only
def company_new(request):
    form = CompanyProvisionForm(request.POST if request.method == "POST" else None)
    key = request.POST.get("request_key") or str(uuid.uuid4())
    if request.method == "POST" and form.is_valid():
        try:
            job = provision_company(request.user, request.POST, key)
        except ValidationError as error:
            if hasattr(error, "message_dict"):
                for name, reasons in error.message_dict.items():
                    form.add_error(name if name in form.fields else None, reasons)
            else:
                form.add_error(None, error)
        else:
            return redirect("platform-company-job", pk=job.pk)
    return render(request, "tenancy/company_new.html", {"form": form, "request_key": key, "country": country_profile()})


@general_only
def company_job(request, pk):
    job = get_object_or_404(ProvisioningJob.objects.select_related("tenant"), pk=pk)
    latest = OwnerInvitation.objects.filter(tenant=job.tenant).order_by("-created_at").first()
    current_owner = None
    if job.status == "READY":
        from django.db import DatabaseError
        from django.core.exceptions import ObjectDoesNotExist
        from .context import TenantContextError
        from .ownership import owner_summary
        try:
            current_owner = owner_summary(job.tenant)
        except (DatabaseError, TenantContextError, ObjectDoesNotExist):
            pass
    return render(request, "tenancy/company_job.html", {"job": job, "invitation": latest, "current_owner": current_owner,
        "queue_delayed": job.status == "QUEUED" and job.updated_at <= timezone.now() - timedelta(minutes=2)})


@general_only
@require_POST
def company_retry(request, pk):
    with transaction.atomic():
        job = get_object_or_404(ProvisioningJob.objects.select_for_update(), pk=pk)
        expired = job.status == "RUNNING" and job.lease_expires_at and job.lease_expires_at <= timezone.now()
        if job.status == "FAILED" or expired:
            job.status, job.actor_id = "QUEUED", request.user.pk
            job.lease_token = job.lease_expires_at = None
            job.last_error = ""
            job.save()
            Tenant.objects.filter(pk=job.tenant_id).update(status=Tenant.Status.PROVISIONING)
            from apps.audit.services import emit
            emit("ADMIN", "institutions", "retry", company=request.user.company, user=request.user,
                 params={"job_id": str(job.pk)}, label="Création de l'entreprise relancée")
    return redirect("platform-company-job", pk=job.pk)


@general_only
@require_POST
def company_invite(request, pk):
    job = get_object_or_404(ProvisioningJob.objects.select_related("tenant"), pk=pk)
    try:
        raw = issue_owner_invite(job.tenant, request.user)
    except ValidationError as error:
        messages.error(request, "; ".join(error.messages))
        return redirect("platform-company-job", pk=pk)
    link = request.build_absolute_uri(f"/{job.tenant.slug}/activer/") + "#" + raw
    response = render(request, "tenancy/owner_invitation.html", {"job": job, "activation_link": link})
    response["Cache-Control"] = "no-store"
    response["Referrer-Policy"] = "same-origin"
    return response


@general_only
def migration_detail(request,pk):
    from .models import MigrationActivation
    job=get_object_or_404(MigrationActivation.objects.select_related("tenant"),pk=pk)
    current_owner=None
    if job.status=="READY" and job.tenant.status==Tenant.Status.READY:
        from django.db import DatabaseError
        from django.core.exceptions import ObjectDoesNotExist
        from .context import TenantContextError
        from .ownership import owner_summary
        try:
            current_owner=owner_summary(job.tenant)
        except (DatabaseError,TenantContextError,ObjectDoesNotExist):
            pass
    response=render(request,"tenancy/migration_detail.html",{"job":job,"current_owner":current_owner})
    response["Cache-Control"]="private, no-store"
    return response
