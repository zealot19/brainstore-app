from django.urls import path

from apps.stats.views import dashboard
from apps.transport import views

app_name = "transport"
urlpatterns = [path("transport/", dashboard, name="dashboard"),
               path("transport/configuration/parametrage/", views.settings_view, name="settings")]
