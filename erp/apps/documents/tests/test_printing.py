import pytest
from apps.core.models import Company
from conftest import H


def test_workstation_setup_is_available_without_hardware(admin_client):
    response = admin_client.get('/configuration/imprimantes/')
    assert response.status_code == 200
    assert 'data-printer-settings' in response.content.decode()
    assert 'Reçu de colis' in response.content.decode()


def test_document_settings_validate_paper_and_store_company_scope(admin_client, seeded):
    from apps.documents.models import PrintSettings
    response = admin_client.post('/configuration/impression/', {
        'display_name': 'Agence exemple', 'ink_color': '#112233',
        'accent_color': '#bb9900', 'band_color': '#111111',
        'ticket_width_mm': '203', 'ticket_height_mm': '82.55',
        'paper_sizes': '{"parcel_label":{"width":80,"height":0}}',
        'trip_signatures': 'Chauffeur\nChef guichetier',
        'courier_signatures': 'Agent\nDestinataire',
    }, **H)
    assert response.status_code == 200
    obj = PrintSettings.objects.get(company=seeded)
    assert obj.display_name == 'Agence exemple'
    assert obj.paper_sizes['parcel_label'] == {'width':80, 'height':0}
    assert obj.trip_signatures == ['Chauffeur', 'Chef guichetier']
    response = admin_client.post('/configuration/impression/', {
        'ticket_width_mm': '-2', 'ticket_height_mm':'80',
        'ink_color':'#000000','accent_color':'#000000','band_color':'#000000',
        'paper_sizes':'{"parcel_label":{"width":80,"height":-1}}',
    }, **H)
    assert response.status_code == 400
    obj.refresh_from_db()
    assert obj.display_name == 'Agence exemple'


def test_printable_document_rejects_foreign_ticket(admin_client, seeded):
    from tests_support.booking import setup_booking
    bk = setup_booking(seeded)
    from apps.documents.printing import printable_document
    from django.http import Http404
    from django.test import RequestFactory
    request = RequestFactory().get('/')
    request.company = bk['trip'].company
    request.user = bk['admin']
    other = Company.objects.create(code='OTHER')
    request.company = other
    with pytest.raises(Http404):
        printable_document(request, 'ticket', bk['trip'].pk)


def test_printable_unknown_document_returns_404(admin_client):
    response = admin_client.get('/configuration/impression/document/unknown/00000000-0000-0000-0000-000000000001/')
    assert response.status_code == 404


def test_ticket_uses_compact_print_layout_not_screen_card(admin_client,seeded):
    from apps.documents.printing import wrap_document
    html=wrap_document(seeded,'ticket','<div class="tkt">Ticket</div>')
    assert 'data-document-code="ticket"' in html
    assert '.tkt-grid{grid-template-columns:repeat(6,1fr)' in html
    assert '.tkt-p svg{width:12mm;height:12mm}' in html


def test_saved_form_string_zero_keeps_thermal_auto_height(seeded):
    from apps.documents.models import PrintSettings
    from apps.documents.printing import print_config,wrap_document
    from apps.documents.print_forms import PrintSettingsForm
    obj=PrintSettings.objects.create(company=seeded,paper_sizes={'baggage_label':{'width':'80','height':'0'}})
    assert print_config(seeded)['paper']['baggage_label']['height']==0
    html=wrap_document(seeded,'baggage_label','Label')
    assert 'data-auto-paper-width="80.0"' in html
    form=PrintSettingsForm({'ink_color':'#000000','accent_color':'#000000','band_color':'#000000','ticket_width_mm':'203','ticket_height_mm':'82.55','paper_sizes':'{"baggage_label":{"width":"80","height":"0"}}'},instance=obj)
    assert form.is_valid(),form.errors
    form.save();obj.refresh_from_db()
    assert obj.paper_sizes['baggage_label']['height']==0
