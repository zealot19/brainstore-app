"""An explicit control-plane allowlist; customer business URLs are absent."""
from django.urls import include, path
from apps.ui import views as ui_views
from . import control_views, support_views, export_views, company_admin

urlpatterns = [
    path("companies/<uuid:pk>/manage/", company_admin.manage, name="platform-company-manage"),
    path("migrations/<uuid:pk>/", control_views.migration_detail, name="platform-migration-detail"),
    path("companies/<uuid:pk>/exports/", export_views.company_exports, name="platform-company-exports"),
    path("exports/<uuid:pk>/", export_views.export_detail, name="platform-export-detail"),
    path("exports/<uuid:pk>/telecharger/", export_views.export_download, name="platform-export-download"),
    path("companies/<uuid:pk>/support/", support_views.support_issue, name="platform-company-support"),
    path("support/<uuid:pk>/revoke/", support_views.support_revoke, name="platform-support-revoke"),
    path("", control_views.companies, name="platform-home"),
    path("", control_views.companies, name="home"),
    path("security/mfa/", control_views.platform_mfa, name="platform-mfa"),
    path("companies/new/", control_views.company_new, name="platform-company-new"),
    path("companies/jobs/<uuid:pk>/", control_views.company_job, name="platform-company-job"),
    path("companies/jobs/<uuid:pk>/retry/", control_views.company_retry, name="platform-company-retry"),
    path("companies/jobs/<uuid:pk>/invite/", control_views.company_invite, name="platform-company-invite"),
    path("ui/", include(([
        path("langue/", ui_views.set_language, name="set_language"),
        path("i18n/<str:lang>.js", ui_views.i18n_js, name="i18n_js"),
    ], "ui"))),
    path("", include("apps.iam.urls")),
]

handler403 = "apps.tenancy.error_pages.forbidden"
handler404 = "apps.tenancy.error_pages.missing"
handler500 = "apps.tenancy.error_pages.unavailable"
