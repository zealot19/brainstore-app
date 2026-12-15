"""Regression coverage for the December project review (isolated test DB)."""
import io
import zipfile
from datetime import date
from types import SimpleNamespace
from unittest.mock import patch

import pytest
from django.test import override_settings

from apps.core.errors import BusinessError
from apps.hr.models import Allowance, LeaveRequest
from apps.hr import services as H
from apps.payroll import services as P
from apps.payroll.models import PayItemAssignment, Payslip
from apps.plateforme.services import backups
from tests_support.hr import setup_hr


@pytest.fixture
def hr(seeded):
    return setup_hr(seeded)


def test_restore_files_cannot_escape_media_with_shared_prefix(tmp_path):
    root = tmp_path / "media"
    root.mkdir()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("../media-other/escaped.txt", "escaped")
        z.writestr("safe.txt", "safe")
    with override_settings(MEDIA_ROOT=root):
        backups._restore_files(buf.getvalue())
    assert not (tmp_path / "media-other" / "escaped.txt").exists()
    assert (root / "safe.txt").read_text() == "safe"


def test_remove_items_cannot_delete_closed_variable_as_permanent(hr):
    c = hr["contract"]
    P.get_period(c.company, "2026-11").__class__.objects.filter(company=c.company, period="2026-11").update(status="CLOSED")
    item = PayItemAssignment.objects.create(company=c.company, contract=c,
        allowance=Allowance.objects.get(company=c.company, code="HS"), amount=100,
        kind="VARIABLE", period="2026-11")
    P.remove_items(c.company, [item.pk], "PERMANENT", "2026-12")
    assert PayItemAssignment.objects.filter(pk=item.pk).exists()


def test_cash_leave_is_locked_by_closed_activity_month(hr):
    c = hr["contract"]
    p = P.get_period(c.company, "2026-11")
    p.status = "CLOSED"
    p.save()
    leave = LeaveRequest(company=c.company, contract=c, leave_type="ANNUAL",
        start_date=date(2026, 11, 2), end_date=date(2026, 11, 3), days=2,
        allowance=0, pay_mode="CASH", cash=hr["cash"])
    with pytest.raises(BusinessError):
        H.check_leave(leave)


def test_generated_salary_amount_cannot_diverge_from_linked_slips(hr):
    c, user = hr["contract"], hr["admin"]
    P.simulate(c.company, "2026-11", user)
    P.validate_payslips(c.company, "2026-11", None, user)
    pay = next(p for p in P.generate_from_payroll(c.company, "2026-11", user) if p.source_type == "payroll")
    pay.amount = 1
    pay.save()
    with pytest.raises(BusinessError):
        P.validate_payment(pay, user)
    assert Payslip.objects.get(contract=c).settlement_status == "IN_PROGRESS"


def test_imap_batch_does_not_skip_older_uids():
    from apps.messagerie.services.servers import sync_account
    account = SimpleNamespace(server=SimpleNamespace(in_protocol="IMAP"), last_uid=0,
        save=lambda **kw: None)
    fetched = []
    class Connection:
        def select(self, *a, **kw):
            return "OK", []
        def uid(self, op, *args):
            if op == "search":
                return "OK", [b"1 2 3 4 5"]
            fetched.append(int(args[0]))
            return "OK", [(b"", b"Subject: Test\r\nDate: Tue, 1 Dec 2026 12:00:00 +0000\r\n\r\nBody")]
    with patch("apps.messagerie.services.servers._incoming", return_value=Connection()), patch(
        "apps.messagerie.services.servers._close_in"), patch(
        "apps.messagerie.services.servers.MailMessage.objects.update_or_create"):
        sync_account(account, limit=2)
    assert fetched == [1, 2]
    assert account.last_uid == 2


def test_period_key_rejects_invalid_months():
    from apps.payroll.views import _key
    request = SimpleNamespace(GET={"period": "2026-99"}, POST={})
    assert _key(request) == P.current_key()


def test_hr_settings_bad_matricule_format_is_validation_error(hr):
    from apps.hr.forms import HrSettingsForm
    form = HrSettingsForm({"matricule_format": "INVALID", "matricule_last": "0"},
                          instance=H.settings_for(hr["contract"].company))
    assert not form.is_valid()
    assert "matricule_format" in form.errors


def test_bulk_salary_validation_respects_branch_scope(hr, rf, monkeypatch):
    from apps.payroll.views import salaries
    c, user = hr["contract"], hr["admin"]
    P.simulate(c.company, "2026-11", user)
    user.is_superuser = False
    user.branches.clear()
    monkeypatch.setattr(user, "has_priv", lambda code: code != "BOOKING.portee.all_branches")
    req = rf.post("/paie/salaires/?period=2026-11", {"op": "validate"})
    req.company, req.user = c.company, user
    req._messages = SimpleNamespace(add=lambda *a, **kw: None)
    salaries(req)
    assert Payslip.objects.get(contract=c).status == "SIMULATED"


def test_transfer_cannot_apply_in_closed_period(hr):
    from apps.hr.models import Transfer, Department
    c = hr["contract"]
    p = P.get_period(c.company, "2026-11")
    p.status = "CLOSED"
    p.save()
    dep = Department.objects.create(company=c.company, code="OTHER", name="Other")
    transfer = Transfer.objects.create(company=c.company, contract=c, branch=c.branch,
        department=dep, transfer_date=date(2026, 11, 1))
    with pytest.raises(BusinessError):
        H.apply_transfer(transfer)


def test_contact_bulk_delete_checks_owner(seeded, monkeypatch):
    from django.core.exceptions import PermissionDenied
    from apps.espace.models import Contact
    from apps.espace.screens import ContactScreen
    from apps.iam.models import User
    user = User.objects.get(username="samsam")
    monkeypatch.setattr(user, "has_priv", lambda code: False)
    contact = Contact.objects.create(company=seeded, owner=User.objects.get(username="admin"),
        last_name="PRIVATE OWNER", work_phone="123", scope="PUBLIC")
    with pytest.raises(PermissionDenied):
        ContactScreen().perform_delete(SimpleNamespace(user=user), contact)


def test_file_backup_excludes_other_company_media(hr, tmp_path):
    from django.core.files.base import ContentFile
    from apps.core.models import Company
    from apps.hr.models import Person, PersonDocument
    other = Company.objects.create(code="OTHER")
    person = Person.objects.create(company=other, matricule="OTHER1", last_name="Other", birth_date=date(1990, 1, 1))
    with override_settings(MEDIA_ROOT=tmp_path):
        mine = PersonDocument.objects.create(person=hr["person"])
        mine.file.save("mine.pdf", ContentFile(b"mine"))
        theirs = PersonDocument.objects.create(person=person)
        theirs.file.save("theirs.pdf", ContentFile(b"theirs"))
        payload, _ = backups._dump_files("HRPAYROLL", hr["contract"].company)
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        assert mine.file.name in z.namelist()
        assert theirs.file.name not in z.namelist()


def test_restore_data_rejects_foreign_company_before_any_writes(hr):
    from django.core import serializers
    from apps.core.models import Company, Branch
    other = Company.objects.create(code="OTHER")
    branch = Branch.objects.create(company=other, code="OTHER", name="Other", city="Other")
    payload = serializers.serialize("json", [branch])
    with pytest.raises(BusinessError):
        backups._restore_data(hr["contract"].company, "ADMIN", payload)


def test_last_loan_installment_absorbs_rounding(hr):
    from apps.payroll.models import Loan
    from apps.payroll.engine import Context, compute
    c = hr["contract"]
    loan = Loan.objects.create(company=c.company, contract=c, amount=100000, months=3,
        start_period="2026-09", pay_mode="CASH", cash=hr["cash"])
    P.approve_loan(loan)
    loan.repaid_amount = 66666
    loan.save()
    data = compute(Context(c.company), c, P.get_period(c.company, "2026-11"))
    assert data["loans"][0]["emp"] == 33334


def test_final_payroll_recovers_outstanding_loans_capped_at_net(hr):
    from apps.payroll.models import Loan
    from apps.payroll.engine import Context, compute
    c = hr["contract"]
    loan = Loan.objects.create(company=c.company, contract=c, amount=100000, months=10,
        start_period="2026-11", pay_mode="CASH", cash=hr["cash"])
    P.approve_loan(loan)
    H.stop_contract(c, "RESIGNATION", date(2026, 11, 15))
    data = compute(Context(c.company), c, P.get_period(c.company, "2026-11"))
    assert data["loans"][0]["emp"] == 100000


def test_document_preview_strips_active_html():
    from apps.documents.services import render_source
    html = render_source('<iframe srcdoc="&lt;script&gt;alert(1)&lt;/script&gt;"></iframe>'
                         '<a href="javascript:alert(1)">Click</a><h1>Safe</h1>', {})
    assert "iframe" not in html
    assert "javascript:" not in html
    assert "<h1>Safe</h1>" in html


def test_mailbox_malformed_message_id_is_empty(seeded):
    from apps.espace.views import _message
    from apps.iam.models import User
    assert _message(User.objects.get(username="admin"), "mnot-a-uuid") is None


def test_import_defaults_cannot_override_tenant(seeded):
    from apps.core.models import Company
    from apps.dataio import services, targets
    other = Company.objects.create(code="OTHER")
    routine = SimpleNamespace()
    with pytest.raises(BusinessError):
        services._save_record(targets.get("core_branch"), routine,
            {"code": "BAD", "name": "Bad", "city": "Bad"}, {"company_id": other.pk}, seeded)


def test_import_corrupt_workbook_reports_validation_error():
    from apps.dataio.services import read_table
    with pytest.raises(BusinessError):
        read_table(b"not an xlsx", "bad.xlsx")


def test_uninstall_does_not_disable_other_tenants_catalogue(seeded):
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services import modules
    from apps.iam.models import FunctionCatalog
    mod = InstalledModule.objects.get(company=seeded, code="ACCOUNTING")
    backups.run_backup(seeded, "ACCOUNTING")
    modules.uninstall(mod, mod.name)
    assert FunctionCatalog.objects.filter(module_code="ACCOUNTING", is_active=True).exists()


def test_removed_pay_item_is_retained_and_recoverable(hr):
    from django.test import RequestFactory
    from apps.core.services.recycle_bin import restore
    c = hr['contract']
    item = PayItemAssignment.objects.create(company=c.company, contract=c,
        allowance=Allowance.objects.get(company=c.company, code='HS'), amount=5000,
        kind='VARIABLE', period='2026-11')
    assert P.remove_items(c.company, [item.pk], 'VARIABLE', '2026-11') == 1
    assert not PayItemAssignment.objects.filter(pk=item.pk).exists()
    item = PayItemAssignment.all_objects.get(pk=item.pk)
    assert item.is_deleted and item.deleted_at
    request = RequestFactory().post('/securite/corbeille/')
    request.user, request.company, request.branch = hr['admin'], c.company, hr['branch']
    recovered = restore(request, 'pay-items', item.pk, reason='Accidental pay item removal', expected_version=item.version)
    assert recovered.pk == item.pk and recovered.amount == 5000
    assert PayItemAssignment.objects.filter(pk=item.pk).exists()
