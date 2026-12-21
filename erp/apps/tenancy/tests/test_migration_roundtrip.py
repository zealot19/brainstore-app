"""Real legacy SQLite files migrate into an unpublished isolated company DB."""
import json
import os
from pathlib import Path
import subprocess
import sys
import textwrap
import uuid
import secrets as random_secrets
import pytest
from cryptography.fernet import Fernet

ERP = Path(__file__).resolve().parents[3]


@pytest.mark.parametrize("target_backend", ["sqlite", "postgres"])
def test_legacy_physical_company_dry_run_preserves_source_and_all_evidence(tmp_path, target_backend):
    if target_backend == "postgres" and not os.environ.get("BRAINSTORE_SAAS_PG_TEST_CONFIG"):
        pytest.skip("Dedicated disposable PostgreSQL migration server not configured")
    secrets = tmp_path/"source-keys.json"
    secrets.write_text(json.dumps({"field_key": Fernet.generate_key().decode()}));secrets.chmod(0o600)
    (tmp_path/"legacy_build_settings.py").write_text(textwrap.dedent(f"""
        from config.settings.base import *
        import json
        SAAS_ENABLED = False
        DATABASES = {{"default": {{"ENGINE": "django.db.backends.sqlite3", "NAME": {str(tmp_path/'legacy.sqlite3')!r}}}}}
        class NoMigrations(dict):
            def __contains__(self, item): return True
            def __getitem__(self, item): return None
        MIGRATION_MODULES = NoMigrations()
        MEDIA_ROOT = {str(tmp_path/'legacy-media')!r}
        FIELD_ENCRYPTION_KEY = json.load(open({str(secrets)!r}))["field_key"]
        SECRET_KEY = "synthetic-legacy-source-only"
        PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
    """))
    build = r"""
        import django,json,uuid
        django.setup()
        from pathlib import Path
        from django.conf import settings
        from django.core.management import call_command
        from django.core.files.base import ContentFile
        from django.utils import timezone
        from apps.core.models import Company,CompanySettings,Branch,Draft,Attachment
        from apps.iam.models import User,Profile
        from apps.accounting.seeds import seed_company
        from apps.accounting import services
        from tests_support.accounting import post
        from apps.treasury.models import Treasury,MobileMoneyAccount,MobileMoneyIntent
        from apps.core.crypto import encrypt
        from apps.sync.models import ChangeLog
        call_command("migrate",run_syncdb=True,verbosity=0,interactive=False)
        company=Company.objects.create(code="AMOUR")
        CompanySettings.objects.create(company=company,name="Amour Mezam",legal_name="Amour Mezam",city="Bamenda")
        branch=Branch.objects.create(company=company,code="HQ",name="Head office",city="Bamenda")
        owner=User(company=company,username="admin",work_email="admin@amour.example.test",last_name="Owner",is_superuser=True,default_branch=branch)
        owner.set_password("Legacy-Owner@2026");owner.save()
        profile=Profile.objects.create(company=company,name="Office")
        owner.profiles.add(profile);owner.branches.add(branch)
        seed_company(company)
        posted=post({"admin":owner,"branch":branch,"year":services.current_year(company)},[("5711",50000,0),("7061",0,50000)])
        draft=Draft.objects.create(company=company,user=owner,screen="cash",data={"amount_xaf":50000})
        attachment=Attachment(company=company,object_type="accounting.entry",object_id=posted.pk,file_name="proof.txt",uploaded_by=owner,size=13)
        attachment.file.save("proof.txt",ContentFile(b"legacy-proof!"),save=True)
        treasury=Treasury.objects.create(company=company,branch=branch,code="MOMO",label="Mobile money",kind="MOBILE_MONEY")
        account=MobileMoneyAccount.objects.create(company=company,treasury=treasury,label="Merchant",credentials_enc=encrypt("legitimate-legacy-provider-config"))
        intent=MobileMoneyIntent.objects.create(company=company,account=account,created_by=owner,amount=50000,request_key="preserve-original-request",request_hash="a"*64,payer_enc=encrypt("+237677123456"))
        change=ChangeLog.objects.create(entity="core.draft",object_id=draft.pk,op="upsert",version=timezone.now(),payload={"company_id":str(company.pk),"data":draft.data})
        foreign=Company.objects.create(code="MOGHAMO")
        CompanySettings.objects.create(company=foreign,name="Foreign company",legal_name="Foreign company")
        # Exercise an older source schema; no migration may be run on it.
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("ALTER TABLE core_companysettings DROP COLUMN phone_national_digits")
        metadata={"company_id":str(company.pk),"owner_id":str(owner.pk),"posted_id":str(posted.pk),"draft_id":str(draft.pk),
            "attachment":attachment.file.name,"provider_id":str(intent.provider_reference),"intent_id":str(intent.pk),"outbox_id":change.pk,
            "posted_lines":[[line.pk,str(line.account_id),line.debit,line.credit] for line in posted.lines.all()]}
        path=Path(settings.MEDIA_ROOT).parent/"expected.json";path.write_text(json.dumps(metadata));path.chmod(0o600)
    """
    environment = dict(os.environ, DJANGO_SETTINGS_MODULE="legacy_build_settings", PYTHONDONTWRITEBYTECODE="1",
                       PYTHONPATH=os.pathsep.join([str(tmp_path), str(ERP)]))
    built = subprocess.run([sys.executable,"-c",textwrap.dedent(build)],cwd=ERP,env=environment,capture_output=True,text=True,timeout=180)
    assert built.returncode == 0, built.stdout[-1000:]+built.stderr[-3000:]
    control = {"ENGINE":"django.db.backends.sqlite3","NAME":str(tmp_path/"control.sqlite3")}
    provisioner = {}
    if target_backend == "postgres":
        import psycopg
        from psycopg import sql
        admin = json.loads(Path(os.environ["BRAINSTORE_SAAS_PG_TEST_CONFIG"]).read_text())
        role = "control_"+uuid.uuid4().hex
        control = {"ENGINE":"django.db.backends.postgresql","NAME":role,"USER":role,"PASSWORD":random_secrets.token_urlsafe(32),
                   "HOST":admin["HOST"],"PORT":admin["PORT"],"OPTIONS":{"sslmode":"disable"}}
        provisioner = dict(NAME="postgres",OPTIONS={"sslmode":"disable"},**{key:admin[key] for key in ("HOST","PORT","USER","PASSWORD")})
        with psycopg.connect(dbname="postgres",user=admin["USER"],password=admin["PASSWORD"],host=admin["HOST"],port=admin["PORT"],autocommit=True) as connection:
            connection.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD {}").format(sql.Identifier(role),sql.Literal(control["PASSWORD"])))
            connection.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(sql.Identifier(role),sql.Identifier(role)))
            connection.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(sql.Identifier(role)))
    private_connections=tmp_path/"target-connections.json"
    private_connections.write_text(json.dumps({"control":control,"provisioner":provisioner}));private_connections.chmod(0o600)
    (tmp_path/"migration_target_settings.py").write_text(textwrap.dedent(f"""
        from config.settings.base import *
        SAAS_ENABLED = True
        SAAS_ALLOW_SQLITE = True
        import json
        _target = json.load(open({str(private_connections)!r}))
        DATABASES = {{"default": _target["control"]}}
        TENANT_POSTGRES_PROVISIONING = _target["provisioner"]
        TENANT_CONFIG_ROOT = {str(tmp_path/'connections')!r}
        TENANT_DATABASE_ROOT = {str(tmp_path/'databases')!r}
        MEDIA_ROOT = {str(tmp_path/'target-media')!r}
        BACKUP_ROOT = {str(tmp_path/'target-backups')!r}
        SECRET_KEY = "different-target-platform-secret"
        PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
        REQUIRE_PRIVILEGED_MFA = False
    """))
    verify = r"""
        import django,json,hashlib,sqlite3
        django.setup()
        from pathlib import Path
        from django.conf import settings
        from apps.tenancy.migration import register_legacy_source,migrate_company
        from apps.tenancy.context import TenantScope,tenant_scope
        from apps.core.crypto import decrypt
        from apps.core.models import Company
        from apps.iam.models import User
        from apps.treasury.models import MobileMoneyIntent,MobileMoneyAccount
        from apps.sync.models import ChangeLog
        root=Path(settings.TENANT_CONFIG_ROOT).parent
        expected=json.loads((root/"expected.json").read_text())
        config=root/"legacy-source.json"
        config.write_text(json.dumps({"database":{"ENGINE":"django.db.backends.sqlite3","NAME":str(root/"legacy.sqlite3")}}));config.chmod(0o600)
        alias,_=register_legacy_source(config)
        source=root/"legacy.sqlite3";before=hashlib.sha256(source.read_bytes()).hexdigest()
        key=json.loads((root/"source-keys.json").read_text())["field_key"]
        destination=root/"dry-run"
        key_file=root/"source-field-key.txt";key_file.write_text(key);key_file.chmod(0o600)
        from django.core.management import call_command
        import io
        output=io.StringIO()
        call_command("saas_migrate_company",source_config=str(config),company=expected["company_id"],
                     destination=str(destination),source_media_root=str(root/"legacy-media"),legacy_field_key_file=str(key_file),source_quiesced=True,stdout=output)
        report=json.loads((destination/"migration-report.json").read_text())
        assert report["state"]=="VERIFIED_AWAITING_APPROVAL",report
        assert not report["activation_allowed"]
        assert hashlib.sha256(source.read_bytes()).hexdigest()==before
        assert migrate_company(alias,expected["company_id"],destination,source_media_root=root/"legacy-media",legacy_field_key=key,source_quiesced=True)["reused"]
        target=report["target"]
        scope=TenantScope(__import__("uuid").UUID(target["tenant_id"]),target["slug"],target["database_alias"])
        with tenant_scope(scope):
            assert Company.objects.count()==1 and Company.objects.get().code=="AMOUR"
            owner=User.objects.get(pk=expected["owner_id"])
            assert owner.check_password("Legacy-Owner@2026")
            assert owner.profiles.count()==owner.branches.count()==1
            intent=MobileMoneyIntent.objects.get(pk=expected["intent_id"])
            assert str(intent.provider_reference)==expected["provider_id"] and intent.request_key=="preserve-original-request"
            assert decrypt(intent.payer_enc)=="+237677123456"
            assert decrypt(MobileMoneyAccount.objects.get().credentials_enc)=="legitimate-legacy-provider-config"
            assert ChangeLog.objects.get().pk==expected["outbox_id"]
            from apps.accounting.models import Entry
            entry=Entry.objects.get(pk=expected["posted_id"])
            assert entry.status=="VALIDATED" and entry.total_debit==entry.total_credit==50000
            assert [[line.pk,str(line.account_id),line.debit,line.credit] for line in entry.lines.all()]==expected["posted_lines"]
            from apps.tenancy.storage import media_root
            assert (media_root()/expected["attachment"]).read_bytes()==b"legacy-proof!"
        # No company directory publication or source cutover happens in a dry run.
        from django.db import connections
        if settings.DATABASES["default"]["ENGINE"] == "django.db.backends.postgresql":
            with connections[target["database_alias"]].cursor() as c:
                c.execute("SELECT rolsuper,rolcreatedb,rolcreaterole,rolbypassrls FROM pg_roles WHERE rolname=current_user")
                assert not any(c.fetchone())
            with connections["default"].cursor() as c:
                c.execute("SELECT to_regclass('public.tenancy_tenant')")
                assert c.fetchone()[0] is None
        control=Path(settings.DATABASES["default"]["NAME"])
        if settings.DATABASES["default"]["ENGINE"] == "django.db.backends.sqlite3" and control.exists():
            with sqlite3.connect(control) as c:
                if c.execute("SELECT count(*) FROM sqlite_master WHERE name='tenancy_tenant'").fetchone()[0]:
                    assert c.execute("SELECT count(*) FROM tenancy_tenant").fetchone()[0]==0
        # An actual cutover is tested only in this disposable control database.
        from apps.tenancy.bootstrap import initialize_platform
        from apps.tenancy.adoption import activate_migration
        from apps.tenancy.models import Tenant,MigrationActivation
        from apps.core.models import CompanyOwnership
        from apps.iam.models import UserSession
        from apps.audit.models import AuditEvent
        from django.db import DatabaseError
        from unittest.mock import patch
        general=initialize_platform("general", "general@example.test", "Test-Only-General@2026")
        options=dict(source_alias=alias,slug="amour-mezam",confirmation="AMOUR",reason="Approved disposable migration test",
            password="Test-Only-General@2026",source_media_root=root/"legacy-media",legacy_field_key=key,source_quiesced=True)
        with tenant_scope(TenantScope.control()):
            with patch("apps.tenancy.adoption.finalize_activation",side_effect=DatabaseError("simulated lost central acknowledgement")):
                try:activate_migration(destination/"migration-report.json",general,**options)
                except DatabaseError:pass
                else:raise AssertionError("Expected interrupted acknowledgement")
            job=MigrationActivation.objects.get()
            assert job.status=="FAILED" and Tenant.objects.get().status=="PROVISIONING"
            with tenant_scope(scope):
                assert CompanyOwnership.objects.get().owner_id==owner.pk
                receipt=AuditEvent.objects.get(function="migration_activate")
                receipt_id=receipt.pk
            completed=activate_migration(destination/"migration-report.json",general,**options)
            assert completed.status=="READY" and Tenant.objects.get().status=="READY"
            with tenant_scope(scope):
                assert AuditEvent.objects.filter(function="migration_activate").count()==1
                assert AuditEvent.objects.get(function="migration_activate").pk==receipt_id
                session=UserSession.objects.create(user_id=owner.pk,session_key_hash="post-cutover")
            assert activate_migration(destination/"migration-report.json",general,**options).pk==completed.pk
            with tenant_scope(scope):
                session.refresh_from_db();assert session.ended_at is None
                assert Company.objects.count()==1 and Company.objects.get().code=="AMOUR"
        assert hashlib.sha256(source.read_bytes()).hexdigest()==before
        print("PASS: isolated migration preserved source checksum, UUIDs, M2M, posted/provider/outbox/draft state and uploaded bytes")
    """
    environment["DJANGO_SETTINGS_MODULE"]="migration_target_settings"
    checked=subprocess.run([sys.executable,"-c",textwrap.dedent(verify)],cwd=ERP,env=environment,capture_output=True,text=True,timeout=1800)
    assert checked.returncode==0, checked.stdout[-2000:]+checked.stderr[-4000:]
