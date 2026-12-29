"""Worker retries preserve queues and refresh only pinned signed grants."""
import json
from types import SimpleNamespace
from unittest.mock import Mock
from urllib.error import HTTPError
import pytest

@pytest.fixture
def worker(tmp_path, monkeypatch):
    from apps.agency import sync_loop as w
    root=tmp_path/"instance"; root.mkdir(mode=0o700)
    instance={"state":"READY","installation_id":"00000000-0000-0000-0000-000000000001",
              "company_id":"00000000-0000-0000-0000-000000000002","branch_id":"00000000-0000-0000-0000-000000000003",
              "company_url":"https://erp.example.test/acme/","bootstrap_package_sha256":"abc","app_version":"1.0"}
    (root/"credential.json").write_text(json.dumps({"credential":"x"*64,"company_url":instance["company_url"],"installation_id":instance["installation_id"]}))
    (root/"pinned-public-key.txt").write_text("PIN")
    (root/"pinned-public-key.txt").chmod(0o600)
    (root/"credential.json").chmod(0o600)
    monkeypatch.setattr(w,"_pending",lambda company:7)
    monkeypatch.setattr(w,"_blocked",lambda company:0)
    monkeypatch.setattr(w,"_company",lambda company_id:SimpleNamespace(pk=company_id))
    monkeypatch.setattr(w,"_disable_users",Mock())
    monkeypatch.setattr(w,"verify_agency_grant",Mock(return_value={"modules":[]}))
    monkeypatch.setattr(w,"push",Mock(return_value=SimpleNamespace(status="SUCCESS",ops_error=0)))
    monkeypatch.setattr(w,"pull",Mock(return_value=SimpleNamespace(status="SUCCESS",ops_error=0)))
    monkeypatch.setattr(w,"heartbeat",Mock(return_value={"state":"READY","licence_grant":{"signed":"document"},"disabled_user_ids":[],"reference_refresh_at":"2026-12-21T10:00:00Z"}))
    monkeypatch.setattr(w,"effective_endpoint",lambda company:instance["company_url"].rstrip("/")+"/api/v1")
    monkeypatch.setattr(w,"effective_token",lambda company:"x"*64)
    return w,root,instance

def test_success_verifies_pinned_identity_before_writing(worker):
    w,root,instance=worker
    status=w._synchronize(root,instance)
    assert status["state"]=="CONNECTED" and status["pending_count"]==7
    w.verify_agency_grant.assert_called_once_with({"signed":"document"},instance["company_id"],instance["branch_id"],instance["installation_id"],"PIN")
    assert json.loads((root/"licence-grant.json").read_text())=={"signed":"document"}
    assert w.push.call_count==w.pull.call_count==1

def test_partial_batch_remains_pending(worker):
    w,root,instance=worker
    w.push.return_value=SimpleNamespace(status="PARTIAL",ops_error=1)
    status=w._synchronize(root,instance)
    assert status["state"]=="RETRY" and status["pending_count"]==7

@pytest.mark.parametrize("http_status",[401,403,423])
def test_revocation_quarantines_grant_without_syncing(worker,http_status):
    w,root,instance=worker
    (root/"licence-grant.json").write_text("old evidence")
    w.heartbeat.side_effect=HTTPError(instance["company_url"],http_status,"Cloud access locked",{},None)
    status=w._synchronize(root,instance)
    assert status["state"]=="REVOKED"
    assert not (root/"licence-grant.json").exists()
    assert list(root.glob("licence-grant.revoked-*.json"))
    w.push.assert_not_called();w.pull.assert_not_called()

def test_bad_signature_never_replaces_grant_or_processes_users(worker):
    w,root,instance=worker
    (root/"licence-grant.json").write_text("previous")
    w.verify_agency_grant.side_effect=ValueError("secret detail must not appear")
    with pytest.raises(ValueError):w._synchronize(root,instance)
    assert (root/"licence-grant.json").read_text()=="previous"
    w._disable_users.assert_not_called();w.push.assert_not_called()

def test_unpaired_once_does_not_sleep_or_access_database(tmp_path,monkeypatch):
    from apps.agency import sync_loop as w
    monkeypatch.setattr(w,"load_instance",lambda root:{"state":"UNPAIRED"})
    monkeypatch.setattr(w.time,"sleep",Mock(side_effect=AssertionError("sleep")))
    status=w.run(tmp_path,once=True)
    assert status["state"]=="UNPAIRED"


def test_cycle_failure_preserves_last_contact_and_pending_count(tmp_path, monkeypatch):
    from contextlib import nullcontext
    from apps.agency import sync_loop as w
    root=tmp_path/"instance";root.mkdir(mode=0o700)
    state=root/"state";state.mkdir(mode=0o700)
    (state/"sync-status.json").write_text(json.dumps({"last_contact_at":"previous", "pending_count":9}))
    monkeypatch.setattr(w,"load_instance",lambda root:{"state":"READY"})
    monkeypatch.setattr(w,"system_context",nullcontext)
    monkeypatch.setattr(w,"tenant_scope",lambda scope:nullcontext())
    monkeypatch.setattr(w.TenantScope,"agency",lambda:object())
    monkeypatch.setattr(w,"company_operation",nullcontext)
    monkeypatch.setattr(w,"_synchronize",Mock(side_effect=ValueError("credential-secret")))
    result=w.cycle(root)
    assert result=={"state":"RETRY", "error":"ValueError", "last_contact_at":"previous", "pending_count":9}
    assert "credential-secret" not in (state/"sync-status.json").read_text()


from apps.tenancy.tests.test_owner_support import owned_company, colleague

@pytest.mark.django_db(databases="__all__",transaction=True)
def test_disabled_roster_closes_sessions_and_cannot_change_foreign_company(owned_company):
    from apps.agency.sync_loop import _disable_users
    from apps.core.models import Company
    from apps.iam.models import User,UserSession
    owner=owned_company[3]
    local=colleague(owner,"local-disabled")
    foreign_company=Company.objects.create(code="WORKER-FOREIGN")
    foreign=User.objects.create(company=foreign_company,username="foreign-disabled",work_email="foreign-worker@example.test",last_name="Foreign")
    session=UserSession.objects.create(user=local,session_key_hash="a"*64)
    _disable_users(owner.company,[str(local.pk),str(foreign.pk)])
    local.refresh_from_db();foreign.refresh_from_db();session.refresh_from_db()
    assert local.status==User.INACTIVE and local.password=="!" and local.is_replica_reference and not local.is_superuser
    assert session.ended_at and session.end_reason=="ACCOUNT_DISABLED"
    assert foreign.status==User.ACTIVE and not foreign.is_replica_reference


@pytest.mark.parametrize("endpoint,token",[("https://attacker.example/api/v1","x"*64),("https://erp.example.test/other/api/v1","x"*64),("https://erp.example.test/acme/api/v1","other-scoped-credential")])
def test_transport_refuses_changed_effective_endpoint_or_token(worker,monkeypatch,endpoint,token):
    w,root,instance=worker
    monkeypatch.setattr(w,"effective_endpoint",lambda company:endpoint,raising=False)
    monkeypatch.setattr(w,"effective_token",lambda company:token,raising=False)
    with pytest.raises(ValueError):w._synchronize(root,instance)
    w.push.assert_not_called();w.pull.assert_not_called();w.heartbeat.assert_not_called()


def test_sync_client_refuses_redirect_before_forwarding_bearer(monkeypatch):
    from urllib.request import Request
    from apps.sync import client, schema
    monkeypatch.setattr(schema,"schema_fingerprint",lambda:"test-schema")
    opener=Mock()
    def redirected(request,timeout):
        assert request.get_header("Authorization")=="Bearer scoped-private-token"
        handler=client.NoSyncRedirect()
        return handler.redirect_request(request,None,302,"Found",{},"https://attacker.example/collect")
    opener.open.side_effect=redirected
    monkeypatch.setattr(client.urllib.request,"build_opener",Mock(return_value=opener))
    with pytest.raises(HTTPError):
        client.request_json("https://erp.example.test/acme/api/v1/sync/ping/","scoped-private-token")
    assert opener.open.call_count==1


def test_excluded_financial_changes_report_blocked_even_after_successful_batches(worker,monkeypatch):
    w,root,instance=worker
    monkeypatch.setattr(w,"_blocked",lambda company:2,raising=False)
    result=w._synchronize(root,instance)
    assert result["state"]=="BLOCKED" and result["blocked_count"]==2
    assert result["pending_count"]==7 and result["error"]=="UnsupportedLocalChanges"


@pytest.fixture
def licensed(worker, monkeypatch):
    """A branch-licensed agency whose cloud grant lists BOOKING and BUSINESS."""
    w, root, instance = worker
    (root / "state").mkdir(mode=0o700)
    versions = {"BOOKING": "v-booking-1", "BUSINESS": "v-business-1"}
    w.heartbeat.return_value = dict(w.heartbeat.return_value, module_versions=versions)
    w.verify_agency_grant.return_value = {"modules": {"BOOKING": {}, "BUSINESS": {}}}
    monkeypatch.setattr(w, "_pending", lambda company: 0)
    refresh = Mock()
    monkeypatch.setattr("apps.agency.module_refresh.refresh", refresh)
    return w, root, instance, versions, refresh


def receipt(root):
    return json.loads((root / "state" / "replicated-modules.json").read_text())


def test_legacy_list_receipt_refreshes_only_new_modules(licensed):
    w, root, instance, versions, refresh = licensed
    (root / "state" / "replicated-modules.json").write_text(json.dumps(["BOOKING"]))
    assert w._synchronize(root, instance)["state"] == "CONNECTED"
    assert refresh.call_args.args[3] == {"BUSINESS"}
    assert receipt(root) == versions


def test_renewed_licence_triggers_refresh_and_unchanged_does_not(licensed):
    w, root, instance, versions, refresh = licensed
    (root / "state" / "replicated-modules.json").write_text(json.dumps(versions))
    w._synchronize(root, instance)
    refresh.assert_not_called()
    renewed = dict(versions, BOOKING="v-booking-2")
    w.heartbeat.return_value = dict(w.heartbeat.return_value, module_versions=renewed)
    w._synchronize(root, instance)
    assert refresh.call_args.args[3] == {"BOOKING"} and receipt(root) == renewed


def test_receipt_inconsistent_with_signed_grant_is_refused(licensed):
    w, root, instance, versions, refresh = licensed
    w.heartbeat.return_value = dict(w.heartbeat.return_value, module_versions={"BOOKING": "v"})
    with pytest.raises(ValueError, match="Inconsistent"):
        w._synchronize(root, instance)
    refresh.assert_not_called()
    assert not (root / "licence-grant.json").exists()


def test_undelivered_local_edits_block_module_refresh(licensed, monkeypatch):
    w, root, instance, versions, refresh = licensed
    monkeypatch.setattr(w, "_pending", lambda company: 3)
    w.push.return_value = SimpleNamespace(status="PARTIAL", ops_error=1)
    with pytest.raises(ValueError, match="Pending local edits"):
        w._synchronize(root, instance)
    refresh.assert_not_called()
    assert not (root / "state" / "replicated-modules.json").exists()


def _old_grant(w, root, modules):
    (root / "licence-grant.json").write_text(json.dumps({"signed": "old"}))
    (root / "licence-grant.json").chmod(0o600)
    new = w.verify_agency_grant.return_value
    w.verify_agency_grant.side_effect = lambda document, *a: {"modules": modules} if document == {"signed": "old"} else new


def test_failed_refresh_does_not_leave_the_old_grant_active(licensed):
    w, root, instance, versions, refresh = licensed
    _old_grant(w, root, {"BOOKING": {}, "ACCOUNTING": {}})  # ACCOUNTING was withdrawn
    refresh.side_effect = RuntimeError("network")
    with pytest.raises(RuntimeError):
        w._synchronize(root, instance)
    assert not (root / "licence-grant.json").exists()
    assert (root / "licence-grant.before-refresh.json").exists()
    assert not (root / "state" / "replicated-modules.json").exists()


def test_added_module_keeps_the_agency_open_during_refresh(licensed):
    """The old grant only covers part of the new one: users keep working meanwhile."""
    w, root, instance, versions, refresh = licensed
    _old_grant(w, root, {"BOOKING": {}})
    seen = []
    refresh.side_effect = lambda *a: seen.append((root / "licence-grant.json").exists())
    assert w._synchronize(root, instance)["state"] == "CONNECTED"
    assert seen == [True] and not (root / "licence-grant.before-refresh.json").exists()


def test_unreadable_old_grant_is_still_set_aside(licensed):
    w, root, instance, versions, refresh = licensed
    (root / "licence-grant.json").write_text("not json")
    refresh.side_effect = RuntimeError("network")
    with pytest.raises(RuntimeError):
        w._synchronize(root, instance)
    assert (root / "licence-grant.before-refresh.json").exists()
