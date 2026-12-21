"""Provision real isolated SQLite files in a clean process, then load them in another.

A subprocess intentionally avoids Django TestCase's fixed database-alias set and
exercises the same dynamic connection registration used by web workers.
"""
import os
from pathlib import Path
import subprocess
import sys
import textwrap


ERP = Path(__file__).resolve().parents[3]


def test_provision_two_physical_companies_resume_and_handover(tmp_path):
    settings_file = tmp_path / "provision_sandbox_settings.py"
    settings_file.write_text(textwrap.dedent(f"""
        from config.settings.base import *
        SAAS_ENABLED = True
        SAAS_ALLOW_SQLITE = True
        DATABASES = {{"default": {{"ENGINE": "django.db.backends.sqlite3", "NAME": {str(tmp_path / 'control.sqlite3')!r}}}}}
        TENANT_CONFIG_ROOT = {str(tmp_path / 'connections')!r}
        TENANT_DATABASE_ROOT = {str(tmp_path / 'databases')!r}
        MEDIA_ROOT = {str(tmp_path / 'media')!r}
        BACKUP_ROOT = {str(tmp_path / 'backups')!r}
        LOG_ROOT = {str(tmp_path / 'logs')!r}
        PUBLISHER_PUBLIC_KEY_FILE = {str(tmp_path / 'public.pem')!r}
        SECRET_KEY = "test-only-isolated-provisioning-process"
        PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
        REQUIRE_PRIVILEGED_MFA = False
        ALLOWED_HOSTS = ["testserver"]
    """))
    environment = dict(os.environ, DJANGO_SETTINGS_MODULE="provision_sandbox_settings",
                       PYTHONDONTWRITEBYTECODE="1", SYNC_ENABLED="1", NODE_ROLE="master",
                       PYTHONPATH=os.pathsep.join([str(tmp_path), str(ERP)]))
    script = r"""
        import django, uuid
        django.setup()
        from unittest.mock import patch
        from django.db import connections
        from apps.tenancy.bootstrap import initialize_platform
        from apps.tenancy.context import TenantScope, tenant_scope
        from apps.tenancy.provisioning import provision_company, run_provisioning
        from apps.tenancy import provisioning
        from apps.tenancy.invitations import issue_owner_invite, accept_owner_invite
        from apps.tenancy.models import Tenant
        from apps.core.models import Company, CompanySettings, CompanyOwnership
        from apps.iam.models import User
        from pathlib import Path
        from django.conf import settings
        from django.core.management import call_command
        password_file = Path(settings.TENANT_CONFIG_ROOT).parent / "initial-password.txt"
        password_file.write_text("Test-Only-General@2026", encoding="utf-8")
        password_file.chmod(0o600)
        call_command("saas_init", username="general", email="general@example.test", password_file=str(password_file), verbosity=0)
        with tenant_scope(TenantScope.control()):
            root = User.objects.get(username="general")
        with tenant_scope(TenantScope.control()):
            jobs = []
            for slug, code in [("amour-mezam", "AMOUR"), ("moghamo", "MOGHAMO")]:
                data = dict(name=code, code=code, slug=slug, country="CM", language="fr-FR", city="Douala",
                            admin_username="admin", admin_email="admin@example.test", admin_last_name="Owner", modules=["ADMIN"])
                jobs.append(provision_company(root, data, str(uuid.uuid4())))
            migrate = provisioning.migrate_company_schema
            def stopped_after_commit(*args, **kwargs):
                migrate(*args, **kwargs)
                raise RuntimeError("simulated interrupted schema acknowledgement")
            with patch.object(provisioning, "migrate_company_schema", stopped_after_commit):
                failed = run_provisioning(jobs[0])
            assert failed.status == "FAILED"
            from django.core.management import call_command
            for index, job in enumerate(jobs):
                if index == 0:
                    result = run_provisioning(job)
                else:
                    call_command("saas_worker", once=True, verbosity=0)
                    job.refresh_from_db()
                    result = job
                assert result.status == "READY", result.last_error
                job.tenant.refresh_from_db()
            assert Company.objects.count() == 1  # No company business rows in control.
            assert jobs[0].tenant.database_alias != jobs[1].tenant.database_alias
            assert connections.databases[jobs[0].tenant.database_alias]["NAME"] != connections.databases[jobs[1].tenant.database_alias]["NAME"]
            raw = issue_owner_invite(jobs[0].tenant, root)
        for index, job in enumerate(jobs):
            tenant = job.tenant
            scope = TenantScope(tenant.pk, tenant.slug, tenant.database_alias)
            with tenant_scope(scope):
                assert Company.objects.count() == 1
                assert Company.objects.get().pk == tenant.company_id
                assert CompanySettings.objects.get().phone_national_digits == 9
                assert User.objects.count() == 1
                assert CompanyOwnership.objects.get().owner_id == tenant.owner_id
                if index == 0:
                    accept_owner_invite(raw, "Test-Only-Owner@2026")
                    assert User.objects.get().check_password("Test-Only-Owner@2026")
                else:
                    assert not User.objects.get().has_usable_password()
                    assert not User.objects.get().is_active
        with tenant_scope(TenantScope.control()):
            assert run_provisioning(jobs[0]).status == "READY"
        with tenant_scope(TenantScope(jobs[0].tenant.pk, "amour-mezam", jobs[0].tenant.database_alias)):
            assert User.objects.get().check_password("Test-Only-Owner@2026")
        # A mistakenly placed database from another company must be refused
        # before migrations can alter its schema or migration ledger.
        import hashlib, sqlite3
        from pathlib import Path
        from apps.tenancy.infrastructure import ensure_company_database
        with tenant_scope(TenantScope.control()):
            data = dict(name="Wrong file", code="WRONG", slug="wrong-company", country="CM", language="fr-FR", city="Douala",
                        admin_username="admin", admin_email="admin@example.test", admin_last_name="Owner", modules=["ADMIN"])
            wrong = provision_company(root, data, str(uuid.uuid4()))
            record = ensure_company_database(wrong.tenant)
            filename = Path(record["connection"]["NAME"])
            with sqlite3.connect(filename) as foreign:
                foreign.execute("CREATE TABLE core_company (id varchar(32) PRIMARY KEY, code varchar(20), is_active bool, created_at datetime, updated_at datetime)")
                foreign.execute("INSERT INTO core_company VALUES (?, 'FOREIGN', 1, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)", [uuid.uuid4().hex])
            before = hashlib.sha256(filename.read_bytes()).hexdigest()
            assert run_provisioning(wrong).status == "FAILED"
            assert hashlib.sha256(filename.read_bytes()).hexdigest() == before
        connections.close_all()
    """
    completed = subprocess.run([sys.executable, "-c", textwrap.dedent(script)], cwd=ERP, env=environment,
                               capture_output=True, text=True, timeout=600)
    assert completed.returncode == 0, completed.stdout[-4000:] + completed.stderr[-4000:]
    probe = r"""
        import django
        django.setup()
        from django.test import Client
        from django.db import connections
        from apps.tenancy.context import current_scope
        client = Client()
        response = client.post("/amour-mezam/connexion/", {"username":"admin", "password":"Test-Only-Owner@2026"})
        assert response.status_code == 302, response.content[:1000]
        assert response["Location"].startswith("/amour-mezam/")
        assert client.get("/amour-mezam/moi/session/etat/").status_code == 200
        # The same username in the other physical database is still inactive.
        response = client.post("/moghamo/connexion/", {"username":"admin", "password":"Test-Only-Owner@2026"})
        assert response.status_code == 200
        assert not [name for name in response.cookies if name.startswith("sessionid_")]
        assert current_scope() is None
        connections.close_all()
    """
    checked = subprocess.run([sys.executable, "-c", textwrap.dedent(probe)], cwd=ERP, env=environment,
                             capture_output=True, text=True, timeout=60)
    assert checked.returncode == 0, checked.stdout[-4000:] + checked.stderr[-4000:]
