from django.urls import path

from apps.stats import views

app_name = "stats"
urlpatterns = [path("transport/statistique/<str:key>/", views.report, name="report")]
