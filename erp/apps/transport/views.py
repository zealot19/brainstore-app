"""Transvia › Configuration › Paramétrage."""
from django.contrib import messages
from apps.tenancy import db as transaction
from django.shortcuts import redirect, render

from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.transport.forms import SettingsForm
from apps.transport.services import bk_emit, last_number, set_last_number, settings_for

LAST = {"last_ticket": "ticket", "last_baggage": "baggage", "last_parcel": "parcel", "last_trip": "trip"}


@require_priv("BOOKING.parametrage.read")
def settings_view(request):
    s = settings_for(request.company)
    branch = getattr(request, "branch", None)
    can_edit = request.user.has_priv("BOOKING.parametrage.edit")
    initial = {k: last_number(request.company, key, branch) for k, key in LAST.items()}
    if request.method == "POST" and can_edit:
        form = SettingsForm(request.POST, instance=s, initial=initial)
        if form.is_valid():
            try:
                with transaction.atomic():
                    obj = form.save(commit=False)
                    obj.version += 1
                    obj.save()
                    for k, key in LAST.items():
                        v = form.cleaned_data.get(k)
                        if v is not None and v != initial[k]:
                            set_last_number(request.company, key, branch, v)
                    bk_emit("parametrage", "edit", obj=obj, label="Paramétrage Transvia modifié",
                            diff={k: str(form.cleaned_data.get(k)) for k in form.changed_data})
            except BusinessError as e:
                messages.error(request, e.message, extra_tags="x")
            else:
                messages.success(request, "Paramètres enregistrés", extra_tags="check")
                return redirect("transport:settings")
        else:
            messages.error(request, "Vérifiez les champs signalés", extra_tags="x")
    else:
        form = SettingsForm(instance=s, initial=initial)
    return render(request, "transport/settings.html", {"form": form, "can_edit": can_edit, "branch": branch})
