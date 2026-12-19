"""Provider contract tests; all network responses come from a controlled boundary."""
import uuid
import pytest


def config(product='collection'):
    return {'base_url':'https://momoapi.momo.africa','target':'mtncameroon','user_id':'merchant-user',
            'credential_token':'test-credential','subscription_key':'test-subscription','product':product}


def test_mtn_accepted_collection_is_pending_and_uses_stable_reference():
    from apps.treasury.momo_provider import MTNProvider
    requests=[]
    def transport(method,url,headers,body,timeout):
        requests.append((method,url,headers,body))
        return (200,{'access_token':'test-access','expires_in':3600}) if url.endswith('/token') else (202,{})
    reference=str(uuid.uuid4())
    result=MTNProvider(config(),transport=transport).start(reference,5000,'XAF','order-42','237670000000')
    assert result.status=='PENDING'
    assert requests[0][1]=='https://momoapi.momo.africa/collection/token'
    method,url,headers,body=requests[1]
    assert method=='POST' and url.endswith('/collection/v1_0/requesttopay')
    assert headers['X-Reference-Id']==reference and headers['X-Target-Environment']=='mtncameroon'
    assert body=={'amount':'5000','currency':'XAF','externalId':'order-42',
                  'payer':{'partyIdType':'MSISDN','partyId':'237670000000'},
                  'payerMessage':'Brainstore payment','payeeNote':'order-42'}


def test_mtn_status_returns_verified_identity_and_amount():
    from apps.treasury.momo_provider import MTNProvider
    def transport(method,url,headers,body,timeout):
        if url.endswith('/token'):return 200,{'access_token':'test-access','expires_in':3600}
        assert method=='GET' and body is None
        return 200,{'status':'SUCCESSFUL','amount':'5000.00','currency':'XAF','externalId':'order-42',
                    'financialTransactionId':'mtn-finance-17','payer':{'partyIdType':'MSISDN','partyId':'237670000000'}}
    result=MTNProvider(config(),transport=transport).status(str(uuid.uuid4()))
    assert result.status=='SUCCESSFUL' and result.amount==5000 and result.currency=='XAF'
    assert result.external_id=='order-42' and result.financial_id=='mtn-finance-17'
    assert result.payer=='237670000000'


def test_timeout_cannot_become_a_provider_failure():
    from apps.treasury.momo_provider import MTNProvider,ProviderUnavailable
    def transport(*args,**kw):raise TimeoutError('request timed out with sensitive detail')
    with pytest.raises(ProviderUnavailable) as error:
        MTNProvider(config(),transport=transport).status(str(uuid.uuid4()))
    assert 'sensitive' not in str(error.value)


def test_duplicate_reference_requires_status_lookup_not_another_reference():
    from apps.treasury.momo_provider import MTNProvider
    def transport(method,url,headers,body,timeout):
        return (200,{'access_token':'test-access','expires_in':3600}) if url.endswith('/token') else (409,{})
    result=MTNProvider(config(),transport=transport).start(str(uuid.uuid4()),5000,'XAF','order-42','237670000000')
    assert result.status=='PENDING'


@pytest.mark.parametrize('url',['http://momoapi.momo.africa','https://evil.test','https://momoapi.momo.africa@evil.test'])
def test_provider_configuration_cannot_send_credentials_to_arbitrary_host(url):
    from apps.treasury.momo_provider import MTNProvider,ProviderConfigurationError
    values=config();values['base_url']=url
    with pytest.raises(ProviderConfigurationError):MTNProvider(values)


def test_sandbox_currency_is_not_silently_treated_as_xaf():
    from apps.treasury.momo_provider import MTNProvider,ProviderConfigurationError
    values=config();values.update(base_url='https://sandbox.momodeveloper.mtn.com',target='sandbox')
    with pytest.raises(ProviderConfigurationError):
        MTNProvider(values).start(str(uuid.uuid4()),5000,'XAF','order-42','237670000000')


def test_refund_uses_separate_disbursement_product_and_original_reference():
    from apps.treasury.momo_provider import MTNProvider
    requests=[]
    def transport(method,url,headers,body,timeout):
        requests.append((method,url,body))
        return (200,{'access_token':'test-access','expires_in':3600}) if url.endswith('/token') else (202,{})
    original=str(uuid.uuid4());refund=str(uuid.uuid4())
    result=MTNProvider(config('disbursement'),transport=transport).start(refund,5000,'XAF','refund-42',original_reference=original)
    assert result.status=='PENDING'
    assert requests[-1][1].endswith('/disbursement/v1_0/refund')
    assert requests[-1][2]['referenceIdToRefund']==original
