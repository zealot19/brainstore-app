"""QA-LOCAL-20261223-A: stock moves once along the document chain; one credit note per return."""
import pytest

from apps.business import documents as DOC
from apps.business import stock as STK
from apps.core.errors import BusinessError
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


def header(biz, direction, kind, partner):
    h = DOC.defaults(biz['admin'].company, direction, kind, partner)
    h.update(branch=biz['branch'], partner=partner)
    return h


def test_sale_invoice_from_a_delivered_order_does_not_remove_stock_again(biz):
    c, u = biz['admin'].company, biz['admin']
    order = DOC.save_document(c, u, None, 'SALE', 'ORDER', header(biz, 'SALE', 'ORDER', biz['customer']),
                              [{'ref': 'FH-YUT', 'qty': 2, 'unit_price': 14500, 'rate': 0}])
    h, rows = DOC.conversion_preset(c, order, 'DELIVERY')
    DOC.deliver(c, u, DOC.save_document(c, u, None, 'SALE', 'DELIVERY', h, rows, source=order))
    assert STK.on_hand(c, biz['filter']) == 8
    h, rows = DOC.conversion_preset(c, order, 'INVOICE')
    invoice = DOC.save_document(c, u, None, 'SALE', 'INVOICE', h, rows, source=order)
    assert not invoice.stock_moved and STK.on_hand(c, biz['filter']) == 8


def test_purchase_invoice_from_a_received_order_does_not_add_stock_again(biz):
    c, u = biz['admin'].company, biz['admin']
    order = DOC.save_document(c, u, None, 'PURCHASE', 'ORDER', header(biz, 'PURCHASE', 'ORDER', biz['supplier']),
                              [{'ref': 'FH-YUT', 'qty': 5, 'unit_price': 4000, 'rate': 0}])
    h, rows = DOC.conversion_preset(c, order, 'DELIVERY')
    DOC.deliver(c, u, DOC.save_document(c, u, None, 'PURCHASE', 'DELIVERY', h, rows, source=order))
    assert STK.on_hand(c, biz['filter']) == 15
    h, rows = DOC.conversion_preset(c, order, 'INVOICE')
    invoice = DOC.save_document(c, u, None, 'PURCHASE', 'INVOICE', h, rows, source=order)
    assert not invoice.stock_moved and STK.on_hand(c, biz['filter']) == 15


def test_a_return_gets_only_one_credit_note(biz):
    c, u = biz['admin'].company, biz['admin']
    order = DOC.save_document(c, u, None, 'SALE', 'ORDER', header(biz, 'SALE', 'ORDER', biz['customer']),
                              [{'ref': 'FH-YUT', 'qty': 2, 'unit_price': 14500, 'rate': 0}])
    h, rows = DOC.conversion_preset(c, order, 'DELIVERY')
    delivery = DOC.save_document(c, u, None, 'SALE', 'DELIVERY', h, rows, source=order)
    DOC.deliver(c, u, delivery)
    h, rows = DOC.conversion_preset(c, delivery, 'RETURN')
    rows[0]['qty'] = 1
    ret = DOC.save_document(c, u, None, 'SALE', 'RETURN', h, rows, source=delivery)
    DOC.do_return(c, u, ret)
    h, rows = DOC.conversion_preset(c, ret, 'CREDIT_NOTE')
    DOC.save_document(c, u, None, 'SALE', 'CREDIT_NOTE', h, rows, source=ret)
    with pytest.raises(BusinessError) as error:
        DOC.save_document(c, u, None, 'SALE', 'CREDIT_NOTE', h, rows, source=ret)
    assert error.value.code == 'ALREADY_CREDITED'
