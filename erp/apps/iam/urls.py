from django.urls import path

from apps.iam import views, mfa_views

app_name = "iam"
urlpatterns = [
    path("moi/securite/mfa/", mfa_views.challenge, name="mfa"),
    path("connexion/", views.login_view, name="login"),
    path("deconnexion/", views.logout_view, name="logout"),
    path("mot-de-passe/changer/", views.password_change, name="password_change"),
    path("mot-de-passe/oublie/", views.reset_request, name="reset_request"),
    path("mot-de-passe/lien/<str:token>/", views.reset_confirm, name="reset_confirm"),
    path("moi/session/verrouiller/", views.lock, name="lock"),
    path("moi/session/deverrouiller/", views.unlock, name="unlock"),
    path("moi/session/etat/", views.state, name="state"),
    path("moi/agence/", views.switch_branch, name="switch_branch"),
]
