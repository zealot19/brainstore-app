import pytest
from apps.accounting import services as S
from apps.accounting.models import FiscalYear
from apps.core.errors import BusinessError
from tests_support.accounting import setup_accounting


def test_stale_year_cannot_close_twice(seeded):
    a = setup_accounting(seeded)
    year = a['year']
    stale = FiscalYear.objects.get(pk=year.pk)
    S.close_year(seeded, a['admin'], year, early_ok=True)
    with pytest.raises(BusinessError):
        S.close_year(seeded, a['admin'], stale, early_ok=True)


def test_closed_year_rejects_stale_entry_invalidation(seeded):
    from tests_support.accounting import post
    a = setup_accounting(seeded)
    entry = post(a, [('5711', 100, 0), ('1013', 0, 100)])
    assert entry.fiscal_year.status == 'OPEN'
    S.close_year(seeded, a['admin'], a['year'], early_ok=True)
    with pytest.raises(BusinessError):
        S.invalidate_entry(seeded, a['admin'], entry, 'Stale screen')
    entry.refresh_from_db()
    assert entry.status == 'VALIDATED'


@pytest.mark.django_db(transaction=True)
def test_postgresql_opposite_year_edits_do_not_deadlock(seeded, monkeypatch):
    from datetime import date
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier, local
    from django.db import connection, connections
    from apps.accounting.models import Entry, Journal
    from apps.core.models import Company, Branch
    from apps.iam.models import User
    from tests_support.accounting import post
    if connection.vendor != 'postgresql':
        pytest.skip('Requires PostgreSQL row locks and independent connections')
    a = setup_accounting(seeded)
    y = a['year'].year
    FiscalYear.objects.create(company=seeded, year=y+1, start_date=date(y+1,1,1), end_date=date(y+1,12,31))
    settings = S.settings_for(seeded)
    settings.allow_out_of_year = True
    settings.save()
    first = post(a, [('5711',100,0),('1013',0,100)], validate=False)
    second = post(a, [('5711',100,0),('1013',0,100)], on=date(y+1,1,2), validate=False)
    gate, state = Barrier(2), local()
    original = S.year_of
    def synchronized_year(*args):
        result = original(*args)
        if not getattr(state, 'synchronized', False):
            state.synchronized = True
            gate.wait(timeout=10)
        return result
    monkeypatch.setattr(S, 'year_of', synchronized_year)
    def move(pair):
        pk, day = pair
        try:
            company = Company.objects.get(pk=seeded.pk)
            user = User.objects.get(pk=a['admin'].pk)
            entry = Entry.objects.get(pk=pk)
            header = dict(date=day, journal=Journal.objects.get(pk=entry.journal_id),
                          branch=Branch.objects.get(pk=entry.branch_id), label='Moved')
            return S.save_entry(company,user,entry,header,[
                dict(account='5711',debit=100,credit=0),dict(account='1013',debit=0,credit=100)]).date
        finally:
            connections.close_all()
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(move, [(first.pk,date(y+1,1,3)),(second.pk,date(y,1,3))]))
    assert results == [date(y+1,1,3),date(y,1,3)]
