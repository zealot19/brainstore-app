"""Shared validation for newly entered contact numbers; historical values stay intact."""
import re

from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist, ValidationError


def is_phone_field(name):
    return name in {"phone", "phone1", "phone2", "fax"} or name.endswith("_phone")


def normalize_phone(value, country="CM", *, calling_code=None, national_digits=None):
    value = str(value or "").strip()
    if not value:
        return ""
    if re.search(r"[^0-9+\s()./\-]", value):
        raise ValidationError("Numéro de téléphone invalide", code="invalid_phone")
    value = re.sub(r"[\s()./\-]", "", value)
    if value.startswith("00"):
        value = "+" + value[2:]
    code = calling_code or ("+237" if country == "CM" else None)
    digits = national_digits if national_digits is not None else 9
    if not value.startswith("+"):
        if country != "CM" and calling_code is None:
            raise ValidationError("Saisissez le numéro avec son indicatif international (+…)", code="invalid_phone")
        code = code or "+237"
        if len(value) == digits:
            value = code + value
        elif value.startswith(code[1:]) and len(value) == len(code) - 1 + digits:
            value = "+" + value
        else:
            raise ValidationError(f"Le numéro national doit comporter {digits} chiffres", code="invalid_phone")
    if not re.fullmatch(r"\+[1-9][0-9]{7,14}", value):
        raise ValidationError("Numéro international invalide", code="invalid_phone")
    if code and value.startswith(code) and len(value) != len(code) + digits:
        raise ValidationError(f"Le numéro national doit comporter {digits} chiffres", code="invalid_phone")
    return value


def company_phone_policy(company):
    configuration = None
    if company is not None:
        # Country application may have refreshed settings in another service.
        from apps.core.models import CompanySettings
        configuration = CompanySettings.objects.filter(company_id=company.pk).first()
    strict = getattr(settings, "SAAS_ENABLED", False) or bool(
        configuration and configuration.country_profile_version
    )
    return configuration, strict


def normalize_company_phone(value, company):
    configuration, strict = company_phone_policy(company)
    if not strict:
        return value
    return normalize_phone(value, country=getattr(configuration, "country_code", "CM"),
                           calling_code=getattr(configuration, "phone_calling_code", "+237"),
                           national_digits=getattr(configuration, "phone_national_digits", 9))


def clean_form_phones(form, data, company=None):
    names = [name for name in data if is_phone_field(name)]
    if not names:
        return data
    company = company or getattr(form, "company", None)
    if company is None:
        try:
            company = getattr(form.instance, "company", None)
        except ObjectDoesNotExist:
            pass
    configuration, strict = company_phone_policy(company)
    existing = getattr(form, "instance", None)
    for name in names:
        value = data.get(name)
        if not isinstance(value, str) or not value:
            continue
        # A name/address correction must not force rewriting a historical phone.
        if strict and existing is not None and not existing._state.adding and name not in form.changed_data:
            continue
        try:
            if strict:
                country = data.get("country_code") or getattr(configuration, "country_code", "CM")
                data[name] = normalize_phone(
                    value, country=country,
                    calling_code=(data.get("phone_calling_code") or getattr(configuration, "phone_calling_code", "+237")) if country == getattr(configuration, "country_code", "CM") else None,
                    national_digits=data.get("phone_national_digits") or getattr(configuration, "phone_national_digits", 9),
                )
            elif (name == "phone" or name.endswith("_phone")) and not re.fullmatch(r"\+?[0-9]{8,15}", re.sub(r"[\s.\-/()]", "", value)):
                raise ValidationError("Numéro de téléphone invalide (8 à 15 chiffres)")
        except ValidationError as error:
            form.add_error(name, error)
    return data


def clean_model_phones(instance, company):
    configuration, strict = company_phone_policy(company)
    if not strict:
        return instance
    errors = {}
    phone_names = [field.name for field in instance._meta.concrete_fields if is_phone_field(field.name)]
    previous = {}
    if not instance._state.adding and phone_names:
        previous = type(instance)._base_manager.filter(pk=instance.pk, company=company).values(*phone_names).first() or {}
    country = getattr(instance, "country_code", None) or getattr(configuration, "country_code", "CM")
    calling_code = getattr(configuration, "phone_calling_code", "+237") if country == getattr(configuration, "country_code", "CM") else None
    for field in instance._meta.concrete_fields:
        if not is_phone_field(field.name):
            continue
        if field.name in previous and getattr(instance, field.name) == previous[field.name]:
            continue
        try:
            value = normalize_phone(getattr(instance, field.name),
                                    country=country,
                                    calling_code=calling_code,
                                    national_digits=getattr(configuration, "phone_national_digits", 9))
            setattr(instance, field.name, value)
        except ValidationError as error:
            errors[field.name] = error
    if errors:
        raise ValidationError(errors)
    return instance
