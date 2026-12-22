from django.urls import path
from . import views,bootstrap
app_name="agency"
urlpatterns=[
    path("api/v1/agency/heartbeat/",bootstrap.heartbeat,name="heartbeat"),
    path("api/v1/agency/bootstrap/",bootstrap.bootstrap_download,name="bootstrap"),
    path("api/v1/agency/bootstrap/files/<uuid:package_id>/<str:digest>/",bootstrap.bootstrap_file,name="bootstrap-file"),
    path("configuration/installations/",views.installations,name="installations"),
    path("configuration/installations/<uuid:pk>/<str:operation>/",views.installation_action,name="installation-action"),
    path("api/v1/agency/pair/",views.pair,name="pair"),
]
