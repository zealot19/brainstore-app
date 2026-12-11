from types import SimpleNamespace
import re
from django.test import RequestFactory
from django.utils import translation
import pytest
from tests_support.booking import setup_booking


def test_ticket_appearance_is_rendered_and_paper_dimensions_are_not_localized(seeded,admin_client):
    from apps.ticketing.services import sell
    from apps.documents.models import PrintSettings
    b=setup_booking(seeded)
    ticket,_=sell(user=b['admin'],trip=b['trip'],seat=1,to_station=b['stations']['YDE'],
        trip_type='ONE_WAY',passenger={'name':'Print test'},payment_mode='CASH',treasury=b['desk'],amount_received=6000)
    PrintSettings.objects.create(company=seeded,show_qr=False,front_note='NOTE PERSONNALISEE',
        ticket_reverse=True,terms='CONDITIONS SPECIALES',detachable_stub=True,
        agencies=[{'name':'Agence exemple','address':'Douala','phone':'699000101'}])
    with translation.override('fr'):
        r=admin_client.get(f'/configuration/impression/document/ticket/{ticket.pk}/')
    assert r.status_code==200
    html=r.content.decode()
    assert 'NOTE PERSONNALISEE' in html and 'CONDITIONS SPECIALES' in html and 'Agence exemple' in html
    assert 'data-ticket-stub' in html
    assert '<svg' not in html
    dimensions=re.search(r'@page\{size:([\d.]+)mm ([\d.]+)mm',html)
    assert dimensions and tuple(map(float,dimensions.groups()))==(203,82.55)


@pytest.mark.parametrize('code',['trip_manifest','trip_ledger','parcel_manifest'])
def test_trip_print_routes_are_available_and_respect_branch_scope(seeded,admin_client,code):
    from apps.core.models import Branch
    from apps.documents.printing import printable_document
    from django.http import Http404
    b=setup_booking(seeded)
    response=admin_client.get(f'/configuration/impression/document/{code}/{b["trip"].pk}/')
    assert response.status_code==200
    assert b['trip'].number in response.content.decode()
    other=Branch.objects.create(company=seeded,code='REMOTE',name='Remote branch')
    request=RequestFactory().get('/')
    request.company=seeded
    request.user=SimpleNamespace(is_superuser=False,branches=Branch.objects.filter(pk=other.pk),
        has_priv=lambda p:p in {'BOOKING.voyages.manifest','BOOKING.voyages.ledger','BOOKING.colis.read'})
    with pytest.raises(Http404):
        printable_document(request,code,b['trip'].pk)


def test_cash_journal_and_operation_vouchers_have_authorized_print_routes(seeded,admin_client):
    from apps.treasury.models import Operation
    b=setup_booking(seeded)
    response=admin_client.get(f'/configuration/impression/document/cash_journal/{b["session"].pk}/')
    assert response.status_code==200 and b['session'].number in response.content.decode()
    for kind,code in [('RECEIPT','receipt'),('EXPENSE','expense')]:
        op=Operation.objects.create(company=seeded,number='PRINT-'+kind,kind=kind,treasury=b['desk'],
            amount=100,label='Test voucher '+kind)
        response=admin_client.get(f'/configuration/impression/document/{code}/{op.pk}/')
        assert response.status_code==200 and op.number in response.content.decode()
        mismatch='expense' if code=='receipt' else 'receipt'
        assert admin_client.get(f'/configuration/impression/document/{mismatch}/{op.pk}/').status_code==404


def test_paper_content_keeps_sibling_content_after_void_elements():
    from apps.documents.printing import paper_content
    assert paper_content('<div class="paper"><p>A<img src="x"></p><p>B<br>C</p></div><p>Secret</p>')=='<p>A<img src="x"></p><p>B<br>C</p>'


def test_thermal_roll_documents_request_content_height_instead_of_a4(seeded):
    from apps.documents.models import PrintSettings
    from apps.documents.printing import wrap_document
    PrintSettings.objects.create(company=seeded,paper_sizes={'parcel_label':{'width':80,'height':0}})
    html=wrap_document(seeded,'parcel_label','<p>Thermal label</p>')
    import re
    assert re.search(r'data-auto-paper-width="80(?:\.0+)?"', html)
    assert 'beforeprint' in html
