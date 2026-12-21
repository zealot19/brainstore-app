from django.http import JsonResponse, StreamingHttpResponse
from django.middleware.csrf import get_token
from django.urls import include, path, reverse
from apps.tenancy.context import current_scope, database_alias


def who(request):
    get_token(request)
    return JsonResponse({"authenticated": request.user.is_authenticated,
                         "company": request.user.company.code if request.user.is_authenticated else None,
                         "database": database_alias(), "login": reverse("iam:login"),
                         "reset": reverse("iam:reset_request"), "path": request.path_info})


def stream(request):
    def content():
        yield database_alias().encode()
    return StreamingHttpResponse(content())


urlpatterns = [path("who/", who), path("stream/", stream), path("", include("config.urls"))]
