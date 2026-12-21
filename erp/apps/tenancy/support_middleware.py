"""Bind a support browser session to its local visit and current central grant."""
from contextlib import ExitStack
from django.contrib.auth import logout
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.http import HttpResponseForbidden, HttpResponse
from apps.core.models import SupportAccess
from .context import current_scope
from .support import support_scope, record_support_request


class SupportMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        scope = current_scope()
        if scope is None or scope.mode != "tenant":
            return self.get_response(request)
        if request.path_info == "/assistance/entrer/":
            return self.get_response(request)
        if request.session.get("_auth_user_backend") != "apps.tenancy.support_backend.SupportBackend":
            return self.get_response(request)
        access = None
        if request.user.is_authenticated:
            access = SupportAccess.objects.filter(user_id=request.user.pk, pk=request.session.get("support_access_id")).first()
        if (access is None or not access.app_session_id
                or str(access.app_session_id) != request.session.get("app_session_id")):
            logout(request)
            return redirect("iam:login")
        with ExitStack() as stack:
            try:
                stack.enter_context(support_scope(access))
            except PermissionDenied:
                logout(request)
                return redirect("iam:login")
            request.support_access = access
            allowed_posts = {"/assistance/terminer/", "/deconnexion/", "/ui/langue/"}
            if request.method not in {"GET", "HEAD", "OPTIONS"} and request.path_info not in allowed_posts:
                response = HttpResponseForbidden("Assistance en lecture seule")
            else:
                response = self.get_response(request)
            if not record_support_request(access, request, response.status_code):
                return HttpResponse("Audit indisponible : assistance suspendue.", status=503)
            from .streams import bind_stream_response
            return bind_stream_response(response)
