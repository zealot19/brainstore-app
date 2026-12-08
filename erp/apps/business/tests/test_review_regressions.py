import pytest
from decimal import Decimal
from datetime import date
from django.utils import timezone
from conftest import seeded
from tests_support.business import setup_business
from apps.business import documents as DOC, payments as PAY, stock as STK
from apps.business.models import Partner, Document
from apps.core.errors import BusinessError

@pytest.fixture
def biz(seeded):
    return setup_business(seeded)

def mk(b, kind='INVOICE', ref='LOC-70', price=100, qty=1, source=None, rows=None):
    c=b['admin'].company
    h=DOC.defaults(c,'SALE',kind,b['customer'])
    h.update(branch=b['branch'],partner=b['customer'],vat_rate=0,precompte_rate=0)
    return DOC.save_document(c,b['admin'],None,'SALE',kind,h,rows or [{'ref':ref,'qty':qty,'unit_price':price,'rate':0}],source=source)

def test_duplicate_allocations_must_not_overpay(biz):
    b=biz; c=b['admin'].company; d=mk(b)
    with pytest.raises(BusinessError):
        PAY.create_settlement(c,b['admin'],'SALE',{'partner':b['customer'],'treasury':b['bank'],'amount':200},[(d,100),(d,100)])

def test_offset_cannot_exceed_credit_note(biz):
    b=biz; c=b['admin'].company; d=mk(b); cn=mk(b,'CREDIT_NOTE',price=10)
    with pytest.raises(BusinessError):
        PAY.create_settlement(c,b['admin'],'SALE',{'partner':b['customer'],'kind':'OFFSET','mode':'OFFSET','amount':100,'credit_note':cn},[(d,100)])

def test_cancelled_source_must_not_be_converted(biz):
    b=biz; c=b['admin'].company; quote=mk(b,'QUOTE'); DOC.cancel(c,b['admin'],quote,'test')
    with pytest.raises(BusinessError):
        mk(b,source=quote)

def test_edited_delivery_keeps_source_line_and_order_counter(biz):
    b=biz; c=b['admin'].company; order=mk(b,'ORDER',ref='FH-YUT',price=14500,qty=2)
    h,rows=DOC.conversion_preset(c,order,'DELIVERY')
    d=DOC.save_document(c,b['admin'],None,'SALE','DELIVERY',h,rows,source=order)
    DOC.save_document(c,b['admin'],d,'SALE','DELIVERY',h,rows)
    assert d.lines.first().source_line_id is not None

def test_count_cannot_make_negative_inventory(biz):
    b=biz; c=b['admin'].company; lot=b['filter'].stock_lots.first() if hasattr(b['filter'],'stock_lots') else None
    from apps.business.models import StockLot
    lot=StockLot.objects.filter(company=c,article=b['filter']).first()
    with pytest.raises(BusinessError):
        STK.post_count(c,b['admin'],{str(lot.pk):Decimal('-1')},b['wh'])

def test_bad_numeric_price_is_not_silently_zero(biz):
    with pytest.raises(BusinessError):
        mk(biz,price='garbage')

def test_fixed_discount_cannot_exceed_subtotal(biz):
    b=biz; c=b['admin'].company
    h=DOC.defaults(c,'SALE','INVOICE',b['customer']); h.update(branch=b['branch'],partner=b['customer'],vat_rate=0,precompte_rate=0,discount_type='AMOUNT',discount=200)
    with pytest.raises(BusinessError):
        DOC.save_document(c,b['admin'],None,'SALE','INVOICE',h,[{'ref':'LOC-70','qty':1,'unit_price':100,'rate':0}])

@pytest.mark.parametrize('value', ['NaN', 'Infinity', '-Infinity', 'garbage'])
def test_nonfinite_financial_values_rejected(value):
    from apps.business.services import D
    with pytest.raises(BusinessError):
        D(value)

def test_stock_accounting_import_respects_branch(biz):
    from tests_support.accounting import setup_accounting
    from apps.accounting.imports import Plan, biz_stock
    from apps.core.models import Branch
    b=biz; c=b['admin'].company; setup_accounting(c)
    other=Branch.objects.filter(company=c).exclude(pk=b['wh'].branch_id).first()
    assert other is not None
    plan=Plan(c)
    today=timezone.localdate()
    biz_stock(plan,today,today,other,other,'test')
    assert plan.result() == []

def test_stored_names_cannot_escape_editor_scripts(biz, admin_client):
    from tests_support.accounting import setup_accounting
    from apps.accounting.models import Account
    from django.urls import reverse
    from conftest import H
    b=biz; c=b['admin'].company; setup_accounting(c)
    payload='</script><img src=x onerror=alert(99)>'
    b['rental'].name=payload; b['rental'].save()
    a=Account.objects.get(company=c,number='5711'); a.label=payload; a.save()
    for name in ('biz-vente-facture-new','acc-operations-new'):
        response=admin_client.get(reverse(name),**H)
        assert response.status_code == 200
        assert payload not in response.content.decode()

def test_draft_deliveries_cannot_overdeliver_order(biz):
    b=biz; c=b['admin'].company; order=mk(b,'ORDER',ref='FH-YUT',price=14500,qty=3)
    h,rows=DOC.conversion_preset(c,order,'DELIVERY'); rows[0]['qty']=2
    d1=DOC.save_document(c,b['admin'],None,'SALE','DELIVERY',h,rows,source=order)
    d2=DOC.save_document(c,b['admin'],None,'SALE','DELIVERY',h,rows,source=order)
    DOC.deliver(c,b['admin'],d1)
    with pytest.raises(BusinessError):
        DOC.deliver(c,b['admin'],d2)

def test_duplicate_source_rows_cannot_overdeliver_order(biz):
    b=biz; c=b['admin'].company; order=mk(b,'ORDER',ref='FH-YUT',price=14500,qty=3)
    h,rows=DOC.conversion_preset(c,order,'DELIVERY'); rows[0]['qty']=2
    with pytest.raises(BusinessError):
        DOC.save_document(c,b['admin'],None,'SALE','DELIVERY',h,rows+rows,source=order)

def test_changing_invoice_customer_checks_new_credit_limit(biz):
    b=biz; c=b['admin'].company; doc=mk(b)
    other=Partner.objects.create(company=c,role='CUSTOMER',code='LOW-LIMIT',name='Low limit',credit_limit=50)
    h=DOC.defaults(c,'SALE','INVOICE',other); h.update(branch=b['branch'],partner=other,vat_rate=0,precompte_rate=0)
    with pytest.raises(BusinessError):
        DOC.save_document(c,b['admin'],doc,'SALE','INVOICE',h,[{'ref':'LOC-70','qty':1,'unit_price':100,'rate':0}])

def test_edited_order_checks_full_credit_exposure(biz):
    b=biz; c=b['admin'].company
    b['customer'].credit_limit=100
    b['customer'].save()
    order=mk(b,'ORDER',price=100)
    h=DOC.defaults(c,'SALE','ORDER',b['customer'])
    h.update(branch=b['branch'],partner=b['customer'],vat_rate=0,precompte_rate=0)
    with pytest.raises(BusinessError):
        DOC.save_document(c,b['admin'],order,'SALE','ORDER',h,[{'ref':'LOC-70','qty':1,'unit_price':180,'rate':0}])
    order.refresh_from_db()
    assert order.total_ttc == 100

def test_credit_note_editor_offers_open_invoice_for_offset(biz,admin_client):
    from django.urls import reverse
    from conftest import H
    inv=mk(biz); cn=mk(biz,'CREDIT_NOTE',price=10)
    response=admin_client.get(reverse('biz-regl-vente-new'),{'doc':str(cn.pk)},**H)
    assert response.status_code == 200
    assert str(inv.pk) in response.content.decode()

@pytest.mark.parametrize('changes', [{'rate':'101'}, {'kind':'FIXED_PRICE','price':'-1'}, {'min':'NaN'}])
def test_invalid_price_ranges_are_rejected(biz,admin_client,changes):
    from django.urls import reverse
    from conftest import H
    data={'min':'1','max':'10','kind':'PERCENT','rate':'10','price':''}
    data.update(changes)
    response=admin_client.post(reverse('biz-articles-ranges',args=[biz['rental'].pk]),{k:[v] for k,v in data.items()},**H)
    assert response.status_code == 422
