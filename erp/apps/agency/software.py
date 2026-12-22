"""Cloud validation of the vendor software licence used by an agency installation."""
from datetime import datetime, time, timedelta, timezone as datetime_timezone
from zoneinfo import ZoneInfo

from django.core.exceptions import ImproperlyConfigured, PermissionDenied
from django.utils import timezone
from django.views.decorators.debug import sensitive_variables

from apps.core.crypto import decrypt
from apps.core.errors import BusinessError
from apps.plateforme.services import licences


@sensitive_variables("key")
def validate(company, key):
    if not isinstance(key, str):
        raise PermissionDenied("Software licence required")
    try:
        info = licences.decode(key, company.code, "ADMIN")
    except BusinessError:
        raise PermissionDenied("Invalid software licence") from None
    if not info["expires_on"]:
        return None
    end = datetime.combine(info["expires_on"] + timedelta(days=1), time.min,
                           tzinfo=ZoneInfo(company.settings.timezone)).astimezone(datetime_timezone.utc)
    if end <= timezone.now():
        raise PermissionDenied("Expired software licence")
    return end


def expiry_for(installation):
    try:
        return validate(installation.company, decrypt(installation.software_licence_enc))
    except (OSError, ValueError, ImproperlyConfigured):
        raise PermissionDenied("Software licence unavailable") from None
