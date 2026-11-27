from django.urls import path

from apps.espace import views

app_name = "espace"
urlpatterns = [
    path("moi/profil/", views.profile, name="profile"),
    path("moi/messagerie/", views.mailbox, name="mailbox"),
    path("moi/messagerie/envoyer/", views.mail_send, name="mail_send"),
    path("moi/messagerie/relever/", views.mail_sync, name="mail_sync"),
    path("moi/messagerie/<str:mid>/supprimer/", views.mail_delete, name="mail_delete"),
    path("moi/calendrier/", views.calendar, name="calendar"),
    path("moi/calendrier/nouvelle/", views.task_new, name="task_new"),
    path("moi/calendrier/<uuid:pk>/supprimer/", views.task_delete, name="task_delete"),
    path("moi/calendrier/<uuid:pk>/<str:action>/", views.task_state, name="task_state"),
]
