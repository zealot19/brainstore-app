import pytest
from django.template import Context, Template
from django.test import RequestFactory
from apps.documents.models import DocumentTemplate
from apps.iam.models import User
from apps.core.models import Company


def request_for(company):
    r=RequestFactory().get('/');r.company=company;r.user=User.objects.get(username='admin');r.branch=r.user.default_branch
    return r


def test_ticket_layout_exposes_properties_and_controls_entire_page(seeded):
    from tests_support.booking import setup_booking
    from apps.documents.layouts import render_layout,LAYOUTS
    bk=setup_booking(seeded)
    from apps.ticketing.services import sell
    t,_=sell(user=bk['admin'],trip=bk['trip'],seat=1,to_station=bk['stations']['YDE'],trip_type='ONE_WAY',passenger={'name':'CLIENT HTML'},payment_mode='CASH',treasury=bk['desk'],amount_received=6000)
    spec=LAYOUTS['ticket']
    DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='HTML',source='<style>.name{font-weight:bold}</style><div class="name">{{ ticket.passenger_name }}</div><p>Siège {{ ticket.seat_number }}</p>')
    html=render_layout(request_for(seeded),'ticket',{'t':t},'<p>DEFAULT SECRET</p>')
    assert 'CLIENT HTML' in html and 'Siège 1' in html
    assert 'DEFAULT SECRET' not in html
    assert '.name{font-weight:bold}' in html
    assert '<header class="print-head">' not in html


def test_layout_sandbox_accepts_only_allowlisted_values_and_module_scope(seeded):
    from apps.documents.layouts import render_layout,LAYOUTS
    from apps.documents.layout_context import context_for
    r=request_for(seeded);spec=LAYOUTS['ticket']
    foreign=Company.objects.create(code='FOREIGNHTML')
    DocumentTemplate.objects.create(company=foreign,module_code=spec.module,doc_type=spec.doc_type,label='Other',source='LEAK')
    DocumentTemplate.objects.create(company=seeded,module_code='BUSINESS',doc_type=spec.doc_type,label='Wrong module',source='WRONG')
    assert render_layout(r,'ticket',{},'DEFAULT') is None
    ctx=context_for('ticket',{},sample=True)
    assert isinstance(ctx['ticket'],dict) and 'passenger_name' in ctx['ticket']
    assert 'password' not in str(ctx)


def test_layout_preview_preserves_qr_but_removes_scripts(seeded):
    from apps.documents.layouts import render_layout,LAYOUTS
    r=request_for(seeded);spec=LAYOUTS['ticket']
    tpl=DocumentTemplate(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='Preview',source='<script>alert(1)</script>{{ ticket.qr }}<b>{{ ticket.passenger_name }}</b>')
    html=render_layout(r,'ticket',{},'',template=tpl,sample=True)
    assert '<svg' in html and 'CLIENT EXEMPLE' in html
    assert 'alert(1)' not in html
    assert "default-src" in html


def test_cross_company_header_is_rejected(seeded):
    from apps.documents.layouts import render_layout,LAYOUTS
    from apps.core.errors import BusinessError
    other=Company.objects.create(code='HTMLHEADER')
    head=DocumentTemplate.objects.create(company=other,module_code='ADMIN',doc_type='ENTETE',label='Secret',source='FOREIGN SECRET')
    spec=LAYOUTS['ticket'];t=DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='Bad reference',source='body',header_template=head)
    with pytest.raises(BusinessError):render_layout(request_for(seeded),'ticket',{},'')


def test_canonical_print_uses_active_ticket_layout(seeded,admin_client):
    from tests_support.booking import setup_booking
    from apps.ticketing.services import sell
    from apps.documents.layouts import LAYOUTS
    b=setup_booking(seeded);t,_=sell(user=b['admin'],trip=b['trip'],seat=1,to_station=b['stations']['YDE'],trip_type='ONE_WAY',passenger={'name':'CANONICAL HTML'},payment_mode='CASH',treasury=b['desk'],amount_received=6000)
    spec=LAYOUTS['ticket'];DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='Custom',source='<h1>MY LAYOUT</h1><b>{{ ticket.passenger_name }}</b>')
    response=admin_client.get(f'/configuration/impression/document/ticket/{t.pk}/')
    assert response.status_code==200
    assert 'MY LAYOUT' in response.content.decode() and 'CANONICAL HTML' in response.content.decode()
    assert 'class="tkt"' not in response.content.decode()


def test_business_layout_controls_standalone_html_and_line_items(seeded):
    from types import SimpleNamespace
    from django.template.loader import render_to_string
    from apps.documents.layouts import LAYOUTS
    r=request_for(seeded);r.session={}
    spec=LAYOUTS['business_invoice']
    DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='Invoice',source='<h1>{{ invoice.number }}</h1>{% for line in lines %}<b>{{ line.label }}</b>:{{ line.qty }}{% endfor %}')
    d=SimpleNamespace(number='INV-HTML',kind='INVOICE',partner='Client')
    html=render_to_string('business/doc_print.html',{'d':d,'company':seeded,'lines':[SimpleNamespace(label='Article HTML',qty=2)],'request':r},request=r)
    assert '<h1>INV-HTML</h1>' in html and '<b>Article HTML</b>:2' in html
    assert 'data-html-source' not in html


def test_custom_baggage_ticket_does_not_use_label_template(seeded,admin_client):
    from tests_support.booking import setup_booking
    from apps.courier.models import Baggage
    from apps.transport.models import ParcelType
    from apps.documents.layouts import LAYOUTS
    b=setup_booking(seeded)
    bag=Baggage.objects.create(company=seeded,branch=b['trip'].branch,trip=b['trip'],number='HTML-BAG',owner_name='BAG OWNER',type=ParcelType.objects.filter(company=seeded).first())
    for key,text in [('baggage_label','LABEL ONLY'),('baggage_ticket','TICKET ONLY')]:
        spec=LAYOUTS[key];DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label=text,source=text)
    html=admin_client.get(f'/configuration/impression/document/baggage_ticket/{bag.pk}/').content.decode()
    assert 'TICKET ONLY' in html and 'LABEL ONLY' not in html


def test_html_catalogue_creates_editable_template_with_type_properties(seeded,admin_client):
    from tests_support.booking import setup_booking
    from apps.documents.layouts import LAYOUTS
    from conftest import H
    setup_booking(seeded)
    response=admin_client.get('/configuration/modeles/html/')
    assert response.status_code==200 and 'Billet voyageur' in response.content.decode()
    response=admin_client.post('/configuration/modeles/html/',{'code':'ticket'})
    assert response.status_code==302
    tpl=DocumentTemplate.objects.get(company=seeded,doc_type=LAYOUTS['ticket'].doc_type)
    response=admin_client.get(f'/configuration/modeles/{tpl.pk}/fichier/',**H)
    assert response.status_code==200 and 'ticket.passenger_name' in response.content.decode()
    response=admin_client.post(f'/configuration/modeles/{tpl.pk}/rendu/',{'source':'<b>{{ ticket.passenger_name }}</b>'},**H)
    assert response.status_code==200 and '<b>CLIENT EXEMPLE</b>' in response.content.decode()
    assert 'Content-Security-Policy' in response.content.decode()


def test_new_layout_types_are_valid_in_existing_template_form(seeded):
    from apps.documents.services import doc_types_for
    assert 'HTML_TICKET' in doc_types_for('BOOKING')
    assert 'HTML_BUSINESS_INVOICE' in doc_types_for('BUSINESS')
    assert 'HTML_PAYSLIP' in doc_types_for('HRPAYROLL')


def test_article_html_does_not_bypass_purchase_cost_visibility():
    from types import SimpleNamespace
    from apps.documents.layout_context import context_for
    article=SimpleNamespace(name='Article',purchase_price=98765,sale_price=120000)
    data=context_for('article_sheet',{'a':article,'show_cost':False,'lots':[SimpleNamespace(unit_cost=98765)]})
    assert 'purchase_price' not in data['article'] and 'unit_cost' not in data['lots'][0]


def test_report_contract_keeps_totals_and_starter_renders_all_report_structures(seeded):
    from apps.documents.layouts import render_layout,LAYOUTS,starter_html
    from apps.documents.layout_context import context_for,property_groups
    assert context_for('report',{'cols':[('amount','Montant','money')],'rows':[{'amount':6000}],'total':{'amount':6000}})['report']['total']=={'amount':6000}
    data={'title':'Report','tables':[{'title':'TABLE ONE','columns':['Name','Total'],'rows':[['ENTRY ONE',6000]]}],
        'columns':['Name','Total'],'groups':[{'label':'GROUP ONE','rows':[{'cells':['PAYROLL ROW',7000]}]}]}
    for code,text in [('business_report','ENTRY ONE'),('accounting_report','ENTRY ONE'),('payroll_report','PAYROLL ROW')]:
        spec=LAYOUTS[code];tpl=DocumentTemplate(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label=code,source=starter_html(code))
        html=render_layout(request_for(seeded),code,{'data':dict(data,tables=[] if code=='payroll_report' else data['tables'])},template=tpl)
        assert text in html
        assert 'report.tables' in str(property_groups(code)) and 'report.groups' in str(property_groups(code))


def test_generic_commercial_layout_is_used_when_specific_absent(seeded):
    from types import SimpleNamespace
    from apps.documents.layouts import LAYOUTS,render_layout
    spec=LAYOUTS['business_document'];DocumentTemplate.objects.create(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label='Generic',source='GENERIC {{ invoice.number }}')
    assert 'GENERIC INV-1' in render_layout(request_for(seeded),'business_invoice',{'d':SimpleNamespace(number='INV-1')})


def test_payroll_batch_keeps_resource_policy_for_custom_html(seeded):
    from django.template.loader import render_to_string
    r=request_for(seeded);r.session={}
    html=render_to_string('payroll/payslips_print.html',{'pages':[],'label':'QA','company':seeded,'request':r},request=r)
    assert 'Content-Security-Policy' in html
    assert "default-src" in html and 'html-document-print' in html


@pytest.mark.parametrize('code', __import__('apps.documents.layouts',fromlist=['LAYOUTS']).LAYOUTS)
def test_every_layout_starter_renders_with_document_sample(seeded,code):
    from apps.documents.layouts import LAYOUTS,starter_html,render_layout
    spec=LAYOUTS[code]
    tpl=DocumentTemplate(company=seeded,module_code=spec.module,doc_type=spec.doc_type,label=code,source=starter_html(code))
    html=render_layout(request_for(seeded),code,{},template=tpl,sample=True)
    assert '<main class="html-document">' in html


def test_semantic_html_preserves_column_grouping():
    from apps.documents.services import render_source
    source='<style>.columns{display:grid;grid-template-columns:2fr 1fr}</style><article class="columns"><section><header>Client</header><p>A</p></section><aside><figure><figcaption>Place 1</figcaption></figure></aside><footer>Merci</footer></article>'
    html=render_source(source,{})
    assert '<section><header>Client</header><p>A</p></section>' in html
    assert '<article class="columns">' in html and '<figcaption>Place 1</figcaption>' in html
    assert '<footer>Merci</footer>' in html


def test_starting_an_html_layout_keeps_the_standard_document_until_saved(seeded, admin_client):
    """QA DEF-22: opening the editor must not replace the standard document; there is a way back."""
    from apps.documents.models import DocumentTemplate
    from apps.documents.services import deletable
    from apps.iam.models import User
    from conftest import H
    user = User.objects.get(username="samsam")
    rights_url = f"/securite/utilisateurs/{user.pk}/droits/"
    standard = admin_client.get(rights_url, **H).content.decode()
    assert admin_client.post("/configuration/modeles/html/", {"code": "user_rights"}).status_code == 302
    tpl = DocumentTemplate.objects.get(doc_type="HTML_USER_RIGHTS")
    assert not tpl.is_active and "{{ contenu }}" in tpl.source and "Is superuser" not in tpl.source
    assert admin_client.get(rights_url, **H).content.decode() == standard
    admin_client.post("/configuration/modeles/html/", {"code": "user_rights"})
    assert DocumentTemplate.objects.filter(doc_type="HTML_USER_RIGHTS").count() == 1
    r = admin_client.post(f"/configuration/modeles/{tpl.pk}/fichier/", {"source": tpl.source, "activate": "1"}, **H)
    assert r.status_code == 200
    tpl.refresh_from_db()
    assert tpl.is_active
    customized = admin_client.get(rights_url, **H).content.decode()
    assert customized != standard and "Droits effectifs" in customized
    assert deletable(tpl) == (True, "")
