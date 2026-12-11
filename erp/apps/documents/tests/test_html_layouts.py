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
