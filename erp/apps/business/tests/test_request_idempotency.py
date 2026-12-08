import pytest
from apps.business import payments as P
from apps.business.models import Settlement
from apps.core.errors import BusinessError
from apps.treasury.services import balance
from tests_support.business import setup_business
from conftest import H


def test_payment_request_retry_returns_original_without_reposting(seeded):
    b = setup_business(seeded)
    data = dict(partner=b['customer'], treasury=b['bank'], amount=100, request_key='request-one-001')
    before = balance(b['bank'])
    first = P.create_settlement(seeded, b['admin'], 'SALE', data, [])
    again = P.create_settlement(seeded, b['admin'], 'SALE', data, [])
    assert again.pk == first.pk
    assert balance(b['bank']) == before + 100


def test_payment_request_key_cannot_be_reused_for_changed_amount(seeded):
    b = setup_business(seeded)
    data = dict(partner=b['customer'], treasury=b['bank'], amount=100, request_key='request-one-002')
    P.create_settlement(seeded, b['admin'], 'SALE', data, [])
    with pytest.raises(BusinessError):
        P.create_settlement(seeded, b['admin'], 'SALE', dict(data, amount=101), [])
    assert Settlement.objects.filter(company=seeded).count() == 1


def test_http_payment_retry_keeps_one_receipt(seeded, admin_client):
    b = setup_business(seeded)
    data = dict(partner=str(b['customer'].pk), treasury=str(b['bank'].pk), amount='100',
                _request_key='request-http-001')
    first = admin_client.post('/commerce/reglements/clients/nouveau/', data, **H)
    second = admin_client.post('/commerce/reglements/clients/nouveau/', data, **H)
    assert first.status_code == second.status_code == 200
    assert Settlement.objects.filter(company=seeded).count() == 1


@pytest.mark.django_db(transaction=True)
def test_postgresql_receipt_lock_does_not_block_other_company_records(seeded, monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event
    from django.db import connection, connections, transaction
    from apps.core.models import Company
    from apps.iam.models import User
    from apps.treasury.models import Treasury
    from apps.treasury import services as T
    if connection.vendor != 'postgresql':
        pytest.skip('Requires independent PostgreSQL foreign-key locks')
    b = setup_business(seeded)
    other = Treasury.objects.create(company=seeded, kind='BANK', code='LOCK-PROBE', label='Other bank')
    locked, release = Event(), Event()
    original = P.check_treasury
    def paused(*args, **kwargs):
        locked.set()
        assert release.wait(10)
        return original(*args, **kwargs)
    monkeypatch.setattr(P, 'check_treasury', paused)
    def keyed_payment():
        try:
            return P.create_settlement(Company.objects.get(pk=seeded.pk), User.objects.get(pk=b['admin'].pk), 'SALE',
                dict(partner=b['customer'], treasury=b['bank'], amount=100, request_key='request-lock-001'), []).pk
        finally:
            connections.close_all()
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(keyed_payment)
        assert locked.wait(10)
        try:
            with transaction.atomic():
                with connection.cursor() as cursor:
                    cursor.execute("SET LOCAL lock_timeout = '1000ms'")
                T.make_operation(seeded, kind='RECEIPT', group='BUSINESS', treasury=other, amount=1,
                                 label='Independent receipt', user=b['admin'])
        finally:
            release.set()
        assert future.result(timeout=10)
