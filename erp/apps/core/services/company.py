"""Paramétrage de la société (une fiche par société, versionnée)."""
from apps.tenancy import db as transaction
from django.forms.models import model_to_dict

from apps.core.errors import BusinessError
from apps.core.models import CompanySettings, CompanySettingsVersion


def settings_for(company) -> CompanySettings:
    return CompanySettings.objects.get(company=company)


def _snapshot(s):
    d = model_to_dict(s, exclude=["logo", "replication_secret_enc", "company"])
    return {k: (str(v) if v is not None and not isinstance(v, (int, str, bool, float)) else v) for k, v in d.items()}


def local_currency_locked(company) -> bool:
    """Interdit de changer la devise locale dès qu'une écriture comptable existe.
    G-Accounting n'est pas encore construit : aucune écriture -> non verrouillé."""
    from django.apps import apps
    if apps.is_installed("apps.accounting"):  # pragma: no cover - module futur
        return apps.get_model("accounting", "Entry").objects.filter(company=company).exists()
    return False


@transaction.atomic
def save_settings(form, user, expected_version=None):
    """expected_version: version the user's form was loaded from. A stale copy is refused
    instead of silently overwriting another administrator's changes (QA DEF-17)."""
    s = form.instance
    before = CompanySettings.objects.select_for_update().get(pk=s.pk)
    if expected_version not in (None, "") and str(expected_version) != str(before.version):
        raise BusinessError("CONFLICT_VERSION")
    if form.cleaned_data.get("local_currency_code") != before.local_currency_code and local_currency_locked(s.company):
        raise BusinessError("LOCAL_CURRENCY_LOCKED", field="local_currency_code")
    s = form.save(commit=False)
    s.version = (before.version or 0) + 1
    s.save()
    CompanySettingsVersion.objects.create(settings=s, data=_snapshot(s), user=user)
    diff = {k: [str(getattr(before, k)), str(getattr(s, k))] for k in form.changed_data if k != "logo"}
    from apps.audit.services import emit
    emit("ADMIN", "parametrage", "edit", obj=s, label="Paramétrage de l'entreprise modifié", diff=diff)
    return s
