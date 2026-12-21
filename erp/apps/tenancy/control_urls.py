"""An explicit control-plane allowlist; customer business URLs are absent."""
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseForbidden
from django.urls import include, path
from apps.ui import views as ui_views


@login_required
def platform_home(request):
    if not request.user.is_platform_operator:
        return HttpResponseForbidden("General Administrator access required")
    return HttpResponse("BrainStore platform administration", content_type="text/plain")


app_name = "tenancy"
urlpatterns = [
    path("", platform_home, name="platform-home"),
    path("", platform_home, name="home"),
    path("ui/", include(([
        path("langue/", ui_views.set_language, name="set_language"),
        path("i18n/<str:lang>.js", ui_views.i18n_js, name="i18n_js"),
    ], "ui"))),
    path("", include("apps.iam.urls")),
]
