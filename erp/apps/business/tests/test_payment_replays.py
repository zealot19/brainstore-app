"""A stale screen must not replay a financial transition."""
import pytest

from apps.business import payments as PAY
from apps.business.models import Operation, Settlement
from apps.core.errors import BusinessError
from apps.treasury.services import balance
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


def test_stale_cheque_cannot_be_cashed_twice(biz):
    b = biz
    company, user = b["admin"].company, b["admin"]
    settlement = PAY.create_settlement(company, user, "SALE", {
        "partner": b["customer"], "treasury": b["bank"], "amount": 100, "mode": "CHEQUE",
    }, [])
    stale = Settlement.objects.get(pk=settlement.pk)
    PAY.cash(company, user, settlement)
    first_balance = balance(b["bank"])
    with pytest.raises(BusinessError):
        PAY.cash(company, user, stale)
    assert balance(b["bank"]) == first_balance
    assert settlement.treasury_operations.count() == 1


def test_stale_operation_cannot_post_twice(biz):
    b = biz
    company, user = b["admin"].company, b["admin"]
    op = Operation.objects.create(company=company, number="REPLAY", kind="INCOME", treasury=b["bank"], amount=100,
                                  label="Receipt")
    stale = Operation.objects.get(pk=op.pk)
    PAY.validate_operation(company, user, op)
    first_balance = balance(b["bank"])
    with pytest.raises(BusinessError):
        PAY.validate_operation(company, user, stale)
    assert balance(b["bank"]) == first_balance
    assert op.treasury_operations.count() == 1


def test_stale_cheque_cannot_reopen_cancelled_payment(biz):
    b = biz
    company, user = b["admin"].company, b["admin"]
    settlement = PAY.create_settlement(company, user, "SALE", {
        "partner": b["customer"], "treasury": b["bank"], "amount": 100, "mode": "CHEQUE",
    }, [])
    stale = Settlement.objects.get(pk=settlement.pk)
    PAY.cancel_settlement(company, user, settlement, "Cancelled")
    with pytest.raises(BusinessError):
        PAY.remit(company, user, stale)
    settlement.refresh_from_db()
    assert settlement.status == "CANCELLED"
