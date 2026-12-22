"""Company operations share a gate; native capture takes exclusive ownership.

PostgreSQL uses its cross-process/database-local advisory locks. SQLite preview
uses an OS lock beside private data. Windows SQLite uses exclusive byte locks;
production hosted deployments use PostgreSQL's shared-reader implementation.
"""
from contextlib import contextmanager
from contextvars import ContextVar
import os
from pathlib import Path
import time

from django.conf import settings
from django.db import connections
from .context import current_scope

_held = ContextVar("company_capture_guards", default={})


class CaptureBusy(TimeoutError):
    pass


@contextmanager
def company_operation(*, exclusive=False):
    scope = current_scope()
    if not(getattr(settings, "SAAS_ENABLED", False) or getattr(settings,"AGENCY_MODE",False)) or scope is None or scope.mode not in {"tenant","agency"}:
        yield
        return
    identifier = str(scope.tenant_id)
    held = _held.get()
    previous = held.get(identifier)
    if previous is not None and previous["active"]:
        if exclusive and not previous["exclusive"]:
            raise CaptureBusy("Queue company capture outside an active employee operation")
        yield
        return
    permit = {"active": False, "exclusive": exclusive}
    limit = time.monotonic()+float(getattr(settings, "TENANT_LOCK_TIMEOUT", 45))
    connection = connections[scope.database]
    stream = None
    postgres = connection.vendor == "postgresql"
    lock_id = int.from_bytes(scope.tenant_id.bytes[:8], "big") & ((1<<63)-1)
    suffix = "" if exclusive else "_shared"
    try:
        if not postgres:
            root = getattr(settings, "TENANT_LOCK_ROOT", None)
            if root is None:
                root = Path(settings.TENANT_CONFIG_ROOT)/"locks"
            root = Path(root).resolve()
            root.mkdir(parents=True, mode=0o700, exist_ok=True)
            path = root/(scope.tenant_id.hex+".lock")
            stream = os.fdopen(os.open(path, os.O_RDWR|os.O_CREAT|getattr(os, "O_NOFOLLOW", 0), 0o600), "r+b")
            if os.name == "nt" and path.stat().st_size == 0:
                stream.write(b"0"); stream.flush()
        while True:
            if postgres:
                with connection.cursor() as cursor:
                    cursor.execute("SELECT pg_try_advisory_lock"+suffix+"(%s)", [lock_id])
                    acquired = cursor.fetchone()[0]
            else:
                try:
                    if os.name == "nt":
                        import msvcrt
                        stream.seek(0); msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                    else:
                        import fcntl
                        fcntl.flock(stream.fileno(), (fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH)|fcntl.LOCK_NB)
                    acquired = True
                except (BlockingIOError, OSError):
                    acquired = False
            if acquired:
                break
            if time.monotonic() >= limit:
                raise CaptureBusy("Company capture or maintenance is in progress; retry shortly")
            time.sleep(0.025)
        permit["active"] = True
        token = _held.set(dict(held, **{identifier: permit}))
        try:
            yield
        finally:
            _held.reset(token)
    finally:
        if permit["active"]:
            permit["active"] = False
            if postgres:
                if connection.connection is not None:
                    with connection.cursor() as cursor:
                        cursor.execute("SELECT pg_advisory_unlock"+suffix+"(%s)", [lock_id])
            elif os.name == "nt":
                import msvcrt
                stream.seek(0); msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream.fileno(), fcntl.LOCK_UN)
        if stream is not None:
            stream.close()
