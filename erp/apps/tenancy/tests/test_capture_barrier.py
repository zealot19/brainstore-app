"""Capture waits for company work while another company remains available."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event
import uuid
import pytest
from django.test import override_settings
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.tests.test_tenant_requests import companies


def test_exclusive_snapshot_waits_for_company_work_but_not_other_companies(tmp_path):
    from apps.tenancy.capture import company_operation
    a = TenantScope(uuid.uuid4(), "amour-mezam", "tenant_a")
    b = TenantScope(uuid.uuid4(), "moghamo", "tenant_b")
    entered, release = Event(), Event()
    def employee():
        with tenant_scope(a), company_operation():
            entered.set()
            assert release.wait(5)
    with override_settings(SAAS_ENABLED=True, TENANT_LOCK_ROOT=tmp_path/"locks", TENANT_LOCK_TIMEOUT=0.1):
        with ThreadPoolExecutor(max_workers=1) as pool:
            future = pool.submit(employee)
            assert entered.wait(5)
            try:
                with tenant_scope(b), company_operation(exclusive=True):
                    pass
                with tenant_scope(a), pytest.raises(TimeoutError):
                    with company_operation(exclusive=True):
                        pytest.fail("Snapshot overlapped employee transaction")
            finally:
                release.set()
            future.result()
        with tenant_scope(a), company_operation(exclusive=True):
            with company_operation():
                pass


@pytest.mark.django_db(databases="__all__", transaction=True)
def test_sync_service_releases_company_capture_gate_between_cycles(companies):
    from unittest.mock import patch
    from django.core.management import call_command
    from apps.tenancy.capture import company_operation
    scope = companies[0][0]
    seen = []
    def idle(_seconds):
        with tenant_scope(scope), company_operation(exclusive=True):
            seen.append("capture_available_between_cycles")
        raise KeyboardInterrupt
    with patch("apps.sync.management.commands.sync_loop.call_command"), patch("apps.sync.management.commands.sync_loop.time.sleep", side_effect=idle):
        with pytest.raises(KeyboardInterrupt):
            call_command("sync_loop", tenant="amour-mezam")
    assert seen == ["capture_available_between_cycles"]
