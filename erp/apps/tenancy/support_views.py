"""Intentional support entry; the proof stays in fragment/sensitive POST only."""
import logging
from django.contrib import messages
from django.contrib.auth import login, logout
from django.core.exceptions import ValidationError
from django.db import DatabaseError
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_POST

from apps.core.models import SupportAccess
from apps.iam.services import sessions
from apps.tenancy import db as transaction
from .context import current_scope, TenantScope, tenant_scope
from .control_views import general_only
from .forms import SupportIssueForm, SupportEntryForm
from .models import Tenant, SupportSession
from .support import close_failed_claim, open_support_session, claim_support_session, current_support, revoke_support_session

log = logging.getLogger(__name__)


def private(response):
    response["Cache-Control"] = "no-store"
    response["Referrer-Policy"] = "same-origin"
    return response


@general_only
def support_issue(request, pk):
    tenant = get_object_or_404(Tenant, pk=pk, status=Tenant.Status.READY)
    form = SupportIssueForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        try:
            raw = open_support_session(request.user, tenant, **form.cleaned_data)
        except ValidationError as error:
            form.add_error(None, "; ".join(error.messages))
        else:
            link = request.build_absolute_uri(f"/{tenant.slug}/assistance/entrer/")+"#"+raw
            return private(render(request, "tenancy/support_link.html", {"tenant": tenant, "support_link": link}))
    visits = SupportSession.objects.filter(tenant=tenant).order_by("-created_at")[:10]
    return private(render(request, "tenancy/support_issue.html", {"tenant": tenant, "form": form, "visits": visits, "now": timezone.now()}))


@general_only
@require_POST
def support_revoke(request, pk):
    visit = get_object_or_404(SupportSession, pk=pk)
    try:
        revoke_support_session(request.user, pk)
    except ValidationError as error:
        messages.error(request, "; ".join(error.messages))
    return redirect("platform-company-support", pk=visit.tenant_id)


@sensitive_post_parameters("support_token")
def support_enter(request):
    scope = current_scope()
    if scope is None or scope.mode != "tenant":
        raise Http404
    form = SupportEntryForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        try:
            access = claim_support_session(form.cleaned_data["support_token"])
        except ValidationError as error:
            form.add_error(None, "; ".join(error.messages))
        else:
            try:
                previous = sessions.current(request)
                if previous is not None:
                    sessions.end_session(previous, "LOGOUT")
                logout(request)
                login(request, access.user, backend="apps.tenancy.support_backend.SupportBackend")
                session = sessions.start_session(request, access.user, access.user.default_branch)
                access.app_session_id = session.pk
                access.save(update_fields=["app_session_id"])
                request.session["support_access_id"] = str(access.pk)
                if access.user.default_branch_id:
                    request.session["branch_id"] = str(access.user.default_branch_id)
            except Exception:
                close_failed_claim(access.central_session_id)
                raise
            return private(redirect("home"))
    return private(render(request, "tenancy/support_enter.html", {"form": form}))


@require_POST
def support_end(request):
    access = current_support()
    if access is None or access.user_id != getattr(request.user, "pk", None):
        raise Http404
    with transaction.atomic():
        SupportAccess.objects.filter(pk=access.pk).update(revoked_at=timezone.now())
        sessions.end_user_sessions(access.user, "LOGOUT")
        from apps.audit.services import emit
        if emit("ADMIN", "utilisateurs", "support_end", user=access.user, company=access.user.company,
                security=True, label="Fin de l'assistance temporaire") is None:
            raise ValidationError("Audit indisponible : réessayez de fermer l'assistance.")
    try:
        with tenant_scope(TenantScope.control()), transaction.atomic():
            SupportSession.objects.filter(pk=access.central_session_id).update(revoked_at=timezone.now())
    except DatabaseError:
        log.warning("Support termination directory acknowledgement pending: %s", access.central_session_id)
    logout(request)
    return private(redirect("iam:login"))
