from django.urls import path

from apps.plateforme import views, institution_views

app_name = "plateforme"
urlpatterns = [
    path("plateforme/institutions/", institution_views.institutions, name="institutions"),
    path("plateforme/institutions/nouvelle/", institution_views.institution_edit, name="institution-new"),
    path("plateforme/institutions/<uuid:pk>/", institution_views.institution_edit, name="institution-edit"),
    path("plateforme/offres/", institution_views.packages, name="packages"),
    path("plateforme/offres/nouvelle/", institution_views.package_edit, name="package-new"),
    path("plateforme/offres/<uuid:pk>/", institution_views.package_edit, name="package-edit"),
    path("securite/sauvegardes/taches/", views.background_jobs, name="jobs"),
    path("securite/sauvegardes/taches/<uuid:pk>/relancer/", views.retry_background_job, name="job-retry"),
    path("administration/", views.dashboard, name="dashboard"),
    path("administration/maintenance/<str:kind>/", views.maintenance_run, name="maintenance"),
    path("securite/modules/", views.modules, name="modules"),
    path("securite/modules/installer/", views.module_install, name="install"),
    path("securite/modules/<str:code>/configuration/", views.module_config, name="config"),
    path("securite/modules/<str:code>/licence/", views.module_licence, name="licence"),
    path("securite/modules/<str:code>/desinstaller/", views.module_uninstall, name="uninstall"),
    path("securite/modules/<str:code>/catalogue/", views.module_catalog, name="catalog"),
]
