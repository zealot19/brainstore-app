"""Public product page at the root of the hosted platform (no company scope, no database)."""
import re

from django.http import HttpResponse, HttpResponseRedirect
from django.template.loader import get_template
from django.utils import timezone

from .forms import RESERVED_SLUGS

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def landing(request):
    raw = request.GET.get("entreprise")
    error = ""
    if raw is not None:
        # The company's own login page; companies are never listed here.
        slug = raw.strip().lower().strip("/")
        if SLUG.fullmatch(slug) and len(slug) <= 80 and slug not in RESERVED_SLUGS:
            return HttpResponseRedirect(f"/{slug}/connexion/")
        error = "Identifiant invalide : lettres minuscules, chiffres et tirets, par exemple amour-mezam."
    html = get_template("tenancy/landing.html").render({"error": error, "value": raw or "", "year": timezone.localdate().year})
    response = HttpResponse(html)
    response["Cache-Control"] = "public, max-age=300" if not raw else "private, no-store"
    response["Content-Security-Policy"] = "object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
    response["X-Content-Type-Options"] = "nosniff"
    return response
