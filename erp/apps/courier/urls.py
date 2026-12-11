from django.urls import path

from apps.courier import views

app_name = "courier"
urlpatterns = [
    path("transport/colisage/domicile/", views.home_delivery, name="home_delivery"),
    path("transport/bagages/retrait/", views.bag_lookup, name="bag_lookup"),
    path("transport/bagages/retrait/<uuid:pk>/", views.bag_withdraw, name="bag_withdraw"),
    path("transport/colisage/expedition/", views.ship, name="ship"),
    path("transport/colisage/reception/", views.receive, name="receive"),
    path("transport/colisage/livraison/", views.deliver, name="deliver"),
]
