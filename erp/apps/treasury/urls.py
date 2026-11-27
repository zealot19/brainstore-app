from django.urls import path

from apps.treasury import views

app_name = "treasury"
urlpatterns = [path("transport/tresorerie/ma-caisse/", views.till, name="till")]
