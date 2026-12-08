from django.urls import path

from apps.accounting import views

app_name = "accounting"
urlpatterns = [
    path("comptabilite/", views.dashboard, name="dashboard"),
    path("comptabilite/configurations/parametrage/", views.settings_view, name="settings"),
    path("comptabilite/etats/<str:key>/", views.report, name="report"),
]
