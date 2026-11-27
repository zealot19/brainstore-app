from django.urls import path

from apps.sync import views

app_name = "sync"
urlpatterns = [
    path("ping/", views.ping, name="ping"),
    path("push/", views.push, name="push"),
    path("pull/", views.pull, name="pull"),
    path("snapshot/", views.snapshot, name="snapshot"),
    path("heartbeat/", views.heartbeat, name="heartbeat"),
    path("jobs/poll/", views.jobs_poll, name="jobs-poll"),
    path("jobs/result/", views.jobs_result, name="jobs-result"),
]
