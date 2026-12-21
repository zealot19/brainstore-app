"""Opt-in physical PostgreSQL isolation, using a dedicated disposable server.

BRAINSTORE_SAAS_PG_TEST_CONFIG names a private JSON connection file. Never point
this at an existing application's server: this test creates databases and roles.
"""
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import textwrap
import uuid

import pytest

ERP = Path(__file__).resolve().parents[3]


def test_real_postgres_company_roles_and_control_boundary(tmp_path):
    configuration = os.environ.get("BRAINSTORE_SAAS_PG_TEST_CONFIG")
    if not configuration:
        pytest.skip("Dedicated PostgreSQL provisioning test server not configured")
    import psycopg
    from psycopg import sql
    admin = json.loads(Path(configuration).read_text())
    role = "control_" + uuid.uuid4().hex
    ordinary = dict(ENGINE="django.db.backends.postgresql", NAME=role, USER=role,
                    PASSWORD=secrets.token_urlsafe(32), HOST=admin["HOST"], PORT=admin["PORT"],
                    OPTIONS={"sslmode": "disable"})
    privileged = {key: admin[key] for key in ("USER", "PASSWORD", "HOST", "PORT")}
    privileged.update(NAME="postgres", OPTIONS={"sslmode": "disable"})
    with psycopg.connect(dbname="postgres", user=admin["USER"], password=admin["PASSWORD"],
                          host=admin["HOST"], port=admin["PORT"], autocommit=True) as conn:
        conn.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD {}")
                     .format(sql.Identifier(role), sql.Literal(ordinary["PASSWORD"])))
        conn.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0")
                     .format(sql.Identifier(role), sql.Identifier(role)))
    private = tmp_path / "postgres-connections.json"
    private.write_text(json.dumps(dict(control=ordinary, provisioner=privileged)))
    private.chmod(0o600)
    (tmp_path / "pg_provision_settings.py").write_text(textwrap.dedent(f"""
        from config.settings.base import *
        import json
        with open({str(private)!r}) as source:
            _connections = json.load(source)
        SAAS_ENABLED = True
        DATABASES = {{"default": _connections["control"]}}
        TENANT_POSTGRES_PROVISIONING = _connections["provisioner"]
        TENANT_CONFIG_ROOT = {str(tmp_path / 'manifests')!r}
        MEDIA_ROOT = {str(tmp_path / 'media')!r}
        PUBLISHER_PUBLIC_KEY_FILE = {str(tmp_path / 'public.pem')!r}
        SECRET_KEY = "isolated-postgres-test-process-only"
        PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
        REQUIRE_PRIVILEGED_MFA = False
    """))
    script = r"""
        import django, uuid
        django.setup()
        from django.conf import settings
        from django.db import connections
        from apps.tenancy.bootstrap import initialize_platform
        from apps.tenancy.context import TenantScope, tenant_scope
        from apps.tenancy.provisioning import provision_company, run_provisioning
        from apps.tenancy.infrastructure import read_manifest, _pg_connect
        from apps.core.models import Company
        from apps.iam.models import User
        root = initialize_platform("general", "general@example.test", "Test-Only-General@2026")
        records = []
        with tenant_scope(TenantScope.control()):
            for slug in ("amour-mezam", "moghamo"):
                data = dict(name=slug, code=slug.upper(), slug=slug, country="CM", language="fr-FR", city="Douala",
                            admin_username="admin", admin_email="admin@example.test", admin_last_name="Owner", modules=["ADMIN"])
                job = provision_company(root, data, str(uuid.uuid4()))
                result = run_provisioning(job)
                assert result.status == "READY", (result.phase, result.last_error)
                records.append((job.tenant, read_manifest(job.tenant)["connection"]))
            assert Company.objects.count() == 1
        for tenant, definition in records:
            with tenant_scope(TenantScope(tenant.pk, tenant.slug, tenant.database_alias)):
                assert Company.objects.get().pk == tenant.company_id
                owner = User.objects.get()
                assert owner.pk == tenant.owner_id and not owner.is_active and not owner.has_usable_password()
                owner.last_name = "Changed locally"
                owner.save(update_fields=["last_name"])
                assert User.objects.get().last_name == "Changed locally"
            with _pg_connect(definition) as conn:
                flags = conn.execute("SELECT rolsuper,rolcreatedb,rolcreaterole,rolreplication,rolbypassrls FROM pg_roles WHERE rolname=current_user").fetchone()
                assert not any(flags), "Ordinary tenant role has privileged capabilities"
                assert not conn.execute("SELECT 1 FROM pg_auth_members WHERE member=(SELECT oid FROM pg_roles WHERE rolname=current_user)").fetchone()
                assert not conn.execute("SELECT has_schema_privilege(current_user,'public','CREATE')").fetchone()[0]
                other = next(d for t,d in records if t.pk != tenant.pk)
                assert not conn.execute("SELECT has_database_privilege(current_user,%s,'CONNECT')", [other["NAME"]]).fetchone()[0], "Foreign company CONNECT is granted"
                assert not conn.execute("SELECT has_database_privilege(current_user,%s,'CONNECT')", [settings.DATABASES["default"]["NAME"]]).fetchone()[0], "Control database CONNECT is granted to tenant"
            import psycopg
            for forbidden in [other["NAME"], settings.DATABASES["default"]["NAME"]]:
                try:
                    _pg_connect(definition, database=forbidden).close()
                except psycopg.OperationalError:
                    pass
                else:
                    raise AssertionError("Tenant established a forbidden database connection")
        connections.close_all()
    """
    environment = dict(os.environ, DJANGO_SETTINGS_MODULE="pg_provision_settings",
                       PYTHONDONTWRITEBYTECODE="1", SYNC_ENABLED="1", NODE_ROLE="master",
                       PYTHONPATH=os.pathsep.join([str(tmp_path), str(ERP)]))
    completed = subprocess.run([sys.executable, "-c", textwrap.dedent(script)], cwd=ERP,
                               env=environment, capture_output=True, text=True, timeout=600)
    assert completed.returncode == 0, completed.stdout[-2500:] + completed.stderr[-2500:]
