"""One verified provider reference creates one durable financial effect."""
from types import SimpleNamespace
import pytest
from apps.treasury.models import Treasury,Operation
from apps.treasury.services import balance


@pytest.fixture
def money(seeded):
    from apps.iam.models import User
    from apps.treasury.models import MobileMoneyAccount
    user=User.objects.get(company=seeded,username='admin')
    treasury=Treasury.objects.create(company=seeded,branch=user.default_branch,code='QA-MOMO',label='QA MTN',kind='MOBILE_MONEY')
    account=MobileMoneyAccount.objects.create(company=seeded,treasury=treasury,label='QA Merchant',enabled=True,
                                             base_url='https://momoapi.momo.africa',target='mtncameroon')
    return seeded,user,treasury,account


def intent(money):
    from apps.treasury.momo import create_intent
    company,user,treasury,account=money
    return create_intent(company,user,account,5000,'237671234567','receipt-20261219-42')


def provider_status(obj,status='SUCCESSFUL',amount=5000):
    from apps.treasury.momo_provider import ProviderResult
    from decimal import Decimal
    return ProviderResult(status,Decimal(amount),'XAF',str(obj.provider_reference),'finance-'+str(obj.pk),'237671234567')


def test_replayed_create_keeps_original_reference_and_rejects_changed_amount(money):
    from apps.treasury.momo import create_intent
    from apps.core.errors import BusinessError
    obj=intent(money)
    assert intent(money).pk==obj.pk and balance(money[2])==0
    with pytest.raises(BusinessError):create_intent(money[0],money[1],money[3],6000,'237671234567','receipt-20261219-42')


def test_timeout_retains_pending_reference_without_posting(money):
    from apps.treasury.momo import submit
    from apps.treasury.momo_provider import ProviderUnavailable
    obj=intent(money);reference=obj.provider_reference
    def timeout(*args,**kw):raise ProviderUnavailable()
    submit(obj,money[1],provider=SimpleNamespace(start=timeout))
    obj.refresh_from_db()
    assert obj.state=='PENDING' and obj.provider_reference==reference and obj.operation_id is None
    assert balance(money[2])==0


def test_repeated_verified_success_posts_once(money):
    from apps.treasury.momo import reconcile
    obj=intent(money);provider=SimpleNamespace(status=lambda ref:provider_status(obj))
    reconcile(obj,provider=provider);reconcile(obj,provider=provider)
    obj.refresh_from_db()
    assert obj.state=='SUCCEEDED' and obj.operation_id
    assert balance(money[2])==5000
    assert Operation.objects.filter(source='MOBILE_MONEY',source_ref=str(obj.provider_reference)).count()==1


def test_mismatched_provider_amount_requires_review_without_credit(money):
    from apps.treasury.momo import reconcile
    obj=intent(money)
    reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj,amount=6000)))
    obj.refresh_from_db()
    assert obj.state=='REVIEW' and obj.operation_id is None and balance(money[2])==0


def test_provider_failure_has_no_financial_effect(money):
    from apps.treasury.momo import reconcile
    obj=intent(money)
    reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj,status='FAILED')))
    obj.refresh_from_db();assert obj.state=='FAILED' and balance(money[2])==0


def test_sandbox_cannot_credit_live_xaf_treasury(money):
    from apps.treasury.momo import create_intent
    from apps.core.errors import BusinessError
    account=money[3];account.target='sandbox';account.base_url='https://sandbox.momodeveloper.mtn.com';account.save()
    with pytest.raises(BusinessError):create_intent(money[0],money[1],account,5000,'237671234567','sandbox-in-live-ledger')
    assert balance(money[2])==0


def test_full_refund_is_linked_and_replayed_confirmation_cannot_double_debit(money):
    from apps.treasury.momo import reconcile,create_refund
    obj=intent(money)
    reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj)))
    obj.refresh_from_db();original_op=obj.operation_id
    refund=create_refund(obj,money[1],'Customer cancelled')
    assert create_refund(obj,money[1],'Customer cancelled').pk==refund.pk
    provider=SimpleNamespace(status=lambda ref:provider_status(refund))
    reconcile(refund,provider=provider);reconcile(refund,provider=provider)
    obj.refresh_from_db();refund.refresh_from_db()
    assert obj.state=='REVERSED' and refund.state=='SUCCEEDED'
    assert Operation.objects.get(pk=original_op).status=='VALIDATED'
    assert refund.operation.reversal_of_id==original_op and balance(money[2])==0


def test_other_company_cannot_request_a_collection(money):
    from apps.core.models import Company
    from apps.treasury.momo import create_intent
    from django.core.exceptions import PermissionDenied
    other=Company.objects.create(code='OTHER-MONEY')
    with pytest.raises(PermissionDenied):create_intent(other,money[1],money[3],5000,'237671234567','cross-company-money')


def test_audit_failure_cannot_leave_a_confirmed_credit(money):
    from apps.treasury.momo import reconcile
    from unittest.mock import patch
    obj=intent(money)
    with patch('apps.treasury.momo.emit',return_value=None):
        reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj)))
    obj.refresh_from_db()
    assert obj.state!='SUCCEEDED' and obj.operation_id is None and balance(money[2])==0


def test_verified_receipt_cannot_be_invalidated_as_a_manual_operation(money):
    from apps.treasury.momo import reconcile
    from apps.treasury.services import invalidate_operation
    from apps.core.errors import BusinessError
    obj=intent(money)
    reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj)))
    obj.refresh_from_db()
    with pytest.raises(BusinessError):invalidate_operation(obj.operation,money[1],'Manual bypass')
    assert balance(money[2])==5000


def test_old_module_snapshot_cannot_rewind_a_verified_receipt(money):
    from apps.treasury.momo import reconcile
    from apps.plateforme.services.backups import _dump_data,_restore_data
    from apps.core.errors import BusinessError
    obj=intent(money);payload,_=_dump_data('BOOKING',money[0])
    reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj)))
    try:_restore_data(money[0],'BOOKING',payload)
    except BusinessError:pass  # Safe rejection is preferable to silently rewinding money.
    obj.refresh_from_db()
    assert obj.state=='SUCCEEDED' and balance(money[2])==5000


def test_expired_worker_cannot_post_after_another_worker_takes_lease(money):
    import uuid
    from datetime import timedelta
    from django.utils import timezone
    from apps.treasury.models import MobileMoneyIntent
    from apps.treasury.momo import reconcile
    obj=intent(money)
    def taken_lease(reference):
        MobileMoneyIntent.objects.filter(pk=obj.pk).update(lease_token=uuid.uuid4(),lease_until=timezone.now()+timedelta(minutes=1))
        return provider_status(obj)
    reconcile(obj,provider=SimpleNamespace(status=taken_lease))
    obj.refresh_from_db();assert obj.operation_id is None and balance(money[2])==0


def test_forged_callback_can_only_request_verified_status_check(money,client):
    obj=intent(money)
    response=client.post('/api/mobile-money/mtn/'+str(obj.provider_reference)+'/',
        data='{"status":"SUCCESSFUL","amount":"5000"}',content_type='application/json')
    assert response.status_code==202
    obj.refresh_from_db();assert obj.state=='PENDING' and obj.operation_id is None and balance(money[2])==0


def test_mobile_money_page_exposes_pending_state_without_wallet_secrets(money,client):
    from conftest import PWD
    obj=intent(money)
    assert client.post('/connexion/',{'username':'admin','password':PWD}).status_code==302
    response=client.get('/transport/tresorerie/mobile-money/')
    assert response.status_code==200
    text=response.content.decode()
    assert str(obj.provider_reference) in text and '237671234567' not in text


def test_merchant_credentials_are_encrypted_masked_and_audited(money,client):
    from conftest import PWD
    from apps.core.crypto import decrypt
    from apps.audit.models import AuditEvent
    import json
    client.post('/connexion/',{'username':'admin','password':PWD})
    account=money[3]
    path='/transport/tresorerie/mobile-money/compte/'+str(account.pk)+'/'
    response=client.post(path,{'label':'Approved QA Merchant','treasury':str(money[2].pk),'base_url':'https://momoapi.momo.africa',
        'enabled':'on','collection_user_id':'qa-user','collection_credential_token':'private-credential-value',
        'collection_subscription_secret':'private-subscription-value'})
    assert response.status_code==302
    account.refresh_from_db()
    assert b'private-credential-value' not in bytes(account.credentials_enc)
    assert json.loads(decrypt(account.credentials_enc))['collection']['credential_token']=='private-credential-value'
    html=client.get(path).content.decode()
    assert 'private-credential-value' not in html and 'private-subscription-value' not in html
    audit=AuditEvent.objects.filter(object_id=str(account.pk)).first()
    assert 'private-credential-value' not in json.dumps(audit.params)


def test_readonly_role_sees_only_its_branch_and_cannot_initiate_money(money,client):
    from apps.iam.models import User,Profile,ProfileModule,ProfileFunction,ProfilePrivilege,PrivilegeCatalog
    from apps.core.models import Branch
    from conftest import PWD
    obj=intent(money);company=money[0]
    other=Branch.objects.filter(company=company).exclude(pk=money[2].branch_id).first()
    viewer=User.objects.create(company=company,username='momo-viewer',last_name='Viewer',default_branch=other)
    viewer.set_password(PWD);viewer.save();viewer.branches.add(other)
    profile=Profile.objects.create(company=company,name='MOMO VIEWER')
    privilege=PrivilegeCatalog.objects.get(function__module_code='BOOKING',function__code='mobilemoney',code='read')
    ProfileModule.objects.create(profile=profile,module_code='BOOKING')
    ProfileFunction.objects.create(profile=profile,function=privilege.function)
    ProfilePrivilege.objects.create(profile=profile,privilege=privilege);viewer.profiles.add(profile)
    assert client.post('/connexion/',{'username':'momo-viewer','password':PWD}).status_code==302
    response=client.get('/transport/tresorerie/mobile-money/')
    assert response.status_code==200 and str(obj.provider_reference) not in response.content.decode()
    response=client.post('/transport/tresorerie/mobile-money/',{'action':'retry','intent':str(obj.pk)})
    assert response.status_code==404
    assert balance(money[2])==0


def test_monitoring_flags_old_pending_and_reviewed_payments(money):
    from datetime import timedelta
    from django.utils import timezone
    from apps.treasury.models import MobileMoneyIntent
    from apps.plateforme.services.recovery import recovery_status
    obj=intent(money)
    MobileMoneyIntent.objects.filter(pk=obj.pk).update(created_at=timezone.now()-timedelta(minutes=10))
    report=recovery_status(money[0])
    assert any(issue['code']=='unresolved_payments' for issue in report['issues'])


def test_confirmed_provider_refund_remains_recorded_after_funds_were_spent(money):
    from apps.treasury.momo import reconcile,create_refund
    from apps.treasury.services import make_operation
    obj=intent(money);reconcile(obj,provider=SimpleNamespace(status=lambda ref:provider_status(obj)))
    make_operation(money[0],kind='EXPENSE',group='BRANCH',treasury=money[2],amount=5000,label='Funds already used',user=money[1])
    obj.refresh_from_db();refund=create_refund(obj,money[1],'Confirmed external refund')
    reconcile(refund,provider=SimpleNamespace(status=lambda ref:provider_status(refund)))
    refund.refresh_from_db()
    assert refund.state=='SUCCEEDED' and balance(money[2])==-5000


def test_wallet_phone_is_not_copied_in_plaintext_to_request_audit(money,client):
    from conftest import PWD
    from apps.audit.models import AuditEvent
    import json
    client.post('/connexion/',{'username':'admin','password':PWD})
    response=client.post('/transport/tresorerie/mobile-money/',{'action':'create','account':str(money[3].pk),
        'amount':'5000','payer':'237671234567','request_key':'private-wallet-20261219'})
    assert response.status_code in (200,302)
    event=AuditEvent.objects.filter(action='mobilemoney',function='create').first()
    assert event is not None and '237671234567' not in json.dumps(event.params)
