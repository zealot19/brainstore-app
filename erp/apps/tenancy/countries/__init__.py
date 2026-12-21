"""Country pack preview and repeatable application to a selected company."""
from copy import deepcopy

from apps.tenancy import db as transaction


def country_profile(code="CM"):
    if code != "CM":
        raise ValueError("No supported country configuration pack for this country")
    from .cameroon import PROFILE
    return deepcopy(PROFILE)


@transaction.atomic
def apply_country(company, code="CM", actor=None, initial=False):
    from apps.core.models import CompanySettings, Currency
    from apps.core import context
    from apps.audit.services import emit
    profile = country_profile(code)
    configuration = CompanySettings.objects.select_for_update().get(company=company)
    if configuration.country_profile_version:
        # Explicit company overrides and historical payroll are never reseeded.
        return configuration
    if initial:
        configuration.country_code = code
        configuration.local_currency_code = profile["currency"]
        configuration.timezone = profile["timezone"]
        configuration.default_language = profile["default_language"]
        configuration.date_format = profile["date_format"]
        configuration.phone_calling_code = profile["calling_code"]
        configuration.phone_national_digits = profile["national_digits"]
        with context.acting_as(actor, company):
            Currency.objects.get_or_create(company=company, code=profile["currency"], defaults={
                "name": profile["currency_name"], "is_local": True,
            })
    configuration.country_profile_version = profile["version"]
    configuration.country_profile_data = profile
    configuration.save()
    # Do not retain a stale reverse-one-to-one settings object on callers.
    company._state.fields_cache.pop("settings", None)
    emit("ADMIN", "pays", "configure", company=company, user=actor,
         params={"country": code, "version": profile["version"], "initial": initial},
         label="Configuration du pays appliquée")
    return configuration
