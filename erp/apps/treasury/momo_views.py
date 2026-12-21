"""Company/branch-scoped merchant receipt console and non-authoritative callback."""
import json
import uuid
from django import forms
from django.conf import settings
from django.core.cache import cache
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.http import HttpResponse
from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods

from apps.core.crypto import encrypt,decrypt
from apps.core.errors import BusinessError
from apps.iam.decorators import require_priv
from apps.transport.scope import all_branches
from apps.treasury.models import MobileMoneyAccount,MobileMoneyIntent,Treasury
from apps.treasury import momo
from apps.ui.crud import done,fail,uid


def visible_accounts(request):
    qs=MobileMoneyAccount.objects.filter(company=request.company).select_related('treasury')
    if not all_branches(request.user):qs=qs.filter(treasury__branch__in=request.user.branches.all())
    return qs


class CollectionForm(forms.Form):
    account=forms.ModelChoiceField(label='Compte marchand',queryset=MobileMoneyAccount.objects.none())
    amount=forms.IntegerField(label='Montant XAF',min_value=1)
    payer=forms.RegexField(label='Téléphone du payeur',regex=r'^2376[0-9]{8}$',help_text='Ex. 237670000000. Ne saisissez jamais le code PIN du portefeuille.')
    request_key=forms.RegexField(regex=r'^[A-Za-z0-9_-]{8,64}$',widget=forms.HiddenInput)
    def __init__(self,*args,accounts,**kw):
        super().__init__(*args,**kw);self.fields['account'].queryset=accounts.filter(enabled=True,treasury__active=True)
        for field in self.fields.values():field.widget.attrs['class']='in'


@require_priv('BOOKING.mobilemoney.read')
def dashboard(request):
    if getattr(settings,'NODE_ROLE','master')!='master':raise PermissionDenied
    accounts=visible_accounts(request)
    form=CollectionForm(request.POST if request.method=='POST' else None,accounts=accounts,
                        initial={'request_key':uuid.uuid4().hex})
    if request.method=='POST':
        try:
            action=request.POST.get('action')
            if action=='create' and form.is_valid():
                data=form.cleaned_data
                intent=momo.create_intent(request.company,request.user,data['account'],data['amount'],data['payer'],data['request_key'])
                momo.submit(intent,request.user)
                return done(request,reverse('treasury:mobile_money'),'Demande enregistrée. Vérifiez le résultat avant de délivrer un reçu.','check')
            elif action in {'retry','check','refund'}:
                intent=get_object_or_404(MobileMoneyIntent.objects.filter(company=request.company,account__in=accounts),pk=uid(request.POST.get('intent')))
                if action=='check':
                    if not request.user.has_priv('BOOKING.mobilemoney.validate'):raise PermissionDenied
                    MobileMoneyIntent.objects.filter(pk=intent.pk,state__in=['PENDING','REVIEW']).update(next_check_at=timezone.now())
                elif action=='retry':momo.submit(intent,request.user)
                else:
                    # Refuse initiating an unconfigured refund product.
                    values=json.loads(decrypt(intent.account.credentials_enc) or '{}')
                    if not values.get('disbursement'):raise BusinessError('MOMO_CONFIGURATION')
                    refund=momo.create_refund(intent,request.user,request.POST.get('reason',''))
                    momo.submit(refund,request.user)
                return done(request,reverse('treasury:mobile_money'),'Vérification demandée. La confirmation du prestataire reste nécessaire.','check')
        except BusinessError as error:return fail(request,error.message,reverse('treasury:mobile_money'))
    intents=MobileMoneyIntent.objects.filter(company=request.company,account__in=accounts).select_related('account__treasury','operation','refund_of').order_by('-created_at')[:100]
    return render(request,'treasury/mobile_money.html',{'form':form,'intents':intents,'accounts':accounts,
        'can_collect':request.user.has_priv('BOOKING.mobilemoney.validate'),
        'can_refund':request.user.has_priv('BOOKING.mobilemoney.refund'),
        'can_configure':request.user.has_priv('ADMIN.parametrage.edit')})


class MerchantForm(forms.Form):
    label=forms.CharField(label='Désignation',max_length=120)
    treasury=forms.ModelChoiceField(label='Trésorerie Mobile Money',queryset=Treasury.objects.none())
    base_url=forms.ChoiceField(label='Plateforme MTN',choices=[('https://momoapi.momo.africa','MTN · plateforme actuelle'),('https://proxy.momoapi.mtn.com','MTN · plateforme historique approuvée')])
    enabled=forms.BooleanField(label='Activer les demandes réelles',required=False)
    def __init__(self,*args,company,account=None,**kw):
        super().__init__(*args,**kw);self.account=account
        self.fields['treasury'].queryset=Treasury.objects.filter(company=company,kind='MOBILE_MONEY',currency='XAF',active=True)
        for product,label in [('collection','Encaissement'),('disbursement','Remboursement')]:
            for suffix,title in [('user_id','Identifiant marchand'),('credential_token','Jeton confidentiel'),('subscription_secret','Clé de souscription')]:
                self.fields[product+'_'+suffix]=forms.CharField(label=label+' · '+title,max_length=500,required=False,widget=forms.PasswordInput if suffix!='user_id' else forms.TextInput)
        for field in self.fields.values():field.widget.attrs['class']='in'
    def clean(self):
        data=super().clean()
        try:credentials=json.loads(decrypt(self.account.credentials_enc)) if self.account and self.account.credentials_enc else {}
        except ValueError:raise forms.ValidationError('Les identifiants marchands doivent être reconfigurés.')
        for product in ['collection','disbursement']:
            values=dict(credentials.get(product,{}) or {})
            for form_key,key in [('user_id','user_id'),('credential_token','credential_token'),('subscription_secret','subscription_key')]:
                value=data.get(product+'_'+form_key)
                if value:values[key]=value.strip()
            if values:
                if not all(values.get(key) for key in ['user_id','credential_token','subscription_key']):
                    raise forms.ValidationError('Complétez les trois identifiants du produit marchand.')
                credentials[product]=values
        if data.get('enabled') and not credentials.get('collection'):
            raise forms.ValidationError('Configurez les identifiants d’encaissement avant activation.')
        treasury=data.get('treasury')
        if treasury and MobileMoneyAccount.objects.filter(treasury=treasury).exclude(pk=getattr(self.account,'pk',None)).exists():
            raise forms.ValidationError('Cette trésorerie possède déjà un compte marchand.')
        if self.account and self.account.intents.exists() and treasury and treasury.pk!=self.account.treasury_id:
            raise forms.ValidationError('Un compte avec des demandes conserve sa trésorerie d’origine.')
        data['credentials']=credentials;return data


@require_priv('ADMIN.parametrage.edit')
def configure(request,pk=None):
    if getattr(settings,'NODE_ROLE','master')!='master':raise PermissionDenied
    account=get_object_or_404(MobileMoneyAccount,company=request.company,pk=pk) if pk else None
    form=MerchantForm(request.POST if request.method=='POST' else None,company=request.company,account=account,
        initial={key:getattr(account,key) for key in ['label','treasury','base_url','enabled']} if account else None)
    if request.method=='POST' and form.is_valid():
        with transaction.atomic():
            data=form.cleaned_data
            account=account or MobileMoneyAccount(company=request.company,created_by=request.user)
            for key in ['label','treasury','base_url','enabled']:setattr(account,key,data[key])
            account.credentials_enc=encrypt(json.dumps(data['credentials']));account.target='mtncameroon';account.save()
            event=momo.emit('ADMIN','parametrage','edit',obj=account,company=request.company,user=request.user,label='Configuration marchand MTN')
            if event is None:raise BusinessError('MOMO_AUDIT')
        return redirect('treasury:mobile_money')
    return render(request,'treasury/mobile_money_account.html',{'form':form,'account':account})


@csrf_exempt
@require_http_methods(['POST','PUT'])
def callback(request,reference):
    # The body is deliberately ignored: it cannot establish authenticity or move money.
    key='momo-callback:'+str(reference)
    qs=MobileMoneyIntent.objects.filter(provider_reference=reference,state__in=['PENDING','REVIEW'])
    if qs.exists() and cache.add(key,True,timeout=30):qs.update(next_check_at=timezone.now())
    return HttpResponse(status=202)
