from django.urls import path

from apps.treasury import views

app_name = "treasury"
urlpatterns = [path("transport/tresorerie/planification/", views.planning, name="planning"), path("transport/tresorerie/remboursements/", views.refund_lookup, name="refund_lookup"), path("transport/tresorerie/ma-caisse/", views.till, name="till")]
