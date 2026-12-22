"""Routage : un seul projet Django, rendu serveur (pas d'API REST hormis la synchro)."""
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.urls import include, path, reverse
from apps.tenancy.views import owner_activate, owner_transfer
from apps.tenancy import support_views, export_views, company_admin
from apps.tenancy.media import private_file

from apps.audit.screens import SCREENS as AUDIT
from apps.core.screens import SCREENS as CORE
from apps.dataio.screens import SCREENS as DATAIO
from apps.documents.screens import SCREENS as DOCUMENTS
from apps.espace.screens import SCREENS as ESPACE
from apps.iam.screens import SCREENS as IAM
from apps.messagerie.screens import SCREENS as MESSAGERIE
from apps.plateforme.screens import SCREENS as PLATEFORME
from apps.courier.screens import SCREENS as COURIER
from apps.fleet.screens import SCREENS as FLEET
from apps.fleet.catalog_screens import SCREENS as FLEET_CATALOGS
from apps.sms.screens import SCREENS as SMS
from apps.ticketing.screens import SCREENS as TICKETING
from apps.transport.screens import SCREENS as TRANSPORT
from apps.treasury.screens import SCREENS as TREASURY
from apps.trips.screens import SCREENS as TRIPS
from apps.hr.screens import SCREENS as HR
from apps.payroll.screens import SCREENS as PAYROLL
from apps.accounting.screens import SCREENS as ACCOUNTING
from apps.business.screens import SCREENS as BIZ_REF
from apps.business.docscreens import SCREENS as BIZ_DOCS

SCREENS = CORE + DOCUMENTS + IAM + PLATEFORME + DATAIO + MESSAGERIE + AUDIT + ESPACE
SCREENS += TRANSPORT + FLEET + TRIPS + TICKETING + COURIER + TREASURY + SMS  # G-Booking
SCREENS += FLEET_CATALOGS
SCREENS += HR + PAYROLL  # G-HR & Payroll
SCREENS += ACCOUNTING  # G-Accounting
SCREENS += BIZ_REF + BIZ_DOCS  # G-Business


@login_required
def home(request):
    from apps.ui.registry import home_for
    return redirect(home_for(request.user).url)


urlpatterns = [
    path("configuration/licences/", company_admin.owner_licences, name="company-owner-licences"),
    path("", home, name="home"),
    path("activer/", owner_activate, name="company-activate"),
    path("fichiers/<path:name>", private_file, name="company-file"),
    path("moi/exports/", export_views.company_exports, name="company-exports"),
    path("moi/exports/<uuid:pk>/", export_views.export_detail, name="company-export-detail"),
    path("moi/exports/<uuid:pk>/telecharger/", export_views.export_download, name="company-export-download"),
    path("assistance/entrer/", support_views.support_enter, name="support-enter"),
    path("assistance/terminer/", support_views.support_end, name="support-end"),
    path("moi/administration/transferer/", owner_transfer, name="company-owner-transfer"),
    path("", include("apps.agency.urls")),
    path("", include("apps.iam.urls")),
    path("", include("apps.core.urls")),
    path("", include("apps.dataio.urls")),
    path("", include("apps.documents.urls")),
    path("", include("apps.plateforme.urls")),
    path("", include("apps.audit.urls")),
    path("", include("apps.espace.urls")),
    path("", include("apps.sync.ui_views")),
    path("", include("apps.transport.urls")),
    path("", include("apps.trips.urls")),
    path("", include("apps.ticketing.urls")),
    path("", include("apps.courier.urls")),
    path("", include("apps.treasury.urls")),
    path("", include("apps.sms.urls")),
    path("", include("apps.stats.urls")),
    path("", include("apps.hr.urls")),
    path("", include("apps.payroll.urls")),
    path("", include("apps.accounting.urls")),
    path("", include("apps.business.urls")),
    path("ui/", include("apps.ui.urls")),
    path("api/v1/sync/", include("apps.sync.urls")),
]
for s in SCREENS:
    urlpatterns += s.urls()

handler403 = "apps.ui.views.denied"
handler404 = "apps.ui.views.not_found"

if settings.DEBUG and not getattr(settings, "SAAS_ENABLED", False):
    from django.conf.urls.static import static
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler500 = "apps.tenancy.error_pages.unavailable"
