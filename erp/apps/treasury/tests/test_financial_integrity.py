from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
from django.db import connection, connections, transaction

from apps.core.errors import BusinessError
from apps.treasury.models import Operation, Treasury
from apps.treasury import services as T
from tests_support.business import setup_business


def test_stale_operation_cannot_reverse_twice(seeded):
    b = setup_business(seeded)
    op = T.make_operation(seeded, kind='RECEIPT', group='BUSINESS', treasury=b['bank'], amount=100,
                          label='Receipt', user=b['admin'])
    stale = Operation.objects.get(pk=op.pk)
    T.invalidate_operation(op, b['admin'], 'Correction', check_manager=False)
    with pytest.raises(BusinessError):
        T.invalidate_operation(stale, b['admin'], 'Repeated correction', check_manager=False)
    assert Operation.objects.filter(reversal_of=op).count() == 1


def test_stale_closed_treasury_is_not_usable(seeded):
    from apps.business.payments import check_treasury
    b = setup_business(seeded)
    Treasury.objects.filter(pk=b['desk'].pk).update(closed=True)
    with pytest.raises(BusinessError):
        with transaction.atomic():
            check_treasury(b['desk'], 'SALE')


def test_stale_draft_cannot_revalidate_reversed_operation(seeded):
    b = setup_business(seeded)
    b['bank'].managers.add(b['admin'])
    op = Operation.objects.create(company=seeded, treasury=b['bank'], kind='RECEIPT', amount=100)
    stale = Operation.objects.get(pk=op.pk)
    T.validate_operation(op, b['admin'])
    T.invalidate_operation(op, b['admin'], 'Correction')
    with pytest.raises(BusinessError):
        T.validate_operation(stale, b['admin'])


@pytest.mark.django_db(transaction=True)
def test_postgresql_competing_payments_cannot_overdraw(seeded):
    if connection.vendor != 'postgresql':
        pytest.skip('Requires PostgreSQL row locks and independent connections')
    from apps.business import payments as P
    from apps.business.models import Partner
    from apps.iam.models import User
    from apps.core.models import Company
    b = setup_business(seeded)
    bank = b['bank']
    bank.opening_balance = 100
    bank.save()
    other = Partner.objects.create(company=seeded, role='SUPPLIER', code='OTHER-RACE', name='Other supplier')
    gate = Barrier(2)
    def pay(partner_id):
        try:
            company = Company.objects.get(pk=seeded.pk)
            user = User.objects.get(pk=b['admin'].pk)
            account = Treasury.objects.get(pk=bank.pk)
            partner = Partner.objects.get(pk=partner_id)
            gate.wait(timeout=10)
            try:
                P.create_settlement(company, user, 'PURCHASE', dict(partner=partner, treasury=account, amount=80), [])
                return 'paid'
            except BusinessError:
                return 'refused'
        finally:
            connections.close_all()
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(pay, [b['supplier'].pk, other.pk]))
    assert sorted(results) == ['paid', 'refused']
    assert T.balance(Treasury.objects.get(pk=bank.pk)) == 20
