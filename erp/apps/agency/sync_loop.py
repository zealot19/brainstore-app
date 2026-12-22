"""Bounded agency synchronization; no database/capture gate is held while idle."""
import json
import os
from pathlib import Path
import sys
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener
from uuid import UUID, uuid4

from django.db import connections
from django.utils import timezone
from apps.agency.enrollment import NoRedirect
from apps.agency.licensing import _read
from apps.agency.runtime_setup import load_instance, validate_root
from apps.plateforme.services.agency_entitlements import verify_agency_grant
from apps.sync.services import push, pull, master_endpoint as effective_endpoint, token as effective_token
from apps.tenancy.capture import company_operation
from apps.tenancy.context import TenantScope, tenant_scope
from apps.tenancy.workers import system_context


def _save(path, value):
    if path.is_symlink():
        raise ValueError("Symbolic worker state refused")
    descriptor, temporary = tempfile.mkstemp(dir=path.parent, prefix=".sync-", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as output:
            json.dump(value, output)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, path)
    finally:
        if Path(temporary).exists():
            Path(temporary).unlink()


def _company(company_id):
    from apps.core.models import Company
    return Company.objects.get(pk=company_id)


def _pending(company):
    from apps.sync.services import pending_count
    return pending_count(company)


def _blocked(company):
    from apps.sync.services import pending_summary
    return pending_summary(company)["blocked"]


def heartbeat(instance, credential, pending):
    from apps.sync.schema import schema_fingerprint
    url = instance["company_url"].rstrip("/") + "/api/v1/agency/heartbeat/"
    parsed = urlsplit(url)
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise ValueError("Trusted HTTPS company URL required")
    payload = {"bootstrap_package_sha256": instance.get("bootstrap_package_sha256", ""),
               "pending_count": pending, "app_version": instance.get("app_version", "0.1.0")}
    request = Request(url, data=json.dumps(payload).encode(), headers={
        "Authorization": "Bearer " + credential, "Content-Type": "application/json",
        "X-Schema-Version": schema_fingerprint()})
    with build_opener(NoRedirect()).open(request, timeout=30) as response:
        body = response.read(65537)
        if len(body) > 65536:
            raise ValueError("Heartbeat response too large")
        return json.loads(body)


def _disable_users(company, identifiers):
    from apps.iam.models import User
    from apps.iam.services.sessions import end_user_sessions
    if not isinstance(identifiers, list) or len(identifiers) > 10000:
        raise ValueError("Invalid disabled user roster")
    ids = [UUID(str(value)) for value in identifiers]
    for user in User.all_objects.filter(company=company, pk__in=ids):
        User.all_objects.filter(company=company, pk=user.pk).update(
            status=User.INACTIVE, password="!", is_replica_reference=True, is_superuser=False)
        end_user_sessions(user, "ACCOUNT_DISABLED")


def _synchronize(root, instance):
    company = _company(instance["company_id"])
    saved = json.loads(_read(root, "credential.json"))
    if saved.get("installation_id") != instance["installation_id"] or saved.get("company_url") != instance["company_url"]:
        raise ValueError("Saved credential identity differs")
    expected_endpoint = instance["company_url"].rstrip("/") + "/api/v1"
    if effective_endpoint(company) != expected_endpoint or effective_token(company) != saved["credential"]:
        raise ValueError("Effective sync route or credential differs from approved installation")
    pending = _pending(company)
    try:
        response = heartbeat(instance, saved["credential"], pending)
    except HTTPError as error:
        if error.code not in {401, 403, 423}:
            raise
        grant = root / "licence-grant.json"
        if grant.exists():
            os.replace(grant, root / ("licence-grant.revoked-" + uuid4().hex + ".json"))
        return {"state": "REVOKED", "pending_count": pending, "error": "HTTP" + str(error.code)}
    if response.get("state") != "READY":
        raise ValueError("Cloud installation is not ready")
    pin = _read(root, "pinned-public-key.txt").strip()
    document = response["licence_grant"]
    verify_agency_grant(document, instance["company_id"], instance["branch_id"], instance["installation_id"], pin)
    _disable_users(company, response.get("disabled_user_ids", []))
    _save(root / "licence-grant.json", document)
    sent, received = push(company), pull(company)
    complete = all(batch.status == "SUCCESS" and not batch.ops_error for batch in (sent, received))
    blocked = _blocked(company)
    return {"state": "BLOCKED" if blocked else "CONNECTED" if complete else "RETRY",
            "pending_count": _pending(company), "blocked_count": blocked,
            "last_contact_at": timezone.now().isoformat(), "reference_refresh_at": response.get("reference_refresh_at"),
            "error": "UnsupportedLocalChanges" if blocked else "" if complete else "SyncBatchIncomplete"}


def cycle(data_dir):
    root = validate_root(data_dir)
    status = {}
    try:
        instance = load_instance(root)
        if instance["state"] != "READY":
            status = {"state": instance["state"], "pending_count": None, "error": ""}
        else:
            with system_context(), tenant_scope(TenantScope.agency()), company_operation():
                status = _synchronize(root, instance)
    except Exception as error:
        status = {"state": "RETRY", "error": type(error).__name__[:80]}
    finally:
        connections.close_all()
    state_root = root / "state"
    state_root.mkdir(mode=0o700, exist_ok=True)
    status_file = state_root / "sync-status.json"
    previous = {}
    if status_file.is_file() and not status_file.is_symlink():
        try:
            previous = json.loads(status_file.read_text())
        except (OSError, ValueError):
            pass
    # Network failure must not erase the last acknowledged contact or queue count.
    previous.update(status)
    _save(status_file, previous)
    return previous


def _restart(root):
    from .process_control import request_service_restart
    request_service_restart()
    args = [sys.executable]
    if not getattr(sys, "frozen", False):
        args += ["-m", "apps.agency.runtime"]
    os.execv(sys.executable, args + ["sync", "--data-dir", str(root)])


def run(data_dir, once=False):
    root = validate_root(data_dir)
    initial = load_instance(root)
    failures = 0
    while True:
        current = load_instance(root)
        if not once and current != initial:
            _restart(root)
        result = cycle(root)
        if once:
            return result
        failures = min(failures + 1, 5) if result["state"] in {"RETRY", "REVOKED"} else 0
        interval = max(30, min(60, int(current.get("sync_interval_seconds", 30))))
        time.sleep(min(300, interval * (2 ** failures)))
