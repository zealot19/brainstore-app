"""Private files and deferred work must retain the originating company identity."""
import uuid
from types import SimpleNamespace

import pytest
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.http import StreamingHttpResponse
from django.test import RequestFactory, override_settings
from django.utils import timezone, translation

from apps.core import context
from apps.core.middleware import RequestContextMiddleware
from apps.tenancy.context import TenantScope, tenant_scope, current_scope, TenantContextError

A = TenantScope(uuid.UUID("aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa"), "amour-mezam", "tenant_a")
B = TenantScope(uuid.UUID("bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb"), "moghamo", "tenant_b")


def actor(name):
    company = SimpleNamespace(pk=uuid.uuid4(), settings=SimpleNamespace(timezone="Africa/Douala"))
    return SimpleNamespace(pk=uuid.uuid4(), username=name, company=company,
                           timezone="Africa/Douala", default_branch=None, is_authenticated=True)


def test_same_relative_file_cannot_be_seen_or_overwritten_by_another_company(tmp_path):
    with override_settings(SAAS_ENABLED=True, MEDIA_ROOT=tmp_path/"media"):
        with tenant_scope(A):
            first = default_storage.save("documents/shared-name.txt", ContentFile(b"amour-private"))
            first_path = default_storage.path(first)
        with tenant_scope(B):
            assert not default_storage.exists(first)
            second = default_storage.save("documents/shared-name.txt", ContentFile(b"moghamo-private"))
            assert first == second
            assert default_storage.path(second) != first_path
            with default_storage.open(second) as stream:
                assert stream.read() == b"moghamo-private"
        with tenant_scope(A), default_storage.open(first) as stream:
            assert stream.read() == b"amour-private"


def test_private_roots_use_identity_not_mutable_slug_and_preserve_legacy(tmp_path):
    from apps.tenancy.storage import media_root, backup_root, log_root
    with override_settings(SAAS_ENABLED=False, MEDIA_ROOT=tmp_path/"media", BACKUP_ROOT=tmp_path/"backups", LOG_ROOT=tmp_path/"logs"):
        assert media_root() == tmp_path/"media"
        with tenant_scope(A):
            roots_a = [f() for f in (media_root, backup_root, log_root)]
        with tenant_scope(B):
            assert all(first != f() for first, f in zip(roots_a, (media_root, backup_root, log_root)))
        renamed = TenantScope(A.tenant_id, "amour-renamed", A.database)
        with tenant_scope(renamed):
            assert [f() for f in (media_root, backup_root, log_root)] == roots_a
        with override_settings(SAAS_ENABLED=True), pytest.raises(TenantContextError):
            media_root()


def test_private_file_url_is_company_scoped_and_does_not_point_at_public_media(tmp_path):
    with override_settings(SAAS_ENABLED=True, MEDIA_ROOT=tmp_path/"media"), tenant_scope(A):
        url = default_storage.url("hr/documents/private record.pdf")
        assert url.startswith("/amour-mezam/") and "/media/" not in url
        assert "private%20record.pdf" in url


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_nested_request_restores_outer_actor_company_and_request():
    inside = actor("inside")
    outside = actor("outside")
    request = RequestFactory().get("/stream/")
    request.user = inside
    request.session = {}
    observed = []
    def response(req):
        observed.append(context.get_user())
        return StreamingHttpResponse([b"ok"])
    with context.acting_as(outside, outside.company):
        result = RequestContextMiddleware(response)(request)
        assert observed == [inside]
        assert context.get_user() is outside
        assert context.get_company() is outside.company
        result.close()


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_stream_resource_closer_keeps_originating_actor_scope_and_timezone():
    inside = actor("inside")
    outside = actor("outside")
    request = RequestFactory().get("/stream/")
    request.user = inside
    request.session = {}
    observed = []
    def response(req):
        result = StreamingHttpResponse([b"ok"])
        result._resource_closers.append(lambda: observed.append((context.get_user(), current_scope(), timezone.get_current_timezone_name())))
        return result
    with override_settings(SAAS_ENABLED=True), tenant_scope(A):
        result = RequestContextMiddleware(response)(request)
    with tenant_scope(B), context.acting_as(outside, outside.company), timezone.override("UTC"):
        result.close()
        assert context.get_user() is outside and current_scope() == B
    assert observed == [(inside, A, "Africa/Douala")]


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_language_context_is_restored_after_stream_response():
    from apps.ui.i18n_middleware import LanguageMiddleware
    user = actor("english")
    user.language = "en-GB"
    request = RequestFactory().get("/stream/")
    request.user = user
    request.company = user.company
    request.session = {}
    seen = []
    def response(req):
        def content():
            seen.append(translation.get_language())
            yield b"ok"
        return StreamingHttpResponse(content())
    with translation.override("fr"):
        result = LanguageMiddleware(response)(request)
        assert translation.get_language() == "fr"
        assert b"".join(result.streaming_content) == b"ok"
        assert translation.get_language() == "fr"
        result.close()
    assert seen == ["en"]


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_request_finished_signal_runs_in_the_stream_origin_context():
    from django.core.signals import request_finished
    inside, outside = actor("inside"), actor("outside")
    request = RequestFactory().get("/stream/")
    request.user = inside
    request.session = {}
    observed = []
    def finished(**kwargs):
        observed.append((context.get_user(), current_scope()))
    with tenant_scope(A):
        response = RequestContextMiddleware(lambda req: StreamingHttpResponse([b"ok"]))(request)
    request_finished.connect(finished, weak=False)
    try:
        with tenant_scope(B), context.acting_as(outside, outside.company):
            response.close()
            assert context.get_user() is outside and current_scope() == B
    finally:
        request_finished.disconnect(finished)
    assert observed == [(inside, A)]


def test_async_stream_preserves_generator_tokens_and_restores_its_consumer():
    import asyncio
    from apps.tenancy.streams import bind_stream_response
    inside, outside, temporary = actor("inside"), actor("outside"), actor("temporary")
    seen = []
    async def produce():
        try:
            with context.acting_as(temporary, temporary.company):
                seen.append((current_scope(), context.get_user()))
                yield b"one"
                await asyncio.sleep(0)
                seen.append((current_scope(), context.get_user()))
                yield b"two"
        finally:
            seen.append((current_scope(), context.get_user()))
    async def run():
        with tenant_scope(A), context.acting_as(inside, inside.company):
            response = bind_stream_response(StreamingHttpResponse(produce()))
        with tenant_scope(B), context.acting_as(outside, outside.company):
            chunks = [chunk async for chunk in response.streaming_content]
            assert chunks == [b"one", b"two"]
            assert current_scope() == B and context.get_user() is outside
            response.close()
    asyncio.run(run())
    assert seen == [(A, temporary), (A, temporary), (A, inside)]
