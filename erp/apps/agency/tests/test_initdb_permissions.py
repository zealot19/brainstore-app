"""Model PostgreSQL's restricted token, which cannot use the Administrators ACL."""
from pathlib import Path
from types import SimpleNamespace
import ctypes
import os
import pytest


def test_restricted_initdb_gets_temporary_user_access_then_only_database_service(tmp_path,monkeypatch):
    from apps.agency import runtime_setup as setup
    sid="*S-1-5-21-111-222-333-1001"
    root=tmp_path/"Agency";binary=tmp_path/"bin";binary.mkdir()
    for name in ("initdb.exe","pg_ctl.exe","postgres.exe","pg_dump.exe"):(binary/name).touch()
    dbroot=tmp_path/"AgencyDatabase";access={}
    # The installer refuses to initialize without the deployment's approved HTTPS uplink.
    monkeypatch.setenv("BRAINSTORE_UPLINK_URL","https://cloud.example.test")
    monkeypatch.setattr(setup,"os",SimpleNamespace(name="nt",environ=dict(os.environ)))
    monkeypatch.setattr(ctypes,"windll",SimpleNamespace(shell32=SimpleNamespace(IsUserAnAdmin=lambda:True)),raising=False)
    monkeypatch.setattr(setup,"installer_identity",lambda:sid,raising=False)
    def protect(path,identities=()):
        access.setdefault(Path(path),set()).update(identities)
    class ServiceStartReached(Exception):pass
    def checked(arguments):
        executable=Path(str(arguments[0])).name
        if executable=="initdb.exe":
            if sid not in access.get(dbroot,set()):raise PermissionError("Restricted initdb cannot use the Administrators grant")
            (dbroot/"data").mkdir()
        if executable=="icacls.exe" and "/remove:g" in arguments:
            access[Path(arguments[1])].discard(arguments[-1])
        if executable=="sc.exe" and arguments[1]=="start":
            assert sid not in access[dbroot]
            assert "NT SERVICE\\BrainStoreDatabase" in access[dbroot]
            assert not (dbroot/"owner-password").exists()
            raise ServiceStartReached()
    monkeypatch.setattr(setup,"protect",protect)
    monkeypatch.setattr(setup,"checked",checked)
    with pytest.raises(ServiceStartReached):setup.initialize(root,binary)


def test_initialize_refuses_a_missing_uplink_before_creating_anything(tmp_path,monkeypatch):
    from apps.agency import runtime_setup as setup
    from apps.agency.enrollment import EnrollmentError
    root=tmp_path/"Agency";binary=tmp_path/"bin";binary.mkdir()
    for name in ("initdb.exe","pg_ctl.exe","postgres.exe","pg_dump.exe"):(binary/name).touch()
    monkeypatch.delenv("BRAINSTORE_UPLINK_URL",raising=False)
    monkeypatch.setattr(setup,"os",SimpleNamespace(name="nt",environ=dict(os.environ)))
    monkeypatch.setattr(ctypes,"windll",SimpleNamespace(shell32=SimpleNamespace(IsUserAnAdmin=lambda:True)),raising=False)
    with pytest.raises(EnrollmentError):setup.initialize(root,binary)
    assert not root.exists() and not (tmp_path/"AgencyDatabase").exists()
