from django.contrib.auth.decorators import login_required
from django.urls import path

from apps.ticketing import views

app_name = "ticketing"
urlpatterns = [
    path("transport/billetterie/vente/", views.sale, name="sale"),
    path("transport/billetterie/vente/encaisser/", views.sell, name="sell"),
    path("transport/billetterie/vente/<uuid:trip_id>/siege/", views.hold, name="hold"),
    path("transport/billetterie/client/", views.customer_lookup, name="customer_lookup"),
    path("transport/billetterie/clients/recherche/", views.customer_search, name="customer_search"),
    path("transport/billetterie/retours/", views.returns, name="returns"),
    path("transport/billetterie/billets/<uuid:pk>/imprimer/", login_required(views.ticket_print), name="print"),
]
