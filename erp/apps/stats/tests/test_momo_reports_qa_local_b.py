"""QA-LOCAL-20261223-B · DEF-LOCAL-B-015 : le récapitulatif et le flux de trésorerie ne comptent pas le
Mobile Money déclaré au guichet comme encaissé ; il reste affiché à part."""
from types import SimpleNamespace

import pytest
from django.test import RequestFactory
from django.utils import timezone

from apps.stats.reports import flux, recap
from apps.treasury.models import Payment
from tests_support.booking import setup_booking


@pytest.fixture
def rq(seeded):
    bk = setup_booking(seeded)
    Payment.objects.create(company=seeded, treasury=bk['desk'], source='TICKET', amount=10000, mode='CASH')
    Payment.objects.create(company=seeded, treasury=bk['desk'], source='TICKET', amount=1900, mode='MOMO')
    request = RequestFactory().get('/report')
    request.company, request.user = seeded, SimpleNamespace(is_superuser=True)
    return request, bk


def test_recap_total_excludes_declared_mobile_money(rq):
    request, _bk = rq
    today = timezone.localdate()
    _cols, _rows, total = recap(request, today, today)
    assert total['total'] == 10000 and total['declare'] == 1900 and total['pax'] == 1


def test_cash_flow_matches_till_balance(rq):
    request, bk = rq
    today = timezone.localdate()
    _cols, rows, _total = flux(request, today, today)
    row = next(r for r in rows if r['tresorerie'].startswith(bk['desk'].code + ' '))
    assert row['entrees'] == 10000 and row['declare'] == 1900 and row['solde'] == 10000
