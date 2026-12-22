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


from apps.payroll.tests.test_flows import hr

@pytest.mark.parametrize("status,method",[("SIMULATED","validate_payslips"),("VALIDATED","invalidate_payslips")])
def test_imported_payroll_bulk_status_change_is_denied_without_sideeffects(hr,status,method):
    from apps.payroll import services as P
    from apps.payroll.models import Payslip
    from apps.sync.capture import suspend_capture
    from apps.audit.models import AuditEvent
    company=hr["admin"].company
    period=P.get_period(company,"2026-11")
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"),suspend_capture():
        slip=Payslip.objects.create(company=company,period=period,person=hr["person"],contract=hr["contract"],branch=hr["branch"],pay_mode="TRANSFER",status=status)
    before=Payslip.objects.filter(pk=slip.pk).values().get()
    audit_before=AuditEvent.objects.count()
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"):
        with pytest.raises(PermissionDenied,match="société en ligne"):
            getattr(P,method)(company,"2026-11",[slip.pk],hr["admin"])
    assert Payslip.objects.filter(pk=slip.pk).values().get()==before
    assert AuditEvent.objects.count()==audit_before
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="master",AGENCY_MODE=False):
        assert getattr(P,method)(company,"2026-11",[slip.pk],hr["admin"])==1
    slip.refresh_from_db()
    assert slip.status==("VALIDATED" if status=="SIMULATED" else "SIMULATED")


def test_existing_customer_points_cannot_mutate_offline(agency):
    from apps.ticketing.models import Customer,LoyaltyMove
    from apps.ticketing.services import add_points
    customer=Customer.objects.create(company=agency,code="REVIEW-CUSTOMER",name="Existing",phone="+237690000001",points=10)
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="agency"):
        with pytest.raises(PermissionDenied,match="société en ligne"):
            add_points(customer,5,"ADJUST",note="Offline attempt")
    customer.refresh_from_db()
    assert customer.points==10 and not LoyaltyMove.objects.filter(customer=customer).exists()


def test_existing_customer_points_still_mutate_online(agency):
    from apps.ticketing.models import Customer,LoyaltyMove
    from apps.ticketing.services import add_points
    customer=Customer.objects.create(company=agency,code="REVIEW-CUSTOMER",name="Existing",phone="+237690000001",points=10)
    with override_settings(SYNC_ENABLED=True,NODE_ROLE="master",AGENCY_MODE=False):
        add_points(customer,5,"ADJUST",note="Online action")
    customer.refresh_from_db()
    assert customer.points==15 and LoyaltyMove.objects.filter(customer=customer,points=5).count()==1


@pytest.mark.parametrize("entity,payload",[("business.document",{}),("business.settlement",{}),("payroll.payslip",{}),("treasury.operation",{"source":"BUSINESS"}),("treasury.operation",{"source":"PAYROLL"})])
def test_legacy_partial_financial_queue_is_retained_and_never_sent(agency,monkeypatch,entity,payload):
    from unittest.mock import Mock
    from apps.sync import services,security
    from apps.sync.models import SyncBatch
    # Even an otherwise admitted row is not proof of a complete financial aggregate.
    monkeypatch.setattr(security,"readable_entry",lambda peer,entry:True)
    network=Mock(return_value={"failed":0,"applied":2})
    monkeypatch.setattr(services,"request_json",network)
    ChangeLog.objects.create(entity=entity,object_id=uuid.uuid4(),op="upsert",payload={"company_id":str(agency.pk),**payload},version=timezone.now(),origin_node=services.node_id())
    ChangeLog.objects.create(entity="espace.task",object_id=uuid.uuid4(),op="upsert",payload={"company_id":str(agency.pk)},version=timezone.now(),origin_node=services.node_id())
    assert list(services.outbound_changes(agency))==[]
    batch=services.push(agency)
    assert batch.ops_count==0 and batch.status==SyncBatch.SUCCESS
    network.assert_not_called()
    assert services.pending_summary(agency)=={"total":2,"uploadable":0,"blocked":2}
    assert ChangeLog.objects.filter(origin_node=services.node_id(),synced_at__isnull=True).count()==2


@pytest.mark.parametrize("label,source",[("business.document",None),("payroll.payslip",None),("treasury.operation","BUSINESS"),("treasury.operation","PAYROLL")])
def test_cloud_rejects_legacy_partial_financial_upload_even_with_grant(agency,label,source):
    from types import SimpleNamespace
    from apps.core.models import Branch
    from apps.treasury.models import Treasury
    from apps.sync.security import authorize_entry
    branch=Branch.objects.get(company=agency)
    treasury=Treasury.objects.create(company=agency,branch=branch,code="OLD-UPLOAD",label="Old upload")
    peer=SimpleNamespace(company_id=agency.pk,branch_id=branch.pk,node_id="legacy",read_entities=[label],write_entities=[label])
    entry={"entity":label,"object_id":str(uuid.uuid4()),"op":"upsert","version":timezone.now().isoformat(),"origin_node":"legacy",
        "payload":{"company_id":str(agency.pk),"branch_id":str(branch.pk),"treasury_id":str(treasury.pk)}}
    if source:entry["payload"]["source"]=source;entry["payload"].pop("branch_id")
    with pytest.raises(PermissionDenied):authorize_entry(peer,entry,writing=True)


@pytest.mark.parametrize("source",["MANUAL","ROAD_FEE_AUTO"])
def test_independent_transport_and_manual_cash_queues_remain_uploadable(agency,monkeypatch,source):
    from types import SimpleNamespace
    from apps.core.models import Branch
    from apps.treasury.models import Treasury,Operation
    from apps.sync import services
    from apps.sync.capture import snapshot
    from apps.sync.security import authorize_entry
    from apps.sync.guard import unsupported_financial_entry
    branch=Branch.objects.get(company=agency)
    treasury=Treasury.objects.create(company=agency,branch=branch,code="SAFE-CASH",label="Safe cash")
    operation=Operation.objects.create(company=agency,treasury=treasury,amount=100,kind="RECEIPT",source=source)
    entry={"entity":"treasury.operation","object_id":str(operation.pk),"op":"upsert","version":operation.updated_at.isoformat(),"origin_node":services.node_id(),"payload":snapshot(operation)}
    assert not unsupported_financial_entry(entry)
    peer=SimpleNamespace(company_id=agency.pk,branch_id=branch.pk,node_id=services.node_id(),read_entities=["treasury.operation"],write_entities=["treasury.operation"])
    assert authorize_entry(peer,entry,writing=True)
    row=ChangeLog.objects.create(entity=entry["entity"],object_id=operation.pk,op="upsert",payload=entry["payload"],version=operation.updated_at,origin_node=services.node_id())
    assert [candidate.pk for candidate in services.outbound_changes(agency)]==[row.pk]
    monkeypatch.setattr(services,"request_json",lambda *a,**kw:{"failed":0,"applied":1})
    assert services.push(agency).ops_ok==1
    row.refresh_from_db();assert row.synced_at is not None


@pytest.mark.parametrize("mode",["masked_original","business_reversal","unknown_reversal","cyclic_reversal"])
def test_financial_cash_provenance_cannot_escape_quarantine(agency,mode):
    from apps.core.models import Branch
    from apps.treasury.models import Treasury,Operation
    from apps.sync.guard import unsupported_financial_entry
    branch=Branch.objects.get(company=agency)
    treasury=Treasury.objects.create(company=agency,branch=branch,code="OLD-CASH",label="Old cash")
    original=Operation.objects.create(company=agency,treasury=treasury,amount=100,kind="RECEIPT",source="BUSINESS")
    entry={"entity":"treasury.operation","object_id":str(uuid.uuid4()),"payload":{"company_id":str(agency.pk),"source":"REVERSAL","reversal_of_id":str(original.pk)}}
    if mode=="masked_original":entry.update(object_id=str(original.pk),payload={"source":"MANUAL","reversal_of_id":None})
    if mode=="unknown_reversal":entry["payload"]["reversal_of_id"]=str(uuid.uuid4())
    if mode=="cyclic_reversal":
        Operation.objects.filter(pk=original.pk).update(source="REVERSAL",reversal_of=original)
    assert unsupported_financial_entry(entry)


@pytest.mark.parametrize("payload",[["broken"],"broken",1])
def test_malformed_retained_cash_payload_stays_blocked_without_status_crash(agency,payload):
    from apps.sync import services
    row=ChangeLog.objects.create(entity="treasury.operation",object_id=uuid.uuid4(),op="upsert",payload=payload,version=timezone.now(),origin_node=services.node_id())
    assert services.pending_summary(agency)=={"total":1,"uploadable":0,"blocked":1}
    row.refresh_from_db();assert row.synced_at is None
