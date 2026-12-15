from django.urls import path

from apps.core import views, recycle_views

app_name = "core"
urlpatterns = [
    path("securite/corbeille/", recycle_views.index, name="recycle_bin"),
    path("securite/corbeille/<slug:key>/<uuid:pk>/", recycle_views.preview, name="recycle_preview"),
    path("securite/corbeille/<slug:key>/<uuid:pk>/restaurer/", recycle_views.restore, name="recycle_restore"),
path("configuration/parametrage/", views.settings_view, name="settings")]
