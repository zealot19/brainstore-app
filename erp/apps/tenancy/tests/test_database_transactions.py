"""Exercise real database rollback and callback boundaries, without demo seeds."""
import uuid

import pytest
from django.test import override_settings

from apps.core.models import Company
from apps.tenancy.context import TenantScope, current_scope, tenant_scope, TenantContextError

A = TenantScope(uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"), "amour-mezam", "tenant_a")
B = TenantScope(uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"), "moghamo", "tenant_b")
pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


@pytest.fixture(autouse=True)
def scoped_schema_setup():
    # Django's migration/signal setup runs without an HTTP company context.
    # Test settings default to standalone; turn SaaS on only during each test.
    with override_settings(SAAS_ENABLED=True):
        yield


def test_failed_tenant_write_rolls_back_tenant_not_control():
    from apps.tenancy import db
    with tenant_scope(A):
        with pytest.raises(RuntimeError):
            with db.atomic():
                Company.objects.create(code="ROLLBACK")
                raise RuntimeError("abort")
        assert not Company.objects.filter(code="ROLLBACK").exists()
    assert not Company.objects.using("default").filter(code="ROLLBACK").exists()


def test_tenant_commit_and_callbacks_stay_in_originating_scope():
    from apps.tenancy import db
    seen = []
    with tenant_scope(A), db.atomic():
        Company.objects.create(code="COMMIT")
        db.on_commit(lambda: seen.append((current_scope(), Company.objects.get().code)))
        with tenant_scope(B):
            assert Company.objects.count() == 0
        assert seen == []
    assert seen == [(A, "COMMIT")]
    assert Company.objects.using("tenant_a").count() == 1
    assert Company.objects.using("tenant_b").count() == 0
    assert Company.objects.using("default").count() == 0


def test_rollback_discards_on_commit():
    from apps.tenancy import db
    seen = []
    with tenant_scope(A), pytest.raises(ValueError):
        with db.atomic():
            db.on_commit(lambda: seen.append(True))
            raise ValueError("abort")
    assert seen == []


def test_decorators_resolve_database_at_call_time():
    from apps.tenancy import db
    @db.atomic
    def create(code):
        assert db.connection.in_atomic_block
        Company.objects.create(code=code)
    @db.atomic()
    def abort(code):
        create(code)
        raise ValueError("abort")
    for scope in (A, B):
        with tenant_scope(scope):
            create(scope.slug)
            with pytest.raises(ValueError):
                abort("DISCARD")
            assert list(Company.objects.values_list("code", flat=True)) == [scope.slug]


def test_connection_proxy_and_explicit_wrong_alias_fail_closed():
    from apps.tenancy import db
    with tenant_scope(A):
        assert db.connection.alias == "tenant_a"
        with pytest.raises(TenantContextError), db.atomic(using="tenant_b"):
            pass
        with pytest.raises(TenantContextError):
            db.on_commit(lambda: None, using="default")
    with pytest.raises(TenantContextError), db.atomic():
        pass


def test_legacy_default_transaction_still_rolls_back():
    from apps.tenancy import db
    with override_settings(SAAS_ENABLED=False):
        with pytest.raises(ValueError), db.atomic():
            Company.objects.create(code="LEGACY")
            raise ValueError("abort")
        assert not Company.objects.exists()


def test_existing_numbering_service_opens_tenant_transaction():
    from apps.core.services.numbering import next_number
    from apps.core.models import NumberSequence
    with tenant_scope(A):
        company = Company.objects.create(code="NUMBER")
        def require_transaction(code):
            from apps.tenancy import db
            assert db.connection.in_atomic_block
            return False
        assert next_number(company, "USER", exists=require_transaction) == "USE001"
        assert NumberSequence.objects.get().next_value == 2


def test_delayed_commit_restores_origin_even_when_another_company_is_active():
    from django.db import transaction as django_transaction
    from apps.tenancy import db
    seen = []
    # Simulate a caller-managed outer transaction, committing after A's work.
    with tenant_scope(B):
        with django_transaction.atomic(using="tenant_a"):
            with tenant_scope(A):
                db.on_commit(lambda: seen.append(current_scope()))
            assert seen == []
        assert current_scope() == B
    assert seen == [A]
    assert current_scope() is None


def test_on_commit_preserves_actor_and_company_when_another_scope_is_active():
    from types import SimpleNamespace
    from apps.core import context
    from apps.tenancy import db
    first = SimpleNamespace(username="origin")
    second = SimpleNamespace(username="consumer")
    first_company, second_company = object(), object()
    seen = []
    with tenant_scope(A), context.acting_as(first, first_company):
        block = db.atomic()
        block.__enter__()
        db.on_commit(lambda: seen.append((current_scope(), context.get_user(), context.get_company())))
    with tenant_scope(B), context.acting_as(second, second_company):
        block.__exit__(None, None, None)
        assert context.get_user() is second and current_scope() == B
    assert seen == [(A, first, first_company)]


def test_explicit_scope_rejects_wrong_transaction_alias_without_saas_http_flag():
    from apps.tenancy import db
    with override_settings(SAAS_ENABLED=False), tenant_scope(A), pytest.raises(TenantContextError):
        with db.atomic(using="default"):
            pass
