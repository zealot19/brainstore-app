from django.urls import path

from apps.audit import views

app_name = "audit"
urlpatterns = [
    path("surveillance/historique/", views.history, name="history"),
    path("surveillance/historique/export.csv", views.export, name="export"),
]
