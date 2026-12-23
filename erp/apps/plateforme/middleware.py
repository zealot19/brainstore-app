"""Module en maintenance (mise à jour / restauration en cours) -> 503."""
from django.http import JsonResponse, HttpResponse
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


# Confirmed module roots from config.urls and the included app URL/screen tables.
# Provider callbacks, device enrollment/bootstrap and sync keep their own guards.
BUSINESS_ROUTE_MODULES = (
    ('/transport/', 'BOOKING'), ('/rh/', 'HRPAYROLL'), ('/paie/', 'HRPAYROLL'),
    ('/comptabilite/', 'ACCOUNTING'), ('/commerce/', 'BUSINESS'),
    ('/moi/bulletins/', 'HRPAYROLL'), ('/moi/conges/', 'HRPAYROLL'),
)


def _route_module(path):
    return next((code for prefix, code in BUSINESS_ROUTE_MODULES
                 if path == prefix.rstrip('/') or path.startswith(prefix)), None)


# Included online surfaces. Business self-service endpoints under /moi/ are
# classified by _route_module before this list is considered.
ADMIN_ROOTS = ('/administration/', '/configuration/', '/securite/', '/messagerie/',
               '/surveillance/', '/moi/', '/ui/', '/assistance/', '/fichiers/')


class BusinessLicenceMiddleware:
    """Tenant/module access requires authentic live vendor or pinned agency grants."""
    def __init__(self, get_response):
        self.get_response = get_response

    @staticmethod
    def _safe(path):
        return path.startswith(('/connexion/', '/deconnexion/', '/mot-de-passe/', '/moi/securite/mfa/',
                                '/moi/session/', '/ui/langue/', '/ui/i18n/', '/static/'))

    @staticmethod
    def _locked(request, owner=False, status=423, module_only=False):
        from django.middleware.csrf import get_token
        from django.template.loader import render_to_string
        content = render_to_string('tenancy/licence_locked.html', {
            'licence_owner': owner, 'request': request, 'csrf_token': get_token(request),
            'module_licence_required': module_only})
        # A short-circuit response does not pass through LanguageMiddleware.
        from apps.ui import i18n
        lang = i18n.norm(getattr(getattr(request, "user", None), "language", "") or
                         getattr(request, "session", {}).get("ui_lang", "fr"))
        translator = i18n.catalog(lang)
        if translator:
            content = i18n.translate_html(content.replace('lang="fr"', f'lang="{lang}"', 1), translator, translator)
        response = HttpResponse(content, status=status)
        response['Cache-Control'] = 'no-store'
        return response

    def __call__(self, request):
        from django.conf import settings
        from apps.tenancy.context import current_scope
        if getattr(settings, 'AGENCY_MODE', False):
            return self._agency(request)
        scope = current_scope()
        if not getattr(settings, 'SAAS_ENABLED', False) or scope is None or scope.mode != 'tenant':
            return self.get_response(request)
        path = request.path_info
        if self._safe(path):
            return self.get_response(request)
        company = getattr(request, 'company', None)
        user = getattr(request, 'user', None)
        authenticated = getattr(user, 'is_authenticated', False)
        required = _route_module(path)
        if not authenticated and required is None:
            return self.get_response(request)
        if company is None and required:
            from apps.core.models import Company
            company_id = getattr(getattr(request, 'tenant', None), 'company_id', None)
            company = Company.objects.filter(pk=company_id, is_active=True).first()
        if company is None:
            return self._locked(request)
        from apps.tenancy.company_admin import is_company_owner
        owner = authenticated and is_company_owner(user, company)
        if (authenticated and required is None and path != '/configuration/licences/'
                and (path == '/' or path.startswith(ADMIN_ROOTS))):
            # Each Administration view still checks its own permissions.
            return self.get_response(request)
        if owner and path == '/configuration/licences/':
            return self.get_response(request)
        from apps.plateforme.services.entitlements import valid_business_licence
        if not valid_business_licence(company):
            return self._locked(request, owner)
        if required:
            from apps.iam.services.privileges import _module_status
            if _module_status(company.pk).get(required) in (None, 'UNINSTALLED'):
                return self._locked(request, owner, status=403, module_only=True)
        return self.get_response(request)

    def _agency(self, request):
        from django.conf import settings
        path = request.path_info
        state = getattr(settings, 'AGENCY_INSTANCE', {}).get('state')
        if state != 'READY':
            if path in ('/', '/setup/') or path.startswith('/static/'):
                return self.get_response(request)
        else:
            if self._safe(path):
                return self.get_response(request)
            from apps.agency.licensing import agency_grant
            company = getattr(request, 'company', None)
            grant = agency_grant(getattr(company, 'pk', None))
            if grant:
                required = _route_module(path)
                if required and required not in grant['modules']:
                    return self._locked(request, status=403, module_only=True)
                if required == 'ACCOUNTING':
                    # The bootstrap protocol does not yet transfer integer
                    # journal lines. Never present that partial ledger as valid.
                    message = ('La comptabilité doit être utilisée dans la version en ligne. '
                               'Le transfert complet du grand livre vers cette agence locale '
                               'n’est pas encore disponible.')
                    if request.headers.get('X-Requested-With') == 'fetch':
                        response = JsonResponse({'code': 'AGENCY_MODULE_UNAVAILABLE',
                                                 'message': message}, status=503)
                    else:
                        response = render(request, 'agency/module_unavailable.html',
                                          {'message': message}, status=503)
                    response['Cache-Control'] = 'no-store'
                    return response
                return self.get_response(request)
        return self._locked(request)
