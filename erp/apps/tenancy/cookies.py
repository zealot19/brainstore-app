"""Adapt standard Django session/CSRF middleware without changing global settings."""
from django.conf import settings


def cookie_names(scope):
    suffix = scope.tenant_id.hex if scope.mode in {"tenant","agency"} else "platform"
    return {name: f"{name}_{suffix}" for name in
            (settings.SESSION_COOKIE_NAME, settings.CSRF_COOKIE_NAME)}


def prepare_request(request, scope):
    cookies = dict(request.COOKIES)
    for standard, isolated in cookie_names(scope).items():
        cookies.pop(standard, None)
        if isolated in request.COOKIES:
            cookies[standard] = request.COOKIES[isolated]
    request.COOKIES = cookies


def prepare_response(response, scope, prefix):
    for standard, isolated in cookie_names(scope).items():
        if standard not in response.cookies:
            continue
        original = response.cookies.pop(standard)
        response.cookies[isolated] = original.value
        response.cookies[isolated].update(original)
        response.cookies[isolated]["path"] = prefix
    return response
