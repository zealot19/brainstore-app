"""Payroll transitions must validate persisted state before changing money or slips."""
import pytest

from apps.core.errors import BusinessError
from apps.payroll import services as P
from apps.payroll.models import Payment
from apps.treasury.services import balance
from tests_support.hr import setup_hr


@pytest.fixture
def payment(seeded):
    hr = setup_hr(seeded)
    pay = P.draft_payment(seeded, "LEAVE_ALLOWANCE", 100, "TRANSFER", hr["bank"], person=hr["person"])
    return hr, pay


def test_stale_draft_cannot_cancel_validated_payment(payment):
    hr, pay = payment
    stale = Payment.objects.get(pk=pay.pk)
    P.validate_payment(pay, hr["admin"])
    first_balance = balance(hr["bank"])
    with pytest.raises(BusinessError):
        P.cancel_payment(stale, hr["admin"])
    pay.refresh_from_db()
    assert pay.status == "VALIDATED"
    assert balance(hr["bank"]) == first_balance


def test_stale_validated_payment_cannot_invalidate_twice(payment):
    hr, pay = payment
    before = balance(hr["bank"])
    P.validate_payment(pay, hr["admin"])
    pay.refresh_from_db()
    stale = Payment.objects.select_related("treasury_operation").get(pk=pay.pk)
    P.invalidate_payment(pay, hr["admin"], "Correction")
    with pytest.raises(BusinessError):
        P.invalidate_payment(stale, hr["admin"], "Repeated correction")
    assert balance(hr["bank"]) == before
