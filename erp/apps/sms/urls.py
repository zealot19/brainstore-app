from django.urls import path

from apps.sms import views

app_name = "sms"
urlpatterns = [path("transport/communication/envoi/", views.send, name="send"),
               path("transport/communication/compte/", views.account, name="account")]
