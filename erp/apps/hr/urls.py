from django.urls import path

from apps.hr import views

app_name = "hr"
urlpatterns = [
    path("rh/", views.dashboard, name="dashboard"),
    path("rh/configuration/parametrage/", views.settings_view, name="settings"),
    path("rh/dossier/", views.dossier, name="dossier_pick"),
    path("rh/dossier/<uuid:pk>/", views.dossier, name="dossier"),
    path("rh/dossier/document/<uuid:pk>/", views.document, name="document"),
]
