"""Existing imported records must not bypass the offline write boundary."""
from datetime import date
import pytest
from django.core.exceptions import PermissionDenied
from django.test import override_settings
from apps.business.tests.test_visibility import biz, invoice


def test_local_bank_unmatch_retains_existing_evidence(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    from apps.audit.services import history_for
    user,bank=biz['admin'],biz['bank']
    statement=R.import_statement(user.company,user,bank,date(2026,2,1),0,
        R.parse_statement('date,amount,reference\n2026-02-01,500,R1\n'))
    line=statement.lines.get()
    op=Operation.objects.create(company=user.company,treasury=bank,date=line.date,
                                kind='RECEIPT',status='VALIDATED',amount=500)
    R.match_line(user.company,user,line,operation=op)
    line.refresh_from_db()
    before=(line.operation_id,line.matched_by_id,line.matched_at,len(history_for(line)))
    with override_settings(AGENCY_MODE=False,SYNC_ENABLED=True,NODE_ROLE='agency'):
        with pytest.raises(PermissionDenied,match='société en ligne'):
            R.unmatch_line(user.company,user,line)
    line.refresh_from_db()
    assert (line.operation_id,line.matched_by_id,line.matched_at,len(history_for(line)))==before
    assert R.summary(statement)['matched']==500
    R.unmatch_line(user.company,user,line)
    assert R.summary(statement)['matched']==0


def test_local_archive_retains_existing_document_visibility(biz):
    from apps.business.documents import archive_documents
    from apps.business.services import settings_for
    doc=invoice(biz)
    settings=settings_for(doc.company)
    settings.archive_invoice=date(2026,2,1)
    settings.save()
    with override_settings(AGENCY_MODE=False,SYNC_ENABLED=True,NODE_ROLE='agency'):
        with pytest.raises(PermissionDenied,match='société en ligne'):
            archive_documents(doc.company)
    doc.refresh_from_db()
    assert not doc.archived
    assert doc.status=='PAID' and doc.paid_amount==1000
    archive_documents(doc.company)
    doc.refresh_from_db()
    assert doc.archived
