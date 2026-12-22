"""Render errors without session, company queries or request context processors."""
from django.http import HttpResponse
from django.template.loader import render_to_string


def error_page(request, status):
    titles = {403: "Accès refusé", 404: "Page introuvable", 500: "Erreur du serveur"}
    return HttpResponse(render_to_string("tenancy/error.html", {
        "status": status, "title": titles[status],
        "home": getattr(request, "company_prefix", "/"),
    }), status=status)


def forbidden(request, exception=None):
    return error_page(request, 403)


def missing(request, exception=None):
    return error_page(request, 404)


def unavailable(request):
    return error_page(request, 500)


def csrf_failure(request, reason=""):
    from django.conf import settings
    from django.views.csrf import csrf_failure as django_failure

    if getattr(settings, "SAAS_ENABLED", False):
        return forbidden(request)
    return django_failure(request, reason=reason)
