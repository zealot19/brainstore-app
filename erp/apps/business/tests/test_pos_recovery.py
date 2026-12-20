"""A retry after an interrupted checkout must recover its first effect."""
import pytest
from decimal import Decimal
from apps.business import subscriptions as SUB
from apps.business.models import Document,Settlement,PosSession
from apps.core.errors import BusinessError
from apps.treasury.services import balance
from tests_support.business import setup_business
from conftest import H

@pytest.fixture
def shop(seeded):return setup_business(seeded)


def test_checkout_retry_returns_original_and_changes_cash_stock_once(shop):
    b=shop;c=b['admin'].company
    before=balance(b['desk'])
    args=(c,b['admin'],b['desk'],b['customer'],[('FH-YUT',Decimal(1))],'CASH')
    first,change=SUB.pos_sale(*args,received=20000,request_key='checkout-test-0001')
    again,same_change=SUB.pos_sale(*args,received=20000,request_key='checkout-test-0001')
    assert first.pk==again.pk and change==same_change
    assert Document.objects.filter(pos_session__isnull=False).count()==1
    assert Settlement.objects.count()==1 and balance(b['desk'])==before+first.total_ttc
    assert PosSession.objects.get(treasury=b['desk']).sales_count==1
    with pytest.raises(BusinessError):
        SUB.pos_sale(c,b['admin'],b['desk'],b['customer'],[('FH-YUT',Decimal(2))],'CASH',request_key='checkout-test-0001')


def test_checkout_rejects_foreign_desk_or_partner(shop):
    from apps.core.models import Company
    from apps.treasury.models import Treasury
    b=shop;c=b['admin'].company;foreign=Company.objects.create(code='POS-FOREIGN')
    desk=Treasury.objects.create(company=foreign,code='FOREIGN',kind='CASH',label='Foreign')
    with pytest.raises(BusinessError):SUB.pos_sale(c,b['admin'],desk,b['customer'],[('FH-YUT',1)],'CASH')


def test_draft_resume_checkout_status_and_explicit_new_sale(shop,admin_client):
    from apps.core.models import Draft
    b=shop;client=admin_client;url='/commerce/point-de-vente/brouillon/'
    draft={'desk':str(b['desk'].pk),'customer':str(b['customer'].pk),'mode':'CASH','ref':['FH-YUT'],'qty':['1'],'received':'20000','_request_key':'draft-checkout-0001'}
    assert client.post(url,draft,**H).status_code==200
    assert Draft.objects.get(screen='business.pos').data['ref']==['FH-YUT']
    response=client.get('/commerce/point-de-vente/?caisse='+str(b['desk'].pk))
    assert response.status_code==200 and b'draft-checkout-0001' in response.content
    assert client.post('/commerce/point-de-vente/vendre/',draft,**H).status_code==200
    assert client.post('/commerce/point-de-vente/vendre/',draft,**H).status_code==200
    result=client.get(url,{'desk':str(b['desk'].pk),'key':draft['_request_key']},**H)
    assert result.status_code==200 and result.json()['completed']
    assert Document.objects.filter(pos_session__isnull=False).count()==1
    assert client.post(url,dict(draft,qty=['2']),**H).status_code==409
    assert client.post(url,{'desk':str(b['desk'].pk),'action':'new'},**H).status_code==200
    assert Draft.objects.get(screen='business.pos').data['_request_key']!=draft['_request_key']


def test_checkout_audit_failure_rolls_back_sale_cash_and_receipt(shop,monkeypatch):
    from apps.business.models import PosCheckout
    b=shop;c=b['admin'].company;before=balance(b['desk'])
    monkeypatch.setattr(SUB,'biz_emit',lambda *args,**kwargs:None)
    with pytest.raises(BusinessError):SUB.pos_sale(c,b['admin'],b['desk'],b['customer'],[('FH-YUT',1)],'CASH',request_key='audit-fail-pos-01')
    assert not PosCheckout.objects.exists() and not Document.objects.filter(pos_session__isnull=False).exists()
    assert balance(b['desk'])==before


def test_other_cashier_cannot_query_or_overwrite_checkout(shop,admin_client):
    from apps.core.models import Draft
    from apps.iam.models import User
    from conftest import login,PWD
    b=shop;c=b['admin'].company
    SUB.pos_sale(c,b['admin'],b['desk'],b['customer'],[('FH-YUT',1)],'CASH',request_key='cashier-private-01')
    other=User.objects.create(company=c,username='other-cashier',last_name='Other',is_superuser=True)
    other.set_password(PWD);other.save()
    admin_client.post("/deconnexion/")
    login(admin_client,other.username)
    response=admin_client.get('/commerce/point-de-vente/brouillon/',{'desk':str(b['desk'].pk),'key':'cashier-private-01'})
    assert response.status_code==200 and not response.json()['completed']
    assert admin_client.post('/commerce/point-de-vente/brouillon/',{'desk':str(b['desk'].pk),'_request_key':'cashier-private-01','ref':['FH-YUT'],'qty':['1']},**H).status_code==409


def test_checkout_identity_cannot_be_replayed_by_live_module_restore(shop):
    from apps.plateforme.services.backups import module_models
    assert 'business.poscheckout' not in {model._meta.label_lower for model in module_models('BUSINESS')}
