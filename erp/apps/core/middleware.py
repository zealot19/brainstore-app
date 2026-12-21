"""Request identity/timezone is scoped and survives deferred response work."""
import zoneinfo

from django.utils import timezone

from apps.core import context
from apps.tenancy.streams import bind_stream_response


class RequestContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        with context.request_context(request):
            request.company = None
            request.branch = None
            user = getattr(request, "user", None)
            tz = None
            if user is not None and user.is_authenticated:
                request.company = user.company
                from apps.core.models import Branch
                bid = request.session.get("branch_id")
                if bid:
                    request.branch = Branch.objects.filter(pk=bid, company=user.company).first()
                if request.branch is None:
                    request.branch = user.default_branch
                name = user.timezone or getattr(getattr(user.company, "settings", None), "timezone", None)
                if name:
                    try:
                        tz = zoneinfo.ZoneInfo(name)
                    except (zoneinfo.ZoneInfoNotFoundError, ValueError):
                        pass
            with timezone.override(tz):
                return bind_stream_response(self.get_response(request))
