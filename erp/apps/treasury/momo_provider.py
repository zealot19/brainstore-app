"""MTN MoMo HTTP boundary. A transport acknowledgement never confirms money.

Contracts/source links and onboarding limits: docs/mobile-money-provider-contracts.md.
No credentials, access tokens, raw responses or customer PINs are logged here.
"""
import base64
import json
import socket
import time
import uuid
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class ProviderUnavailable(Exception):
    def __init__(self):super().__init__('Provider temporarily unavailable; verify the same reference.')


class ProviderConfigurationError(Exception):
    def __init__(self):super().__init__('Provider configuration requires review.')


class ProviderProtocolError(Exception):
    def __init__(self):super().__init__('Provider response could not be verified.')


@dataclass(frozen=True)
class ProviderResult:
    status:str
    amount:Decimal|None=None
    currency:str=''
    external_id:str=''
    financial_id:str=''
    payer:str=''


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None


def json_request(method,url,headers,body,timeout=10):
    data=None if body is None else json.dumps(body).encode()
    request=Request(url,data=data,headers=headers,method=method)
    try:
        with build_opener(_NoRedirect()).open(request,timeout=timeout) as response:
            payload=response.read(65537)
            if len(payload)>65536:raise ProviderProtocolError()
            try:decoded=json.loads(payload) if payload else {}
            except (ValueError,UnicodeError):raise ProviderProtocolError() from None
            if not isinstance(decoded,dict):raise ProviderProtocolError()
            return response.status,decoded
    except HTTPError as error:
        # Error bodies can contain tokens, PII or HTML. Never store them.
        return error.code,{}
    except (URLError,TimeoutError,socket.timeout,OSError):
        raise ProviderUnavailable() from None


class MTNProvider:
    HOSTS={'https://sandbox.momodeveloper.mtn.com','https://momoapi.momo.africa','https://proxy.momoapi.mtn.com'}

    def __init__(self,config,transport=None):
        self.config=dict(config)
        self.base=self.config.get('base_url','').rstrip('/')
        self.product=self.config.get('product','collection')
        self.target=self.config.get('target','')
        if (self.base not in self.HOSTS or self.product not in {'collection','disbursement'}
                or self.target not in {'sandbox','mtncameroon'}
                or ('sandbox' in self.base)!=(self.target=='sandbox')
                or any(not isinstance(self.config.get(k),str) or not self.config[k] for k in ('user_id','credential_token','subscription_key'))):
            raise ProviderConfigurationError()
        self.transport=transport or json_request
        self._token='';self._expires=0

    def _call(self,method,path,headers,body):
        try:return self.transport(method,self.base+path,headers,body,timeout=10)
        except (TimeoutError,OSError):raise ProviderUnavailable() from None

    def _headers(self):
        headers={'Ocp-Apim-Subscription-Key':self.config['subscription_key'],
                 'X-Target-Environment':self.target,'Content-Type':'application/json'}
        if not self._token or time.monotonic()>=self._expires:
            basic=base64.b64encode((self.config['user_id']+':'+self.config['credential_token']).encode()).decode()
            path='/'+self.product+'/token'+('' if self.base=='https://momoapi.momo.africa' else '/')
            code,data=self._call('POST',path,dict(headers,Authorization='Basic '+basic),None)
            if code!=200:raise ProviderUnavailable()
            token=data.get('access_token')
            if not isinstance(token,str) or not token:raise ProviderProtocolError()
            try:lifetime=max(0,min(int(data.get('expires_in',0)),86400)-60)
            except (TypeError,ValueError):raise ProviderProtocolError() from None
            self._token=token;self._expires=time.monotonic()+lifetime
        return dict(headers,Authorization='Bearer '+self._token)

    @staticmethod
    def _reference(reference):
        try:
            parsed=uuid.UUID(str(reference))
            if parsed.version!=4:raise ValueError
            return str(parsed)
        except (ValueError,TypeError,AttributeError):raise ProviderConfigurationError() from None

    def start(self,reference,amount,currency,external_id,payer='',original_reference=None):
        reference=self._reference(reference)
        if (isinstance(amount,bool) or not isinstance(amount,int) or amount<=0
                or currency!=('EUR' if self.target=='sandbox' else 'XAF')
                or not isinstance(external_id,str) or not 1<=len(external_id)<=60):
            raise ProviderConfigurationError()
        body={'amount':str(amount),'currency':currency,'externalId':external_id,
              'payerMessage':'Brainstore payment','payeeNote':external_id}
        if self.product=='collection':
            if original_reference or not isinstance(payer,str) or not payer.isdigit() or not 9<=len(payer)<=15:
                raise ProviderConfigurationError()
            body['payer']={'partyIdType':'MSISDN','partyId':payer};operation='requesttopay'
        else:
            body['referenceIdToRefund']=self._reference(original_reference);operation='refund'
        headers=self._headers();headers['X-Reference-Id']=reference
        code,_=self._call('POST',f'/{self.product}/v1_0/{operation}',headers,body)
        if code in (202,409):return ProviderResult('PENDING')
        # Even an HTTP error must not overwrite a prior successful request.
        raise ProviderUnavailable()

    def status(self,reference):
        operation='requesttopay' if self.product=='collection' else 'refund'
        code,data=self._call('GET',f'/{self.product}/v1_0/{operation}/{self._reference(reference)}',self._headers(),None)
        if code!=200:raise ProviderUnavailable()
        status=data.get('status')
        if status not in {'PENDING','SUCCESSFUL','FAILED'}:raise ProviderProtocolError()
        amount=None
        if 'amount' in data:
            try:
                amount=Decimal(str(data['amount']))
                if not amount.is_finite() or amount<=0:raise InvalidOperation
            except (InvalidOperation,ValueError,TypeError):raise ProviderProtocolError() from None
        payer=data.get('payer') or {}
        return ProviderResult(status,amount,data.get('currency',''),data.get('externalId',''),
                              str(data.get('financialTransactionId') or ''),payer.get('partyId','') if isinstance(payer,dict) else '')
