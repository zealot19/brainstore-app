from django.urls import path

from apps.plateforme import views

app_name = "plateforme"
urlpatterns = [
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
