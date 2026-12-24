"""Public product page at the root of the hosted platform (no company scope, no database)."""
import re

from django.http import HttpResponse, HttpResponseRedirect
from django.template.loader import get_template
from django.utils import timezone

from .forms import RESERVED_SLUGS

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def landing(request):
    raw = request.GET.get("entreprise")
    error = error_en = ""
    if raw is not None:
        # The company's own login page; companies are never listed here.
        slug = raw.strip().lower().strip("/")
        if SLUG.fullmatch(slug) and len(slug) <= 80 and slug not in RESERVED_SLUGS:
            from .models import Tenant
            if Tenant.objects.filter(slug=slug, status=Tenant.Status.READY).exists():
                return HttpResponseRedirect(f"/{slug}/connexion/")
            error = f"Aucune entreprise active ne porte l’identifiant « {slug} ». Vérifiez-le auprès de votre administrateur."
            error_en = f"No active company uses the identifier “{slug}”. Check it with your administrator."
        else:
            error = "Identifiant invalide : lettres minuscules, chiffres et tirets, par exemple amour-mezam."
            error_en = "Invalid identifier: lowercase letters, digits and dashes, e.g. amour-mezam."
    html = get_template("tenancy/landing.html").render({"error": error, "error_en": error_en, "value": raw or "", "year": timezone.localdate().year})
    response = HttpResponse(html)
    response["Cache-Control"] = "public, max-age=300" if not raw else "private, no-store"
    response["Content-Security-Policy"] = "object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
    response["X-Content-Type-Options"] = "nosniff"
    return response
