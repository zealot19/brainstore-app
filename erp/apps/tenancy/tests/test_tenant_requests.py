"""Real browser-session and routing boundaries across two company databases."""
import uuid

import pytest
from django.conf import settings
from django.test import Client, override_settings
from django.urls import get_script_prefix
from django.utils import timezone

from apps.core.models import Company, CompanySettings
from apps.iam.models import User
from apps.tenancy.context import TenantScope, current_scope, tenant_scope
from apps.tenancy.models import Tenant

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)
PASSWORD = "Test-Only-Agency@2026"


@pytest.fixture
def companies():
    result = []
    for slug, alias, code in [("amour-mezam", "tenant_a", "AMOUR"), ("moghamo", "tenant_b", "MOGHAMO")]:
        scope = TenantScope(uuid.uuid4(), slug, alias)
        company = Company.objects.using(alias).create(code=code)
        CompanySettings.objects.using(alias).create(company=company, name=code)
        user = User(company=company, username="manager", work_email="manager@example.test",
                    last_name=code, must_change_password=False, password_changed_at=timezone.now())
        user.set_password(PASSWORD)
        user.save(using=alias)
        tenant = Tenant.objects.create(id=scope.tenant_id, slug=slug, name=code,
                                       database_alias=alias, company_id=company.pk, status=Tenant.Status.READY)
        # Routing/session checks exercise an operating, authentically licensed company.
        from apps.tenancy.tests.licence_fixtures import license_company
        with tenant_scope(scope):license_company(company)
        result.append((scope, tenant))
    middleware = list(settings.MIDDLEWARE)
    if "apps.tenancy.middleware.TenantMiddleware" not in middleware:
        middleware.insert(1, "apps.tenancy.middleware.TenantMiddleware")
    with override_settings(SAAS_ENABLED=True, MIDDLEWARE=middleware,
                           ROOT_URLCONF="apps.tenancy.tests.request_urls"):
        yield result
    assert current_scope() is None
    assert get_script_prefix() == "/"


def test_same_login_keeps_separate_company_cookies_and_databases(companies):
    client = Client()
    for scope, _ in companies:
        response = client.post(f"/{scope.slug}/connexion/", {"username": "manager", "password": PASSWORD})
        assert response.status_code == 302
        session = [cookie for cookie in response.cookies.values() if cookie.key.startswith("sessionid_")]
        assert len(session) == 1
        assert session[0]["path"] == f"/{scope.slug}/"
        assert response["Location"].startswith(f"/{scope.slug}/")
    for scope, tenant in companies:
        response = client.get(f"/{scope.slug}/who/")
        assert response.status_code == 200
        data = response.json()
        assert data["authenticated"]
        assert data["company"] == tenant.name
        assert data["database"] == scope.database
        assert data["login"] == f"/{scope.slug}/connexion/"
        assert data["reset"] == f"/{scope.slug}/mot-de-passe/oublie/"
        assert data["path"] == "/who/"
        csrf = [cookie for cookie in response.cookies.values() if cookie.key.startswith("csrftoken_")]
        assert len(csrf) == 1 and csrf[0]["path"] == f"/{scope.slug}/"
    scope, _ = companies[0]
    client.post(f"/{scope.slug}/deconnexion/")
    assert not client.get(f"/{scope.slug}/who/").json()["authenticated"]
    assert client.get("/moghamo/who/").json()["authenticated"]


def test_unknown_suspended_and_unprefixed_urls_cannot_use_control_database(companies):
    client = Client()
    assert client.get("/unknown/who/").status_code == 404
    assert client.get("/who/").status_code == 404
    tenant = companies[0][1]
    tenant.status = Tenant.Status.SUSPENDED
    tenant.save(update_fields=["status"])
    assert client.get("/amour-mezam/who/").status_code == 404
    assert current_scope() is None


def test_cookie_from_one_company_cannot_authenticate_another(companies):
    first = Client()
    first.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
    other = Client()
    other.cookies = first.cookies.copy()
    assert not other.get("/moghamo/who/").json()["authenticated"]


def test_stream_reads_company_scope_and_cleans_up_after_iteration(companies):
    response = Client().get("/amour-mezam/stream/")
    assert current_scope() is None
    assert b"".join(response.streaming_content) == b"tenant_a"
    response.close()
    assert current_scope() is None


def test_platform_has_no_business_routes(companies):
    assert Client().get("/platform/commerce/").status_code == 404
    assert current_scope() is None


def test_lock_state_and_unlock_work_inside_company_prefix(companies):
    client = Client()
    client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
    assert client.post("/amour-mezam/moi/session/verrouiller/").status_code == 200
    response = client.get("/amour-mezam/moi/session/etat/", HTTP_X_REQUESTED_WITH="fetch")
    assert response.status_code == 200 and response.json()["locked"]
    response = client.post("/amour-mezam/moi/session/deverrouiller/", {"password": PASSWORD})
    assert response.status_code == 200
    assert not client.get("/amour-mezam/moi/session/etat/").json()["locked"]


def test_registry_identity_mismatch_and_missing_connection_are_unavailable(companies):
    first, second = companies[0][1], companies[1][1]
    first.company_id = uuid.uuid4()
    first.save(update_fields=["company_id"])
    second.database_alias = "tenant_unconfigured"
    second.save(update_fields=["database_alias"])
    assert Client().get("/amour-mezam/who/").status_code == 404
    assert Client().get("/moghamo/who/").status_code == 404


def test_exception_restores_scope_and_script_prefix(companies):
    from apps.tenancy.middleware import TenantMiddleware
    from django.test import RequestFactory
    def fail(request):
        assert current_scope().database == "tenant_a"
        raise ValueError("test failure")
    with pytest.raises(ValueError):
        TenantMiddleware(fail)(RequestFactory().get("/amour-mezam/who/"))
    assert current_scope() is None and get_script_prefix() == "/"


def test_company_cache_keys_do_not_share_values(companies):
    from django.core.cache import cache
    with tenant_scope(companies[0][0]):
        cache.set("shared-permission-key", "AMOUR", 60)
    with tenant_scope(companies[1][0]):
        assert cache.get("shared-permission-key") is None
        cache.set("shared-permission-key", "MOGHAMO", 60)
    with tenant_scope(companies[0][0]):
        assert cache.get("shared-permission-key") == "AMOUR"


def test_login_next_cannot_leave_current_company(companies):
    response = Client().post("/amour-mezam/connexion/?next=/moghamo/who/",
                             {"username": "manager", "password": PASSWORD})
    assert response.status_code == 302
    assert response["Location"].startswith("/amour-mezam/")


def test_existing_notification_links_keep_company_prefix(companies):
    from apps.core.models import Notification
    scope = companies[0][0]
    with tenant_scope(scope):
        user = User.objects.get(username="manager")
        Notification.objects.create(company=user.company, user=user, kind="TEST", title="Task",
                                    link="/moi/profil/")
    client = Client()
    client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
    response = client.get("/amour-mezam/ui/notifications/")
    assert response.status_code == 200
    assert b'href="/amour-mezam/moi/profil/"' in response.content


def test_control_login_and_language_routes_render_without_business_urls(companies):
    response = Client().get("/platform/connexion/")
    assert response.status_code == 200
    assert b'/platform/ui/langue/' in response.content


def test_legacy_action_redirect_is_scoped_for_html_and_ajax(companies):
    from django.contrib.messages.storage.fallback import FallbackStorage
    from django.test import RequestFactory
    from apps.ui.crud import done
    request = RequestFactory().post("/amour-mezam/action/")
    request.session = {}
    request._messages = FallbackStorage(request)
    with tenant_scope(companies[0][0]):
        assert done(request, "/moi/profil/")["Location"] == "/amour-mezam/moi/profil/"
        ajax = RequestFactory().post("/amour-mezam/action/", HTTP_X_REQUESTED_WITH="fetch")
        import json
        assert json.loads(done(ajax, "/moi/profil/").content)["redirect"] == "/amour-mezam/moi/profil/"


def test_closed_session_login_next_retains_full_company_path(companies):
    from apps.iam.models import UserSession
    client = Client()
    client.post("/amour-mezam/connexion/", {"username": "manager", "password": PASSWORD})
    with tenant_scope(companies[0][0]):
        UserSession.objects.update(ended_at=timezone.now(), end_reason="KILLED_BY_ADMIN")
    response = client.get("/amour-mezam/who/")
    from urllib.parse import parse_qs, urlsplit
    target = urlsplit(response["Location"])
    assert target.path == "/amour-mezam/connexion/"
    assert parse_qs(target.query)["next"] == ["/amour-mezam/who/"]


def test_csrf_token_from_one_company_is_rejected_by_another(companies):
    client = Client(enforce_csrf_checks=True)
    tokens = []
    for slug in ("amour-mezam", "moghamo"):
        response = client.get(f"/{slug}/connexion/")
        assert response.status_code == 200
        tokens.append(next(cookie.value for cookie in response.cookies.values()
                           if cookie.key.startswith("csrftoken_")))
    data = {"username": "manager", "password": PASSWORD}
    assert client.post("/moghamo/connexion/", data, HTTP_X_CSRFTOKEN=tokens[0]).status_code == 403
    assert client.post("/moghamo/connexion/", data, HTTP_X_CSRFTOKEN=tokens[1]).status_code == 302
