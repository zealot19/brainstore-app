from datetime import date
from types import SimpleNamespace

import pytest
from django.urls import reverse

from apps.business.models import Allocation, Document, Settlement
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


def invoice(biz, **values):
    args = dict(company=biz['admin'].company, branch=biz['branch'], partner=biz['customer'],
                direction='SALE', kind='INVOICE', status='PAID', date=date(2026, 1, 1),
                payment_days=30, total_ttc=1000, paid_amount=1000)
    args.update(values)
    return Document.objects.create(**args)


def test_aged_report_uses_due_date_and_dated_allocations(biz):
    from apps.business.reports import aged_balances
    doc = invoice(biz)
    settlement = Settlement.objects.create(company=doc.company, partner=doc.partner, direction='SALE',
                                            amount=400, date=date(2026, 3, 1))
    Allocation.objects.create(document=doc, settlement=settlement, amount=400)
    invoice(biz, date=date(2026, 5, 1))
    invoice(biz, status='CANCELLED')
    rows = aged_balances(doc.company, 'SALE', date(2026, 2, 1))
    assert len(rows) == 1
    assert rows[0]['buckets'] == [0, 1000, 0, 0, 0]
    assert aged_balances(doc.company, 'SALE', date(2026, 3, 1))[0]['outstanding'] == 600


def test_reconciliation_preview_match_and_reopen(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    user, bank = biz['admin'], biz['bank']
    rows = R.parse_statement('date,amount,reference\n2026-02-01,+500,R1\n')
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 100, rows)
    line = statement.lines.get()
    op = Operation.objects.create(company=user.company, treasury=bank, date=line.date,
                                  kind='RECEIPT', status='VALIDATED', amount=500)
    R.match_line(user.company, user, line, operation=op)
    assert R.summary(statement)['matched'] == 500
    R.unmatch_line(user.company, user, line)
    assert R.summary(statement)['matched'] == 0
    assert Operation.objects.filter(company=user.company, treasury=bank).count() == 1


def test_statement_rejects_invalid_csv_and_duplicate_movement(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    with pytest.raises(ValueError):
        R.parse_statement('date,amount,reference\n2026-02-30,500,R1\n')
    bank, user = biz['bank'], biz['admin']
    rows = R.parse_statement('date,amount,reference\n2026-02-01,500,R1\n2026-02-01,500,R2\n')
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 0, rows)
    op = Operation.objects.create(company=user.company, treasury=bank, date=date(2026, 2, 1), kind='RECEIPT', status='VALIDATED', amount=500)
    a, b = statement.lines.all()
    R.match_line(user.company, user, a, operation=op)
    with pytest.raises(ValueError):
        R.match_line(user.company, user, b, operation=op)


def test_visibility_pages_render(biz, admin_client):
    for name in ('aged', 'reconciliation'):
        assert admin_client.get(reverse('business:' + name)).status_code == 200


def test_trace_links_use_source_references_and_permissions(biz):
    from apps.business.traceability import document_links
    from apps.treasury.models import Operation
    doc = invoice(biz)
    settlement = Settlement.objects.create(company=doc.company, partner=doc.partner, direction='SALE', amount=500)
    Allocation.objects.create(document=doc, settlement=settlement, amount=500)
    op = Operation.objects.create(company=doc.company, treasury=biz['bank'], kind='RECEIPT', amount=500)
    settlement.treasury_operations.add(op)
    request = SimpleNamespace(user=biz['admin'], company=doc.company)
    links = document_links(request, doc)
    assert any(link['url'] == reverse('biz-regl-vente-detail', args=[settlement.pk]) for link in links)
    assert any(link['url'] == reverse('bk-operations-detail', args=[op.pk]) for link in links)
    request.user = SimpleNamespace(is_superuser=False, has_priv=lambda code: False)
    assert document_links(request, doc) == []


def test_bank_scope_and_cross_account_matching_are_rejected(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation, Treasury
    user, bank = biz['admin'], biz['bank']
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 0,
                                  R.parse_statement('date,amount,reference\n2026-02-01,-50,R1\n'))
    other = Treasury.objects.create(company=user.company, kind='BANK', code='OTHER', label='Other')
    op = Operation.objects.create(company=user.company, treasury=other, kind='EXPENSE', status='VALIDATED', amount=50)
    with pytest.raises(ValueError):
        R.match_line(user.company, user, statement.lines.get(), operation=op)
    from apps.iam.models import User
    limited = User.objects.create(company=user.company, username='bank-limited')
    bank.managers.add(user)
    assert not R.banks(user.company, limited).filter(pk=bank.pk).exists()


def test_reconciliation_match_records_audit(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    from apps.audit.services import history_for
    user, bank = biz['admin'], biz['bank']
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 0,
                                  R.parse_statement('date,amount,reference\n2026-02-01,50,R1\n'))
    op = Operation.objects.create(company=user.company, treasury=bank, date=date(2026, 2, 1), kind='RECEIPT', status='VALIDATED', amount=50)
    line = statement.lines.get()
    R.match_line(user.company, user, line, operation=op)
    assert history_for(line)


def test_reconciliation_exposes_original_and_reversal_legs(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    user, bank = biz['admin'], biz['bank']
    original = Operation.objects.create(company=user.company, treasury=bank, date=date(2026, 2, 1), kind='RECEIPT', status='INVALIDATED', amount=50)
    reversal = Operation.objects.create(company=user.company, treasury=bank, date=date(2026, 2, 1), kind='EXPENSE', status='VALIDATED', amount=50,
                                         source='REVERSAL', reversal_of=original)
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 0,
                                  R.parse_statement('date,amount,reference\n2026-02-01,50,R1\n2026-02-01,-50,R2\n'))
    candidates = R.movements(statement)
    assert {m['object'].pk for m in candidates} == {original.pk, reversal.pk}
    assert sum(m['amount'] for m in candidates) == 0


def test_aged_document_scope_respects_partner_managers(biz):
    from apps.business.visibility import visible_documents
    from apps.iam.models import User
    doc = invoice(biz)
    user = User.objects.create(company=doc.company, username='report-limited')
    user.branches.add(biz['branch'])
    doc.partner.managers.add(biz['admin'])
    request = SimpleNamespace(user=user, company=doc.company)
    assert not visible_documents(request, 'SALE').filter(pk=doc.pk).exists()
    doc.partner.managers.add(user)
    assert visible_documents(request, 'SALE').filter(pk=doc.pk).exists()


@pytest.mark.parametrize('body', ['2026-02-01,50', '2026-02-01,9223372036854775808,R1', '2026-02-01,50,R1,extra'])
def test_statement_preview_rejects_incomplete_and_overflow_rows(body):
    from apps.business.reconciliation import parse_statement
    with pytest.raises(ValueError):
        parse_statement('date,amount,reference\n' + body + '\n')


def test_statement_csv_parser_errors_are_validation_errors():
    from apps.business.reconciliation import parse_statement
    with pytest.raises(ValueError):
        parse_statement('date,amount,reference\n2026-02-01,50,' + 'x' * 150000 + '\n')


def test_statement_matching_excludes_future_movements(biz):
    from apps.business import reconciliation as R
    from apps.treasury.models import Operation
    user, bank = biz['admin'], biz['bank']
    statement = R.import_statement(user.company, user, bank, date(2026, 2, 1), 0,
                                  R.parse_statement('date,amount,reference\n2026-02-01,50,R1\n'))
    op = Operation.objects.create(company=user.company, treasury=bank, kind='RECEIPT', status='VALIDATED', amount=50,
                                  date=date(2026, 3, 1))
    with pytest.raises(ValueError):
        R.match_line(user.company, user, statement.lines.get(), operation=op)


def test_dashboard_ageing_uses_due_dates_and_excludes_future(biz):
    from apps.business.reports import ageing
    invoice(biz)
    invoice(biz, date=date(2026, 5, 1), paid_amount=0, status='UNPAID')
    buckets = ageing(biz['admin'].company, 'SALE', date(2026, 2, 1))
    assert buckets['1-30'] == 1000
    assert sum(v for k, v in buckets.items() if k != 'échu') == 1000


def test_statement_http_preview_requires_confirmation_without_posting(biz, admin_client):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from apps.business.models import BankStatement
    from apps.treasury.models import Operation
    url = reverse('business:reconciliation')
    before = Operation.objects.count()
    response = admin_client.post(url, {'action': 'preview', 'bank': str(biz['bank'].pk), 'date': '2026-02-01',
                                      'opening': '200', 'file': SimpleUploadedFile('statement.csv', b'date,amount,reference\n2026-02-01,-50,FEE1\n')})
    assert response.status_code == 200
    assert b'FEE1' in response.content
    assert BankStatement.objects.count() == 0
    response = admin_client.post(url, {'action': 'import'})
    assert response.status_code == 302
    assert BankStatement.objects.get().lines.get().amount == -50
    assert Operation.objects.count() == before
    assert admin_client.post(url, {'action': 'import'}).status_code == 200
    assert BankStatement.objects.count() == 1
