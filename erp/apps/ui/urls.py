from django.urls import path

from apps.ui import views

app_name = "ui"
urlpatterns = [
    path("palette/", views.palette, name="palette"),
    path("notifications/", views.notifications, name="notifications"),
    path("pieces-jointes/<str:object_type>/<uuid:object_id>/", views.attach, name="attach"),
    path("pieces-jointes/<uuid:pk>/", views.attachment, name="attachment"),
]
