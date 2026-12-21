"""Inventory and dry runs must preserve legacy source and reject ambiguous rows."""
import json
import uuid
import pytest
from django.db import connections
from django.test import override_settings
from django.utils import timezone
from apps.core.models import Company, CompanySettings, Branch, Draft
from apps.iam.models import User, Profile
from apps.tenancy.native import inventory as database_inventory

pytestmark = pytest.mark.django_db(databases="__all__", transaction=True)


@pytest.fixture
def legacy_companies():
    result = []
    for code, username in [("AMOUR", "amour.admin"), ("MOGHAMO", "moghamo.admin")]:
        company = Company.objects.create(code=code)
        CompanySettings.objects.create(company=company, name=code, legal_name=code)
        branch = Branch.objects.create(company=company, code="HQ", name="Head office", city="Douala")
        owner = User(company=company, username=username, work_email=username+"@example.test", last_name=code,
                     default_branch=branch, is_superuser=True)
        owner.set_password("Legacy-Only-Password@2026");owner.save()
        profile = Profile.objects.create(company=company, name="Office")
        owner.profiles.add(profile);owner.branches.add(branch)
        draft = Draft.objects.create(company=company, user=owner, screen="cash", data={"amount_xaf": 50000})
        result.append((company, owner, draft))
    return result


def test_inventory_resolves_company_children_and_memberships_without_foreign_rows(legacy_companies):
    from apps.tenancy.migration import inventory_company
    company, owner, draft = legacy_companies[0]
    foreign = legacy_companies[1]
    report = inventory_company("default", company.pk)
    assert report["counts"]["iam.user"] == 1
    assert report["counts"]["iam.user_profiles"] == 1
    assert report["counts"]["iam.user_branches"] == 1
    assert report["owned_ids"]["core.draft"] == [str(draft.pk)]
    assert report["owner"]["proposed_id"] == str(owner.pk)
    assert not report["owner"]["review_required"]
    text = json.dumps(report)
    assert str(foreign[0].pk) not in text and str(foreign[1].pk) not in text
    assert owner.password not in text and "Legacy-Only-Password" not in text


def test_inventory_is_read_only_and_restores_source_connection_settings(legacy_companies):
    from apps.tenancy.migration import inventory_company
    before = database_inventory(connections["default"], "sqlite")
    company, owner, _ = legacy_companies[0]
    inventory_company("default", company.pk)
    assert database_inventory(connections["default"], "sqlite") == before
    owner.job_title = "Still writable after inspection"
    owner.save(update_fields=["job_title"])
    owner.refresh_from_db()
    assert owner.job_title == "Still writable after inspection"


def test_multiple_legacy_administrators_require_an_explicit_owner_review(legacy_companies):
    from apps.tenancy.migration import inventory_company
    company, owner, _ = legacy_companies[0]
    second = User(company=company, username="second.owner", work_email="second.owner@example.test", last_name="Other", is_superuser=True)
    second.set_password("Other-Legacy-Password@2026");second.save()
    report = inventory_company("default", company.pk)
    assert report["owner"]["review_required"] and report["owner"]["proposed_id"] is None
    assert any(item["code"] == "OWNER_REVIEW" for item in report["blockers"])


def test_inventory_preserves_scoped_outbox_and_blocks_unattributed_tombstones(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.sync.models import ChangeLog
    company, owner, draft = legacy_companies[0]
    other_company, _, other_draft = legacy_companies[1]
    own = ChangeLog.objects.create(entity="core.draft", object_id=draft.pk, op="upsert", version=timezone.now(), payload={"company_id": str(company.pk)})
    foreign = ChangeLog.objects.create(entity="core.draft", object_id=other_draft.pk, op="upsert", version=timezone.now(), payload={"company_id": str(other_company.pk)})
    report = inventory_company("default", company.pk)
    assert report["owned_ids"]["sync.changelog"] == [str(own.pk)]
    unknown = ChangeLog.objects.create(entity="core.draft", object_id=uuid.uuid4(), op="delete", version=timezone.now(), payload={})
    blocked = inventory_company("default", company.pk)
    assert any(item["code"] == "UNATTRIBUTED_OUTBOX" for item in blocked["blockers"])


def test_inventory_blocks_cross_company_foreign_keys_without_copying_the_foreign_user(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.audit.services import emit
    company, owner, draft = legacy_companies[0]
    foreign = legacy_companies[1][1]
    emit("ADMIN", "parametrage", "edit", company=company, user=foreign, label="Historical cross-company operator")
    report = inventory_company("default", company.pk)
    assert report["counts"]["iam.user"] == 1
    assert any(item["code"] == "CROSS_COMPANY_REFERENCE" for item in report["blockers"])


def test_conflicting_outbox_company_and_object_identity_is_a_blocker(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.sync.models import ChangeLog
    company, _, draft = legacy_companies[0]
    ChangeLog.objects.create(entity="core.draft", object_id=draft.pk, op="upsert", version=timezone.now(),
                             payload={"company_id": str(legacy_companies[1][0].pk)})
    report = inventory_company("default", company.pk)
    assert any(item["code"] == "CONFLICTING_OUTBOX_OWNER" for item in report["blockers"])
    assert report["counts"].get("sync.changelog", 0) == 0


def test_legacy_source_with_saas_directory_is_refused(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.tenancy.models import Tenant
    from django.core.exceptions import ValidationError
    company = legacy_companies[0][0]
    Tenant.objects.create(slug="already-managed", name="Managed", database_alias="tenant_a", company_id=company.pk)
    with pytest.raises(ValidationError, match="native|managed|SaaS"):
        inventory_company("default", company.pk)


def test_inventory_console_produces_a_private_report_without_overwriting(legacy_companies, tmp_path):
    from django.core.management import call_command
    import io
    company = legacy_companies[0][0]
    report_file = tmp_path/"report.json"
    output = io.StringIO()
    call_command("saas_inventory", source_alias="default", company=str(company.pk), output=str(report_file), stdout=output)
    report = json.loads(report_file.read_text())
    assert report["company_id"] == str(company.pk)
    assert report_file.stat().st_mode & 0o077 == 0
    original = report_file.read_bytes()
    with pytest.raises(FileExistsError):
        call_command("saas_inventory", source_alias="default", company=str(company.pk), output=str(report_file), stdout=output)
    assert report_file.read_bytes() == original


def test_foreign_company_work_does_not_invalidate_selected_company_fingerprint(legacy_companies):
    from apps.tenancy.migration import inventory_company
    company = legacy_companies[0][0]
    before = inventory_company("default", company.pk)
    foreign = legacy_companies[1][2]
    foreign.data = {"amount_xaf": 75000}
    foreign.save()
    after = inventory_company("default", company.pk)
    assert after["source_fingerprint"] == before["source_fingerprint"]


def test_unassigned_legacy_sync_cursor_blocks_copy_instead_of_being_dropped(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.sync.models import SyncCursor
    SyncCursor.objects.create(company=None, pull_cursor=150)
    report=inventory_company("default",legacy_companies[0][0].pk)
    assert any(item["code"] == "UNATTRIBUTED_RECORD" and item["model"] == "sync.synccursor" for item in report["blockers"])


def test_managed_physical_company_source_uses_native_export_instead(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.core.models import CompanyOwnership
    from django.core.exceptions import ValidationError
    company,owner,_=legacy_companies[0]
    CompanyOwnership.objects.create(company=company,owner=owner,activated_at=timezone.now())
    with pytest.raises(ValidationError,match="native|managed|SaaS"):
        inventory_company("default",company.pk)


def test_another_company_import_is_not_selected_from_its_operator_identity(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.dataio.models import ImportRoutine,ImportJob
    company,operator,_=legacy_companies[0]
    other=legacy_companies[1][0]
    routine=ImportRoutine.objects.create(company=other,module_code="ADMIN",label="Foreign import",main_table="core_branch")
    ImportJob.objects.create(routine=routine,user=operator,file="imports/foreign.csv",file_name="foreign.csv")
    report=inventory_company("default",company.pk)
    assert report["counts"].get("dataio.importjob",0)==0
    assert not report["blockers"]


def test_inactive_legacy_super_administrators_are_included_in_owner_review(legacy_companies):
    from apps.tenancy.migration import inventory_company
    company,owner,_=legacy_companies[0]
    other=User(company=company,username="inactive.super",work_email="inactive.super@example.test",last_name="Other",is_superuser=True,status=User.INACTIVE)
    other.set_password("Legacy-Inactive@2026");other.save()
    report=inventory_company("default",company.pk)
    assert report["owner"]["review_required"]
    assert str(other.pk) in report["owner"]["privileged_account_ids"]


def test_explicit_owner_and_profile_decisions_change_only_the_isolated_copy_plan(legacy_companies):
    from apps.tenancy.migration import _snapshot,_select,_inventory_report,_apply_owner_review
    company,owner,_=legacy_companies[0]
    other=User(company=company,username="other.super",work_email="other.super@example.test",last_name="Other",is_superuser=True)
    other.set_password("Legacy-Other@2026");other.save()
    profile=Profile.objects.get(company=company)
    snapshot=_snapshot("default");selected,blockers=_select(snapshot,company.pk)
    report=_inventory_report(snapshot,selected,blockers,"default",company.pk)
    decision={"company_id":str(company.pk),"source_fingerprint":report["source_fingerprint"],"owner_id":str(owner.pk),
              "accounts":{str(other.pk):{"status":"ACTIVE","profiles":[str(profile.pk)]}}}
    adjusted,reviewed=_apply_owner_review(snapshot,selected,report,decision)
    assert not reviewed["owner"]["review_required"] and not reviewed["blockers"]
    assert adjusted["iam.user"][str(owner.pk)]["is_superuser"]
    assert not adjusted["iam.user"][str(other.pk)]["is_superuser"]
    memberships=adjusted["iam.user_profiles"].values()
    assert any(str(row["user_id"]).replace("-","")==other.pk.hex and str(row["profile_id"]).replace("-","")==profile.pk.hex for row in memberships)
    owner.refresh_from_db();other.refresh_from_db()
    assert owner.is_superuser and other.is_superuser


def test_generic_audit_reference_to_another_company_requires_review(legacy_companies):
    from apps.tenancy.migration import inventory_company
    from apps.audit.services import emit
    company,owner,_=legacy_companies[0]
    foreign=legacy_companies[1][0]
    emit("ADMIN","institutions","create",company=company,user=owner,obj=foreign,label="Legacy platform company creation")
    report=inventory_company("default",company.pk)
    assert any(item["code"]=="CROSS_COMPANY_REFERENCE" and item["field"]=="object_id" for item in report["blockers"])


def test_reviewed_legacy_administrators_are_copied_with_exact_local_memberships(legacy_companies):
    from apps.tenancy.migration import _snapshot,_select,_inventory_report,_apply_owner_review,_copy_rows,_verify_copy
    from apps.tenancy.context import TenantScope,tenant_scope
    company,owner,_=legacy_companies[0]
    second=User(company=company,username="former.admin",work_email="former@example.test",last_name="Former",is_superuser=True,status=User.INACTIVE)
    second.set_password("Other-Legacy-Password@2026");second.save()
    profile=Profile.objects.get(company=company)
    second.profiles.add(profile)
    before=database_inventory(connections["default"],"sqlite")
    snapshot=_snapshot("default");snapshot["source_alias"]="default"
    selected,blockers=_select(snapshot,company.pk)
    report=_inventory_report(snapshot,selected,blockers,"default",company.pk)
    decision={"company_id":str(company.pk),"source_fingerprint":report["source_fingerprint"],"owner_id":str(owner.pk),
        "accounts":{str(second.pk):{"status":User.ACTIVE,"profiles":[str(profile.pk)]}}}
    selected,reviewed=_apply_owner_review(snapshot,selected,report,decision)
    with tenant_scope(TenantScope(uuid.uuid4(),"reviewed-copy","tenant_a")):
        _copy_rows(snapshot,selected,"tenant_a",None)
        _verify_copy(snapshot,selected,"tenant_a",None)
        assert User.objects.filter(is_superuser=True).count()==1
        former=User.objects.get(pk=second.pk)
        assert not former.is_superuser and former.status==User.ACTIVE
        assert list(former.profiles.values_list("pk",flat=True))==[profile.pk]
        assert User.objects.get(pk=owner.pk).profiles.count()==1
    assert database_inventory(connections["default"],"sqlite")==before
