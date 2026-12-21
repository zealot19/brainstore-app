"""Opt-in native export/restore on the dedicated disposable PostgreSQL server."""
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


def test_real_postgres_native_export_and_clean_restore(tmp_path):
    configuration = os.environ.get("BRAINSTORE_SAAS_PG_TEST_CONFIG")
    binaries = os.environ.get("BRAINSTORE_SAAS_PG_BIN")
    if not configuration or not binaries:
        pytest.skip("Dedicated PostgreSQL export verifier not configured")
    import psycopg
    from psycopg import sql
    admin = json.loads(Path(configuration).read_text())
    name = "control_"+uuid.uuid4().hex
    control = dict(ENGINE="django.db.backends.postgresql", NAME=name, USER=name, PASSWORD=secrets.token_urlsafe(32),
                   HOST=admin["HOST"], PORT=admin["PORT"], OPTIONS={"sslmode": "disable"})
    provisioner = dict(NAME="postgres", OPTIONS={"sslmode": "disable"}, **{key: admin[key] for key in ("USER", "PASSWORD", "HOST", "PORT")})
    with psycopg.connect(dbname="postgres", user=admin["USER"], password=admin["PASSWORD"], host=admin["HOST"], port=admin["PORT"], autocommit=True) as connection:
        connection.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD {}").format(sql.Identifier(name), sql.Literal(control["PASSWORD"])))
        connection.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(sql.Identifier(name), sql.Identifier(name)))
    private = tmp_path/"connections.json"
    private.write_text(json.dumps(dict(control=control, provisioner=provisioner))); private.chmod(0o600)
    (tmp_path/"pg_export_settings.py").write_text(textwrap.dedent(f"""
        from config.settings.base import *
        import json
        _private = json.load(open({str(private)!r}))
        SAAS_ENABLED = True
        DATABASES = {{"default": _private["control"]}}
        TENANT_POSTGRES_PROVISIONING = _private["provisioner"]
        TENANT_CONFIG_ROOT = {str(tmp_path/'manifests')!r}
        MEDIA_ROOT = {str(tmp_path/'media')!r}
        BACKUP_ROOT = {str(tmp_path/'backups')!r}
        PUBLISHER_PUBLIC_KEY_FILE = {str(tmp_path/'public.pem')!r}
        SECRET_KEY = "isolated-native-postgres-test-only"
        PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
        REQUIRE_PRIVILEGED_MFA = False
        SAAS_PG_DUMP = {str(Path(binaries)/'pg_dump')!r}
        SAAS_PG_RESTORE = {str(Path(binaries)/'pg_restore')!r}
    """))
    script = r"""
        import django, uuid
        django.setup()
        from pathlib import Path
        from django.conf import settings
        from django.core.files.base import ContentFile
        from apps.tenancy.bootstrap import initialize_platform
        from apps.tenancy.context import TenantScope, tenant_scope
        from apps.tenancy.provisioning import provision_company, run_provisioning
        from apps.tenancy.invitations import issue_owner_invite, accept_owner_invite
        from apps.tenancy.exports import export_company, run_company_export, export_path
        from apps.tenancy.restore_verify import verify_company_export
        from apps.tenancy.keys import recovery_material
        from apps.core.models import Attachment, Draft
        root = initialize_platform("general", "general@example.test", "Test-Only-General@2026")
        with tenant_scope(TenantScope.control()):
            data = dict(name="Amour Mezam", code="AMOUR", slug="amour-mezam", country="CM", language="fr-FR", city="Douala",
                        admin_username="admin", admin_email="admin@example.test", admin_last_name="Owner", modules=["ADMIN"])
            provision = provision_company(root, data, str(uuid.uuid4()))
            assert run_provisioning(provision).status == "READY"
            tenant = provision.tenant
            tenant.refresh_from_db()
            proof = issue_owner_invite(tenant, root)
        scope = TenantScope(tenant.pk, tenant.slug, tenant.database_alias)
        with tenant_scope(scope):
            owner = accept_owner_invite(proof, "Test-Only-Owner@2026")
            draft = Draft.objects.create(company=owner.company, user=owner, screen="cash", data={"amount_xaf": 50000})
            attachment = Attachment(company=owner.company, object_type="core.draft", object_id=draft.pk, file_name="evidence.txt", uploaded_by=owner)
            attachment.file.save("evidence.txt", ContentFile(b"native-pg-evidence"), save=True)
            job = export_company(tenant, owner)
        with tenant_scope(TenantScope.control()):
            result = run_company_export(job)
        assert result.status == "COMPLETE", result.last_error
        with tenant_scope(scope):
            package = export_path(result, owner)
            keys = Path(settings.BACKUP_ROOT)/"recovery.json"
            keys.write_bytes(recovery_material()); keys.chmod(0o600)
        destination = Path(settings.BACKUP_ROOT)/"isolated-verification"
        report = verify_company_export(package, destination, recovery_file=keys, postgres=settings.TENANT_POSTGRES_PROVISIONING)
        assert report["verified"]
        assert report["tables"]["core_draft"]["rows"] == 1
        assert (destination/"media"/attachment.file.name).read_bytes() == b"native-pg-evidence"
        from apps.tenancy.infrastructure import _pg_connect
        definition = __import__("json").loads((destination/"isolated-connection.json").read_text())
        with _pg_connect(definition) as connection:
            assert connection.execute("SELECT code FROM core_company").fetchall() == [("AMOUR",)]
            assert not any(connection.execute("SELECT rolsuper,rolcreatedb,rolcreaterole,rolbypassrls FROM pg_roles WHERE rolname=current_user").fetchone())
        print("PASS: native PostgreSQL dump, isolated ordinary-role restore, all-table reconciliation and private file bytes")
    """
    environment = dict(os.environ, DJANGO_SETTINGS_MODULE="pg_export_settings", PYTHONDONTWRITEBYTECODE="1",
                       PYTHONPATH=os.pathsep.join([str(tmp_path), str(ERP)]))
    result = subprocess.run([sys.executable, "-c", textwrap.dedent(script)], cwd=ERP, env=environment,
                            capture_output=True, text=True, timeout=900)
    assert result.returncode == 0, result.stdout[-2000:]+result.stderr[-4000:]
