"""Select the company before Django sessions/authentication touch a database."""
from contextlib import contextmanager

from django.conf import settings
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import get_script_prefix, set_script_prefix

from .capture import company_operation, CaptureBusy
from .context import TenantContextError, TenantScope, tenant_scope
from .cookies import prepare_request, prepare_response
from .databases import register_database
from .error_pages import missing
from .models import Tenant


@contextmanager
def request_scope(scope, prefix):
    from apps.iam.services.privileges import request_memo
    previous = get_script_prefix()
    with tenant_scope(scope), company_operation(), request_memo():
        set_script_prefix(prefix)
        try:
            yield
        finally:
            set_script_prefix(previous)


class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            response = self._scoped_request(request)
        except CaptureBusy:
            response = HttpResponse("Entreprise en cours de sauvegarde. Réessayez dans quelques instants.", status=503)
            response["Retry-After"] = "5"
            response["Cache-Control"] = "no-store"
        if getattr(settings, "SAAS_ENABLED", False):
            response["Cache-Control"] = "private, no-store"
            response.setdefault("Content-Security-Policy", "object-src 'none'; base-uri 'self'; frame-ancestors 'self'")
        return response

    def _scoped_request(self, request):
        if getattr(settings,"AGENCY_MODE",False):
            if request.path_info.startswith("/platform/"):return HttpResponseNotFound("Platform unavailable on agency nodes")
            scope=TenantScope.agency()
            request.tenant_scope=scope
            request.company_prefix="/"
            prepare_request(request,scope)
            with request_scope(scope,"/"):
                if getattr(settings,"AGENCY_INSTANCE",{}).get("state")=="READY":
                    from apps.core.models import Company
                    if Company.objects.count()!=1 or not Company.objects.filter(pk=getattr(settings,"AGENCY_COMPANY_ID",None),is_active=True).exists():
                        return HttpResponse("Agency installation identity unavailable",status=503)
                response=self.get_response(request)
                prepare_response(response,scope,"/")
                return response
        if not getattr(settings, "SAAS_ENABLED", False):
            return self.get_response(request)
        segment, separator, remainder = request.path_info.lstrip("/").partition("/")
        if not segment:
            from .landing import landing
            return landing(request)
        if segment == "platform":
            scope = TenantScope.control()
            request.urlconf = "apps.tenancy.control_urls"
        else:
            tenant = Tenant.objects.filter(slug=segment, status=Tenant.Status.READY).first()
            if tenant is None:
                return missing(request)
            try:
                alias = register_database(tenant)
                scope = TenantScope(tenant.pk, tenant.slug, alias, cache_epoch=tenant.cache_epoch)
            except TenantContextError:
                return missing(request)
            request.tenant = tenant
        prefix = f"/{segment}/"
        if not separator:
            return HttpResponseRedirect(prefix)
        request.tenant_scope = scope
        request.company_prefix = prefix
        request.path_info = "/" + remainder
        request.META["SCRIPT_NAME"] = prefix.rstrip("/")
        request.META["PATH_INFO"] = request.path_info
        prepare_request(request, scope)
        with request_scope(scope, prefix):
            response = self.get_response(request)
            prepare_response(response, scope, prefix)
            if getattr(response, "streaming", False):
                content = response.streaming_content
                if response.is_async:
                    async def async_content():
                        iterator = aiter(content)
                        try:
                            while True:
                                # Restore immediately after each yielded chunk, including
                                # interrupted streams and consumer exceptions.
                                with request_scope(scope, prefix):
                                    try:
                                        chunk = await anext(iterator)
                                    except StopAsyncIteration:
                                        break
                                yield chunk
                        finally:
                            if hasattr(iterator, "aclose"):
                                with request_scope(scope, prefix):
                                    await iterator.aclose()
                    response.streaming_content = async_content()
                else:
                    def scoped_content():
                        iterator = iter(content)
                        try:
                            while True:
                                with request_scope(scope, prefix):
                                    try:
                                        chunk = next(iterator)
                                    except StopIteration:
                                        break
                                yield chunk
                        finally:
                            if hasattr(iterator, "close"):
                                with request_scope(scope, prefix):
                                    iterator.close()
                    response.streaming_content = scoped_content()
            return response
