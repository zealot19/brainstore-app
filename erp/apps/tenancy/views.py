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
            form.add_error(None, getattr(error, "message", None) or "; ".join(error.messages))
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
