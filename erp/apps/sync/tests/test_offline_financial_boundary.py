"""Unsupported offline aggregates fail before producing partial financial evidence."""
import uuid
from decimal import Decimal
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings
from django.utils import timezone
from apps.accounting.tests.test_accounting import acc
from apps.business.tests.test_pos_recovery import shop
from apps.sync.tests.test_delivery import agency
from apps.sync.models import ChangeLog


def test_offline_post_is_rejected_without_header_or_lines(acc):
    from tests_support.accounting import post
    from apps.accounting.models import Entry,EntryLine
    before=(Entry.objects.count(),EntryLine.objects.count())
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"):
        with pytest.raises(PermissionDenied,match="société en ligne"):
            post(acc,[("5711",1000,0),("1013",0,1000)])
    assert (Entry.objects.count(),EntryLine.objects.count())==before


def test_offline_pos_is_rejected_without_sale_or_cash_effect(shop):
    from apps.business import subscriptions as SUB
    from apps.business.models import Document,Settlement,StockMove
    from apps.treasury.services import balance
    before=(Document.objects.count(),Settlement.objects.count(),StockMove.objects.count(),balance(shop["desk"]))
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"):
        with pytest.raises(PermissionDenied):
            SUB.pos_sale(shop["admin"].company,shop["admin"],shop["desk"],shop["customer"],[("FH-YUT",Decimal(1))],"CASH",received=20000,request_key="blocked-offline-0001")
    assert (Document.objects.count(),Settlement.objects.count(),StockMove.objects.count(),balance(shop["desk"]))==before


def test_trusted_import_bypasses_offline_boundary(acc):
    from apps.sync.capture import suspend_capture
    from tests_support.accounting import post
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"),suspend_capture():
        entry=post(acc,[("5711",1000,0),("1013",0,1000)])
    assert entry.status=="VALIDATED" and entry.lines.count()==2


def test_hidden_unsupported_header_is_pending_and_blocked(agency):
    from apps.sync import services
    row=ChangeLog.objects.create(entity="accounting.entry",object_id=uuid.uuid4(),op="upsert",payload={"company_id":str(agency.pk)},version=timezone.now(),origin_node=services.node_id())
    ChangeLog.objects.create(entity="accounting.entry",object_id=uuid.uuid4(),op="upsert",payload={"company_id":str(uuid.uuid4())},version=timezone.now(),origin_node=services.node_id())
    ChangeLog.objects.create(entity="accounting.entry",object_id=uuid.uuid4(),op="upsert",payload={"company_id":str(agency.pk)},version=timezone.now(),origin_node="different-node")
    assert list(services.outbound_changes(agency))==[]
    assert services.pending_count(agency)==1
    assert services.pending_summary(agency)=={"total":1,"uploadable":0,"blocked":1}
    row.refresh_from_db();assert row.synced_at is None


@pytest.mark.parametrize("label",["accounting.entryline","business.documentline","payroll.payslipline","ticketing.customer"])
def test_financial_boundary_does_not_disappear_when_sync_is_disabled(label):
    from apps.sync.guard import _readonly_here
    with override_settings(AGENCY_MODE=True,SYNC_ENABLED=False,NODE_ROLE="agency"):
        assert _readonly_here(label)


def test_online_post_is_preserved(acc):
    from tests_support.accounting import post
    with override_settings(AGENCY_MODE=False,SYNC_ENABLED=True,NODE_ROLE="master"):
        entry=post(acc,[("5711",1000,0),("1013",0,1000)])
    assert entry.status=="VALIDATED" and entry.lines.count()==2


def test_blocked_queue_is_rendered_as_unsynchronized():
    from django.template.loader import render_to_string
    html=render_to_string("sync/_blocked_queue.html",{"st":{"blocked_count":2,"queue_state":"BLOCKED"}})
    assert "Synchronisation bloquée" in html and "2 changement" in html and "ne sont pas synchronisés" in html
    assert render_to_string("sync/_blocked_queue.html",{"st":{"blocked_count":0}}).strip()==""
