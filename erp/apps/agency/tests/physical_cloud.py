"""Build an isolated, actually migrated SaaS source for agency integration tests."""
import json
import os
from pathlib import Path
import subprocess
import sys
import textwrap


def migrated_package(tmp_path):
    root=tmp_path/"physical-cloud";root.mkdir(mode=0o700)
    settings_file=tmp_path/"physical_cloud_settings.py"
    settings_file.write_text(textwrap.dedent(f"""
        from config.settings.base import *
        SAAS_ENABLED=True
        SAAS_ALLOW_SQLITE=True
        DATABASES={{"default":{{"ENGINE":"django.db.backends.sqlite3","NAME":{str(root/"control.sqlite3")!r}}}}}
        TENANT_CONFIG_ROOT={str(root/"connections")!r}
        TENANT_DATABASE_ROOT={str(root/"databases")!r}
        TENANT_KEY_ROOT={str(root/"company-keys")!r}
        TENANT_LOCK_ROOT={str(root/"capture-locks")!r}
        MEDIA_ROOT={str(root/"media")!r}
        BACKUP_ROOT={str(root/"backups")!r}
        LOG_ROOT={str(root/"logs")!r}
        SECRET_KEY="isolated-physical-cloud-test-only"
        LICENCE_SECRET="isolated-physical-cloud-test-issuer-only"
        PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"]
        REQUIRE_PRIVILEGED_MFA=False
        EMAIL_BACKEND="django.core.mail.backends.dummy.EmailBackend"
    """))
    password=root/"initial-password.txt";password.write_text("Test-Only-General@2026");password.chmod(0o600)
    script=r"""
        import django,json,uuid
        from pathlib import Path
        django.setup()
        from django.conf import settings
        from django.core.management import call_command
        from django.core.files.base import ContentFile
        from django.utils import timezone
        from django.db import connections
        from apps.tenancy.context import tenant_scope,TenantScope
        from apps.tenancy.provisioning import provision_company,run_provisioning
        from apps.tenancy.invitations import issue_owner_invite,accept_owner_invite
        from apps.iam.models import User,Profile
        from apps.core.models import Company,Branch
        root=Path(settings.TENANT_CONFIG_ROOT).parent
        call_command("saas_init",username="general",email="general@example.test",password_file=str(root/"initial-password.txt"),verbosity=0)
        with tenant_scope(TenantScope.control()):
            general=User.objects.get(username="general")
            data=dict(name="Amour Mezam integration",code="AMOUR",slug="amour-mezam",country="CM",language="fr-FR",city="Douala",
                admin_username="admin",admin_email="admin@example.test",admin_last_name="Owner",modules=["ADMIN"])
            job=run_provisioning(provision_company(general,data,str(uuid.uuid4())))
            assert job.status=="READY",job.last_error
            job.tenant.refresh_from_db();tenant=job.tenant
            invite=issue_owner_invite(tenant,general)
        with tenant_scope(TenantScope(tenant.pk,tenant.slug,tenant.database_alias)):
            owner=accept_owner_invite(invite,"Test-Only-Owner@2026")
            company=Company.objects.get(pk=tenant.company_id)
            branch=Branch.objects.create(company=company,code="DLA",name="Douala agency",city="Douala")
            staff=User(company=company,username="local.employee",work_email="local.employee@example.test",last_name="Employee",
                default_branch=branch,must_change_password=False,password_changed_at=timezone.now())
            staff.set_password("Test-Only-Owner@2026");staff.save();staff.branches.add(branch)
            profile=Profile.objects.create(company=company,name="Local clerk");staff.profiles.add(profile)
            from apps.plateforme import manifests
            from apps.plateforme.models import InstalledModule
            from apps.plateforme.services.catalogue import sync_catalog
            from apps.plateforme.services.licences import issue
            from apps.core.crypto import encrypt
            from apps.iam.services.privileges import grant_full,save_profile_tree
            manifest=manifests.get("BOOKING");sync_catalog(manifest)
            InstalledModule.objects.create(company=company,code="BOOKING",name=manifest["name"],semver=manifest["version"],
                manifest=manifest,licence_key_enc=encrypt(issue(company.code,"BOOKING",max_users=20,max_branches=3)))
            save_profile_tree(profile,grant_full(profile,["BOOKING"]),owner)
            company.settings.logo.save("brand.txt",ContentFile(b"private-brand-evidence"),save=True)
            from apps.agency.pairing import issue_pairing,redeem_pairing
            from apps.agency.bootstrap import prepare_bootstrap,_cloud_root
            from apps.sync.schema import schema_fingerprint
            url="https://erp.example.test/amour-mezam/"
            approval=issue_pairing(company,branch,owner,company_url=url)
            from apps.plateforme.services.bundled import activate_branch_module
            activate_branch_module(company,branch,"BOOKING",issue(company.code,"BOOKING"),owner)
            enrollment=redeem_pairing(url,approval.code,dict(node_id=str(uuid.uuid4()),label="Physical integration node",version="3.0.0",schema=schema_fingerprint()),software_key=issue(company.code,"ADMIN"))
            package=prepare_bootstrap(enrollment.installation.peer)
            output=root/"bootstrap-result.json"
            output.write_text(json.dumps({"package":package,"credential":enrollment.credential,
                "files_root":str(_cloud_root(enrollment.installation.peer,package["package_id"]))}))
            output.chmod(0o600)
        connections.close_all()
        print("PASS: migrated isolated SaaS source, owner activation and scoped agency package")
    """
    erp=Path(__file__).resolve().parents[3]
    environment=dict(os.environ,DJANGO_SETTINGS_MODULE="physical_cloud_settings",PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH=os.pathsep.join([str(tmp_path),str(erp)]))
    result=subprocess.run([sys.executable,"-c",textwrap.dedent(script)],cwd=erp,env=environment,capture_output=True,text=True,timeout=600)
    assert result.returncode==0,result.stdout[-2000:]+result.stderr[-4000:]
    result=json.loads((root/"bootstrap-result.json").read_text())
    return result["package"],result["credential"],Path(result["files_root"])
