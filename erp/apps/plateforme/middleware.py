"""Module en maintenance (mise à jour / restauration en cours) -> 503."""
from django.http import JsonResponse
from django.shortcuts import render

from apps.core.errors import msg

# Préfixes d'URL servis par chaque module (les autres modules s'ajouteront ici)
MODULE_PREFIXES = {"ADMIN": ("/administration", "/configuration", "/securite", "/messagerie", "/surveillance")}


class ModuleMaintenanceMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        company = getattr(request, "company", None)
        if company is not None and not request.path_info.startswith("/securite/sauvegardes/"):
            from apps.plateforme.models import InstalledModule
            for code, prefixes in MODULE_PREFIXES.items():
                if request.path_info.startswith(prefixes) and InstalledModule.objects.filter(
                        company=company, code=code, status=InstalledModule.MAINTENANCE).exists():
                    if request.headers.get("X-Requested-With") == "fetch":
                        return JsonResponse({"code": "MODULE_MAINTENANCE", "message": msg("MODULE_MAINTENANCE")},
                                            status=503)
                    return render(request, "ui/maintenance.html", {"message": msg("MODULE_MAINTENANCE")}, status=503)
        return self.get_response(request)
