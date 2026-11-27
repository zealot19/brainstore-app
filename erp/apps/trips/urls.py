from django.urls import path

from apps.trips import views

app_name = "trips"
urlpatterns = [path("transport/voyages/controle/", views.control, name="control")]
