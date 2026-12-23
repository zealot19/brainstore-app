"""Company-scoped initial owner activation; proof stays out of access-log URLs."""
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.http import Http404
from django.shortcuts import redirect, render
from django.views.decorators.debug import sensitive_post_parameters

from apps.core.errors import BusinessError
from .context import current_scope
from .forms import OwnerActivationForm
from .invitations import accept_owner_invite


@sensitive_post_parameters("activation_token", "password", "confirm")
def owner_activate(request):
    scope = current_scope()
    if scope is None or scope.mode != "tenant":
        raise Http404
    form = OwnerActivationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        try:
            owner = accept_owner_invite(form.cleaned_data["activation_token"], form.cleaned_data["password"])
        except (BusinessError, ValidationError) as error:
            field = getattr(error, "field", None)
            form.add_error(field if field in form.fields else None,
                           getattr(error, "message", None) or "; ".join(error.messages))
        else:
            messages.success(request, f"Compte {owner.username} activé. Vous pouvez vous connecter.")
            response = redirect("iam:login")
            response["Cache-Control"] = "no-store"
            response["Referrer-Policy"] = "same-origin"
            return response
    response = render(request, "tenancy/activate.html", {"form": form})
    response["Cache-Control"] = "no-store"
    response["Referrer-Policy"] = "same-origin"
    return response


from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required


@login_required
@sensitive_post_parameters("current_password")
def owner_transfer(request):
    from .forms import OwnerTransferForm
    from .ownership import require_company_owner, transfer_ownership
    actor = require_company_owner(request.user)
    form = OwnerTransferForm(request.POST if request.method == "POST" else None, actor=actor)
    if request.method == "POST" and form.is_valid():
        try:
            transfer_ownership(actor, form.cleaned_data["replacement"], reason=form.cleaned_data["reason"])
        except (BusinessError, ValidationError) as error:
            form.add_error(None, getattr(error, "message", None) or "; ".join(error.messages))
        else:
            logout(request)
            messages.success(request, "Administration transférée. Le nouveau titulaire peut se connecter.")
            return redirect("iam:login")
    response = render(request, "tenancy/owner_transfer.html", {"form": form})
    response["Cache-Control"] = "no-store"
    return response
