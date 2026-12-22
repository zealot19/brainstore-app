"""Company-aware links and safe navigation destinations."""
from urllib.parse import urlsplit

from django.utils.http import url_has_allowed_host_and_scheme

from .context import current_scope


def scoped_url(value):
    value = str(value or "")
    scope = current_scope()
    if scope and scope.mode=="agency":return value
    if not scope or not value.startswith("/") or value.startswith("//"):
        return value
    if value.startswith("/static/"):
        return value
    prefix = f"/{scope.slug}/" if scope.mode == "tenant" else "/platform/"
    return value if value.startswith(prefix) else prefix.rstrip("/") + value


def safe_next(request, value):
    if not url_has_allowed_host_and_scheme(value, {request.get_host()}, require_https=request.is_secure()):
        return False
    prefix = getattr(request, "company_prefix", "")
    return not prefix or urlsplit(value).path.startswith(prefix)
