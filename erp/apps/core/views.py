"""Configuration › Paramétrage (fiche unique de la société)."""
from django.contrib import messages
from django.shortcuts import redirect, render

from apps.core.crypto import encrypt
from apps.core.errors import BusinessError
from apps.core.forms import SettingsForm
from apps.core.services.company import save_settings, settings_for
from apps.iam.decorators import require_priv


@require_priv("ADMIN.parametrage.read")
def settings_view(request):
    s = settings_for(request.company)
    can_edit = request.user.has_priv("ADMIN.parametrage.edit")
    if request.method == "POST":
        if not can_edit:
            messages.error(request, "Vous n'avez pas le droit de modifier le paramétrage.", extra_tags="x")
            return redirect("core:settings")
        form = SettingsForm(request.POST, request.FILES, instance=s, company=request.company)
        if form.is_valid():
            try:
                obj = save_settings(form, request.user, expected_version=request.POST.get("_version"))
                tok = form.cleaned_data.get("replication_token")
                if tok:
                    obj.replication_secret_enc = encrypt(tok)
                    obj.save(update_fields=["replication_secret_enc"])
            except BusinessError as e:
                form.add_error(e.field if e.field in form.fields else None, e.message)
            else:
                messages.success(request, "Paramètres enregistrés", extra_tags="check")
                return redirect("core:settings")
        messages.error(request, form.non_field_errors()[0] if form.non_field_errors() else "Vérifiez les champs signalés",
                       extra_tags="x")
    else:
        form = SettingsForm(instance=s, company=request.company)
    return render(request, "core/settings.html", {"form": form, "can_edit": can_edit, "settings_obj": s,
                                                  "versions": s.versions.select_related("user")[:5]})
