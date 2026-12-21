"""Durable, master-owned MTN receipts/refunds. No callback can confirm money."""
import hashlib
import json
import re
import uuid
from datetime import timedelta

from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.db.models import Q
from django.utils import timezone

from apps.audit.services import emit
from apps.core.crypto import encrypt,decrypt
from apps.core.errors import BusinessError
from apps.treasury.models import MobileMoneyAccount,MobileMoneyIntent,Operation
from apps.treasury.momo_provider import MTNProvider,ProviderConfigurationError,ProviderProtocolError,ProviderUnavailable


def _authorize(company,user,account,privilege):
    from apps.transport.scope import all_branches
    from apps.treasury.services import is_manager
    if (getattr(settings,'NODE_ROLE','master')!='master' or not user.is_active or user.company_id!=company.pk
            or account.company_id!=company.pk or account.treasury.company_id!=company.pk
            or not user.has_priv('BOOKING.mobilemoney.'+privilege)
            or not is_manager(user,account.treasury)
            or (not all_branches(user) and not user.branches.filter(pk=account.treasury.branch_id).exists())):
        raise PermissionDenied
    if (not account.enabled or account.provider!='MTN' or not account.treasury.active
            or account.treasury.kind!='MOBILE_MONEY' or account.treasury.currency!='XAF'
            or account.target!='mtncameroon'):
        raise BusinessError('MOMO_CONFIGURATION')


def _audit(intent,verb,user=None,**params):
    event=emit('BOOKING','mobilemoney',verb,obj=intent,company=intent.company,user=user,
               label='Mobile Money · '+str(intent.provider_reference),force=True,
               params={'reference':str(intent.provider_reference),**params})
    if event is None:raise BusinessError('MOMO_AUDIT')


@transaction.atomic
def create_intent(company,user,account,amount,payer,request_key):
    _authorize(company,user,account,'validate')
    if (isinstance(amount,bool) or not isinstance(amount,int) or amount<=0
            or not isinstance(payer,str) or not re.fullmatch(r'2376[0-9]{8}',payer)
            or not isinstance(request_key,str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,64}',request_key)):
        raise BusinessError('MOMO_INPUT')
    # Serialize creates on the account; the unique request key is the final guard.
    MobileMoneyAccount.objects.select_for_update().get(pk=account.pk)
    signature=hashlib.sha256(json.dumps([str(user.pk),str(account.pk),amount,payer]).encode()).hexdigest()
    existing=MobileMoneyIntent.objects.filter(company=company,request_key=request_key).first()
    if existing:
        if existing.request_hash!=signature:raise BusinessError('MOMO_REPLAY')
        return existing
    try:
        with transaction.atomic():
            obj=MobileMoneyIntent.objects.create(company=company,account=account,amount=amount,payer_enc=encrypt(payer),
                payer_hint=payer[-4:],request_key=request_key,request_hash=signature,created_by=user)
    except IntegrityError:
        obj=MobileMoneyIntent.objects.get(company=company,request_key=request_key)
        if obj.request_hash!=signature:raise BusinessError('MOMO_REPLAY')
        return obj
    _audit(obj,'create',user,amount=amount,currency='XAF')
    return obj


@transaction.atomic
def create_refund(original,user,reason):
    original=MobileMoneyIntent.objects.select_for_update().select_related('account__treasury','company').get(pk=original.pk)
    _authorize(original.company,user,original.account,'refund')
    reason=(reason or '').strip()
    if not reason or len(reason)>500:raise BusinessError('MOMO_INPUT')
    existing=MobileMoneyIntent.objects.filter(refund_of=original).first()
    if existing:
        if existing.reason!=reason:raise BusinessError('MOMO_REPLAY')
        return existing
    if original.kind!='COLLECT' or original.state!='SUCCEEDED' or not original.operation_id:
        raise BusinessError('STATUS_INCOMPATIBLE')
    obj=MobileMoneyIntent.objects.create(company=original.company,account=original.account,amount=original.amount,
        currency=original.currency,payer_enc=original.payer_enc,payer_hint=original.payer_hint,kind='REFUND',
        refund_of=original,reason=reason,created_by=user,request_key='refund-'+str(original.pk),request_hash='')
    _audit(obj,'refund',user,original_reference=str(original.provider_reference),reason=reason)
    return obj


def provider_for(intent):
    try:
        credentials=json.loads(decrypt(intent.account.credentials_enc))
        product='disbursement' if intent.kind=='REFUND' else 'collection'
        values=credentials[product]
        return MTNProvider({**values,'base_url':intent.account.base_url,'target':intent.account.target,'product':product})
    except (TypeError,ValueError,KeyError):raise ProviderConfigurationError() from None


def _claim(intent):
    if getattr(settings,'NODE_ROLE','master')!='master':raise PermissionDenied
    now=timezone.now();token=uuid.uuid4()
    changed=MobileMoneyIntent.objects.filter(pk=intent.pk,state__in=['PENDING','REVIEW']).filter(
        Q(lease_until__isnull=True)|Q(lease_until__lte=now)).update(lease_token=token,lease_until=now+timedelta(seconds=60))
    if not changed:return None
    return token


def _release(intent,token,error=''):
    MobileMoneyIntent.objects.filter(pk=intent.pk,lease_token=token,lease_until__gt=timezone.now()).update(
        lease_token=None,lease_until=None,last_error=error,checked_at=timezone.now(),next_check_at=timezone.now()+timedelta(minutes=1))


def submit(intent,user,provider=None):
    intent=MobileMoneyIntent.objects.select_related('account__treasury','company','refund_of').get(pk=intent.pk)
    _authorize(intent.company,user,intent.account,'refund' if intent.kind=='REFUND' else 'validate')
    token=_claim(intent)
    if token is None:return intent
    # Commit stable reference/submission intent before any network request.
    MobileMoneyIntent.objects.filter(pk=intent.pk,lease_token=token).update(submitted_at=timezone.now())
    try:
        provider=provider or provider_for(intent)
        provider.start(str(intent.provider_reference),intent.amount,intent.currency,str(intent.provider_reference),
                       decrypt(intent.payer_enc),original_reference=str(intent.refund_of.provider_reference) if intent.refund_of_id else None)
    except (ProviderUnavailable,ProviderProtocolError,ProviderConfigurationError):
        _release(intent,token,'SUBMISSION_UNCERTAIN')
    else:_release(intent,token)
    intent.refresh_from_db();return intent


def reconcile(intent,provider=None):
    intent=MobileMoneyIntent.objects.select_related('account__treasury','company','created_by','refund_of__operation').get(pk=intent.pk)
    token=_claim(intent)
    if token is None:return intent
    try:
        provider=provider or provider_for(intent)
        result=provider.status(str(intent.provider_reference))
    except (ProviderUnavailable,ProviderProtocolError,ProviderConfigurationError):
        _release(intent,token,'STATUS_UNVERIFIED');intent.refresh_from_db();return intent
    try:
        with transaction.atomic():
            # Conditional write fences expired workers and serializes SQLite writers.
            if not MobileMoneyIntent.objects.filter(pk=intent.pk,lease_token=token,lease_until__gt=timezone.now()).update(checked_at=timezone.now()):
                return intent
            intent.refresh_from_db()
            intent.provider_status=result.status
            if result.status=='SUCCESSFUL':
                valid=(result.amount==intent.amount and result.currency==intent.currency
                       and result.external_id==str(intent.provider_reference)
                       and isinstance(result.financial_id,str) and 1<=len(result.financial_id)<=120
                       and (intent.kind=='REFUND' or result.payer==decrypt(intent.payer_enc))
                       and intent.account.target=='mtncameroon' and intent.currency=='XAF')
                if not valid:intent.state='REVIEW';intent.last_error='IDENTITY_MISMATCH'
                else:
                    from apps.treasury.services import lock_treasuries,_op_number
                    lock_treasuries(intent.company,intent.account.treasury)
                    kind='EXPENSE' if intent.kind=='REFUND' else 'RECEIPT'
                    # This records an already-confirmed external effect. A local balance
                    # limit cannot undo money the provider has actually refunded.
                    operation=Operation.objects.create(company=intent.company,kind=kind,group='BRANCH',
                        treasury=intent.account.treasury,amount=intent.amount,
                        number=_op_number(intent.company,'EXP' if kind=='EXPENSE' else 'REC'),
                        label='MTN MoMo · '+str(intent.provider_reference),created_by=intent.created_by,
                        validated_by=intent.created_by,validated_at=timezone.now(),status='VALIDATED',
                        source='MOBILE_MONEY',source_ref=str(intent.provider_reference),detail=intent.reason)
                    if intent.kind=='REFUND':
                        operation.reversal_of=intent.refund_of.operation;operation.save(update_fields=['reversal_of'])
                        MobileMoneyIntent.objects.filter(pk=intent.refund_of_id,state='SUCCEEDED').update(state='REVERSED')
                    intent.operation=operation;intent.financial_id=result.financial_id;intent.state='SUCCEEDED';intent.last_error=''
                    _audit(intent,'validate',intent.created_by,provider_financial_id=result.financial_id,amount=intent.amount,confirmation_source='authenticated_provider_query')
            elif result.status=='FAILED':
                intent.state='FAILED';intent.last_error='';_audit(intent,'reject',intent.created_by)
            else:intent.last_error=''
            intent.lease_token=None;intent.lease_until=None;intent.next_check_at=timezone.now()+timedelta(minutes=1)
            intent.save()
    except (BusinessError,IntegrityError):
        # Provider success can outlive local posting failure: preserve uncertainty and retry safely.
        MobileMoneyIntent.objects.filter(pk=intent.pk,lease_token=token).update(state='REVIEW')
        _release(intent,token,'POSTING_FAILED')
    intent.refresh_from_db();return intent
