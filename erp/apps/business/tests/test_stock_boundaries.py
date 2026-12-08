import pytest
from apps.business import stock as S
from apps.business.models import StockMove, StockLot
from apps.core.errors import BusinessError
from tests_support.business import setup_business


@pytest.mark.parametrize('quantity', [0, -1])
def test_stock_exit_requires_positive_quantity(seeded, quantity):
    b = setup_business(seeded)
    before = StockMove.objects.count()
    with pytest.raises(BusinessError):
        S.manual_exit(seeded, b['admin'], b['filter'], quantity)
    assert StockMove.objects.count() == before


def test_explicit_stock_lot_must_belong_to_selected_item(seeded):
    b = setup_business(seeded)
    wrong = StockLot.objects.filter(company=seeded, article=b['oil']).first()
    before = wrong.qty_on_hand
    with pytest.raises(BusinessError):
        S.manual_exit(seeded, b['admin'], b['filter'], 1, lot=wrong)
    wrong.refresh_from_db()
    assert wrong.qty_on_hand == before
