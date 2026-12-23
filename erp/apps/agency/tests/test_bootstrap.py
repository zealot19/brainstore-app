"""An empty agency receives only approved dependencies and required private files."""
import uuid
from apps.plateforme.services.licences import issue as issue_test_licence
import pytest
from django.core.files.base import ContentFile
from django.core.exceptions import PermissionDenied,ValidationError
from django.test import override_settings
from apps.agency.tests.test_pairing import agency,offer,identity,URL
from apps.tenancy.tests.test_owner_support import owned_company,colleague
from apps.plateforme.tests.test_agency_entitlements import install_fixture_licence
from apps.agency.tests.bootstrap_databases import agency_database

pytestmark=pytest.mark.django_db(databases="__all__",transaction=True)


@pytest.fixture(autouse=True)
def private_bootstrap_root(tmp_path):
    with override_settings(TENANT_CONFIG_ROOT=tmp_path/"cloud-connections"):
        yield


def test_bootstrap_contains_assigned_staff_safe_actor_references_and_files(agency,tmp_path):
    from apps.agency.bootstrap import prepare_bootstrap
    from apps.agency.pairing import redeem_pairing
    from apps.core.models import Branch,Attachment,Draft
    from apps.iam.models import User,Profile,MfaDevice
    company,branch,owner=agency
    owner.default_branch=branch;owner.save(update_fields=["default_branch"])
    staff=colleague(owner,"douala.cashier");staff.default_branch=branch;staff.save()
    staff.branches.add(branch)
    profile=Profile.objects.create(company=company,name="Assigned cashier");staff.profiles.add(profile)
    foreign_branch=Branch.objects.create(company=company,code="BDA",name="Bamenda agency",city="Bamenda")
    other=colleague(owner,"bamenda.cashier");other.default_branch=foreign_branch;other.save();other.branches.add(foreign_branch)
    install_fixture_licence(company)
    branch.logo=None if hasattr(branch,"logo") else None
    company.settings.logo.save("brand.txt",ContentFile(b"private-brand-evidence"),save=True)
    installation=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation
    package=prepare_bootstrap(installation.peer)
    assert package["format"]=="brainstore-agency-bootstrap/1"
    assert package["installation_id"]==str(installation.pk)
    assert package["company_id"]==str(company.pk) and package["branch_id"]==str(branch.pk)
    assert "licence_grant" in package and package["files"]
    users={row["pk"]:row["fields"] for row in package["rows"] if row["model"]=="iam.user"}
    assert str(staff.pk) in users and users[str(staff.pk)]["password"]==staff.password
    assert users[str(staff.pk)]["is_superuser"] is False
    assert str(other.pk) not in users
    assert all(not row["fields"].get("is_superuser") for row in package["rows"] if row["model"]=="iam.user")
    assert all(not row["model"].startswith(("tenancy.","sync.")) for row in package["rows"])
    assert all(row["model"] not in {"iam.mfadevice","iam.passwordresettoken","core.companyownership","core.supportaccess"} for row in package["rows"])
    assert not any("LICENCE_SECRET" in str(row) for row in package["rows"])
    assert "watermark" in package and "schema" in package


def test_bootstrap_refuses_ready_when_no_login_capable_assigned_staff(agency):
    from apps.agency.bootstrap import prepare_bootstrap
    from apps.agency.pairing import redeem_pairing
    install_fixture_licence(agency[0])
    installation=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation
    with pytest.raises(ValidationError,match="staff|employee|utilisateur|employ"):
        prepare_bootstrap(installation.peer)


def test_replica_reference_identity_cannot_be_enabled_for_login(agency):
    from apps.iam.models import User
    from django.test import override_settings
    from apps.tenancy.context import TenantScope,tenant_scope
    node=uuid.uuid4()
    with override_settings(AGENCY_MODE=True,AGENCY_INSTALLATION_ID=str(node),AGENCY_COMPANY_SLUG="amour-mezam"):
        with tenant_scope(TenantScope.agency()):
            user=User(company_id=agency[0].pk,username="reference.actor",work_email="actor@reference.invalid",last_name="Historical actor",is_replica_reference=True)
            user.set_password("Must-Not-Activate@2026")
            with pytest.raises(PermissionDenied):user.save()


def test_package_installs_into_a_truly_empty_database_and_preserves_file_bytes(agency,tmp_path,agency_database):
    import json,os,subprocess,sys,textwrap
    from pathlib import Path
    from apps.agency.bootstrap import prepare_bootstrap,_cloud_root
    from apps.agency.pairing import redeem_pairing
    from apps.agency.runtime_setup import new_instance,write_instance
    company,branch,owner=agency
    database,use_migrations=agency_database
    if not use_migrations:
        # The schema fingerprint is the set of applied migrations. A schema-only node can only
        # match a schema-only cloud, i.e. a run with --no-migrations (the documented test command).
        from django.db.migrations.recorder import MigrationRecorder
        from apps.tenancy.db import connection
        if MigrationRecorder(connection).applied_migrations():
            pytest.skip("schema-only node needs a schema-only cloud: run with --no-migrations")
    staff=colleague(owner,"local.employee");staff.default_branch=branch;staff.must_change_password=False
    from django.utils import timezone
    staff.password_changed_at=timezone.now();staff.save();staff.branches.add(branch)
    from apps.iam.models import Profile
    profile=Profile.objects.create(company=company,name="Local clerk");staff.profiles.add(profile)
    company.settings.logo.save("brand.txt",ContentFile(b"private-brand-evidence"),save=True)
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.iam.services.privileges import grant_full,save_profile_tree
    module=install_fixture_licence(company)
    manifest=manifests.get("BOOKING");sync_catalog(manifest)
    module.manifest=manifest;module.save(update_fields=["manifest"])
    from apps.plateforme.services.bundled import activate_branch_module
    activate_branch_module(company, branch, "BOOKING", issue_test_licence(company.code, "BOOKING"), owner)
    save_profile_tree(profile,grant_full(profile,["BOOKING"]),owner)
    enrollment=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN"))
    package=prepare_bootstrap(enrollment.installation.peer)
    credential=enrollment.credential
    cloud=_cloud_root(enrollment.installation.peer,package["package_id"])
    if use_migrations:
        from apps.agency.tests.physical_cloud import migrated_package
        package,credential,cloud=migrated_package(tmp_path)
    root=tmp_path/"local-node";root.mkdir(mode=0o700)
    (root/"state").mkdir(mode=0o700)
    instance=new_instance();instance.update(installation_id=package["installation_id"],state="BOOTSTRAPPING",setup_complete=True,
        database=database,uplink_base_url="https://erp.example.test")
    write_instance(root,instance)
    from apps.agency.enrollment import save_credential
    save_credential(root,{"credential":credential,"company_url":URL,"installation_id":package["installation_id"]})
    data=root/"package.json";data.write_text(json.dumps(package));data.chmod(0o600)
    for item in package["files"]:
        (root/item["sha256"]).write_bytes((cloud/item["sha256"]).read_bytes())
    settings_file=tmp_path/"local_bootstrap_settings.py"
    settings_text='from config.settings.agency import *\nPASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"]\nREQUIRE_PRIVILEGED_MFA=False\n'
    if not use_migrations:
        settings_text+='class NoMigrations(dict):\n    def __contains__(self,item):return True\n    def __getitem__(self,item):return None\nMIGRATION_MODULES=NoMigrations()\n'
    settings_file.write_text(settings_text)
    script=r"""
        import django,json
        from pathlib import Path
        django.setup()
        from django.conf import settings
        from django.core.management import call_command
        from django.db import connection
        from django.core.exceptions import ValidationError
        from apps.tenancy.context import tenant_scope,TenantScope
        from apps.agency.bootstrap import install_bootstrap
        from apps.agency.runtime_setup import load_instance
        root=Path(settings.AGENCY_DATA_DIR)
        package=json.loads((root/"package.json").read_text())
        with tenant_scope(TenantScope.agency()):
            call_command("migrate",run_syncdb=True,interactive=False,verbosity=0)
            from apps.core.models import Company
            assert not Company.objects.exists()
            assert "tenancy_tenant" not in connection.introspection.table_names()
            try:install_bootstrap(package,root,fetch_file=lambda descriptor:b"wrong-bytes")
            except ValidationError:pass
            else:raise AssertionError("Missing required bytes must block initialization")
            assert not Company.objects.exists() and load_instance(root)["state"]=="BOOTSTRAPPING"
            from unittest.mock import patch
            with patch("apps.agency.bootstrap.shutil.copyfile",side_effect=OSError("simulated interrupted media installation")):
                try:install_bootstrap(package,root,fetch_file=lambda item:(root/item["sha256"]).read_bytes())
                except OSError:pass
                else:raise AssertionError("Expected interrupted file installation")
            assert Company.objects.exists() and load_instance(root)["state"]=="BOOTSTRAPPING"
            report=install_bootstrap(package,root,fetch_file=lambda item:(root/item["sha256"]).read_bytes())
            assert report["ready"] and load_instance(root)["state"]=="READY"
            from apps.iam.models import User
            staff=User.objects.get(username="local.employee")
            assert staff.check_password("Test-Only-Owner@2026") and not staff.is_superuser and not staff.is_platform_operator
            assert staff.branches.count()==1 and staff.profiles.count()==1
            assert Company.objects.count()==1 and str(Company.objects.get().pk)==package["company_id"]
            from apps.tenancy.storage import media_root
            for item in package["files"]:assert (media_root()/item["name"]).read_bytes()==(root/item["sha256"]).read_bytes()
            assert not User.objects.filter(is_superuser=True).exists()
            try:install_bootstrap(package,root,fetch_file=lambda descriptor:b"")
            except ValidationError:pass
            else:raise AssertionError("A ready database cannot be overwritten")
        print("PASS: no existing Company required; missing file blocked readiness; scoped rows/files installed; source administrator authority excluded")
    """
    erp=Path(__file__).resolve().parents[3]
    environment=dict(os.environ,DJANGO_SETTINGS_MODULE="local_bootstrap_settings",BRAINSTORE_AGENCY_DATA_DIR=str(root),
        PYTHONDONTWRITEBYTECODE="1",PYTHONPATH=os.pathsep.join([str(tmp_path),str(erp)]))
    result=subprocess.run([sys.executable,"-c",textwrap.dedent(script)],cwd=erp,env=environment,capture_output=True,text=True,timeout=600)
    assert result.returncode==0,result.stdout[-2000:]+result.stderr[-4000:]

    probe=r"""
        import django
        django.setup()
        from django.test import Client
        from django.db import connections
        from apps.tenancy.context import tenant_scope,TenantScope
        from apps.iam.models import User
        with tenant_scope(TenantScope.agency()):
            staff=User.objects.get(username="local.employee")
            assert staff.has_priv("BOOKING.voyages.read")
            assert not staff.is_superuser and not staff.is_platform_operator
        client=Client(HTTP_HOST="localhost")
        response=client.post("/connexion/",{"username":"local.employee","password":"Test-Only-Owner@2026"})
        assert response.status_code==302, response.status_code
        response=client.get("/transport/")
        assert response.status_code==200, (response.status_code,response.get("Location"))
        assert client.get("/comptabilite/").status_code==403
        assert client.get("/platform/").status_code==404
        connections.close_all()
        print("PASS: cold-start assigned employee login and licensed dashboard; foreign module and platform remain unavailable")
    """
    checked=subprocess.run([sys.executable,"-c",textwrap.dedent(probe)],cwd=erp,env=environment,capture_output=True,text=True,timeout=90)
    assert checked.returncode==0,checked.stdout[-2000:]+checked.stderr[-4000:]


def test_bootstrap_detaches_instance_local_site_without_changing_cloud_branch(agency):
    from apps.agency.bootstrap import prepare_bootstrap
    from apps.agency.pairing import redeem_pairing
    from apps.sync.models import Site
    company,branch,owner=agency
    site=Site.objects.create(company=company,code="OLD-DLA",name="Legacy replication endpoint",url="https://old.example.test")
    branch.site=site;branch.save(update_fields=["site"])
    staff=colleague(owner,"branch.site.employee");staff.default_branch=branch;staff.save();staff.branches.add(branch)
    install_fixture_licence(company)
    device=redeem_pairing(URL,offer(agency).code,identity(), software_key=issue_test_licence(agency[0].code,"ADMIN")).installation
    package=prepare_bootstrap(device.peer)
    row=next(row for row in package["rows"] if row["model"]=="core.branch" and row["pk"]==str(branch.pk))
    assert row["fields"]["site"] is None
    assert not any(row["model"]=="sync.site" for row in package["rows"])
    branch.refresh_from_db()
    assert branch.site_id==site.pk
