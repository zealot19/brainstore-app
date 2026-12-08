"""Contexte de requête : utilisateur, société, agence de travail, fuseau horaire."""
import zoneinfo

from django.utils import timezone

from apps.core import context


class RequestContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        context.set_request(request)
        request.company = None
        request.branch = None
        user = getattr(request, "user", None)
        tz_name = None
        if user is not None and user.is_authenticated:
            request.company = user.company
            from apps.core.models import Branch
            bid = request.session.get("branch_id")
            if bid:
                request.branch = Branch.objects.filter(pk=bid, company=user.company).first()
            if request.branch is None:
                request.branch = user.default_branch
            # Fuseau : celui de l'utilisateur, sinon celui de la société (piège Abidjan/Douala)
            tz_name = user.timezone or getattr(getattr(user.company, "settings", None), "timezone", None)
        try:
            if tz_name:
                try:
                    tz = zoneinfo.ZoneInfo(tz_name)
                except (zoneinfo.ZoneInfoNotFoundError, ValueError):
                    # Old/imported preferences must not prevent account recovery.
                    timezone.deactivate()
                else:
                    timezone.activate(tz)
            else:
                timezone.deactivate()
            return self.get_response(request)
        finally:
            timezone.deactivate()
            context.clear()
