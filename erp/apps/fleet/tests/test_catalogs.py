from datetime import timedelta
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.core.models import Company
from apps.fleet import models as M
from apps.fleet.screens import CrewForm, DocumentForm, VehicleForm

pytestmark = pytest.mark.django_db


def test_catalogs_are_company_scoped_and_duplicate_codes_rejected():
    assert hasattr(M, 'VehicleBrand'), 'Managed vehicle brands are missing'
    a, b = Company.objects.create(code='A'), Company.objects.create(code='B')
    M.VehicleBrand.objects.create(company=a, code='TOY', label='Toyota', country_of_origin='Japan')
    M.VehicleBrand(company=b, code='TOY', label='Toyota').full_clean()
    with pytest.raises(ValidationError):
        M.VehicleBrand(company=a, code='TOY', label='Duplicate').full_clean()


def test_model_specifications_cannot_reference_other_company():
    assert hasattr(M, 'VehicleModel'), 'Vehicle model catalog is missing'
    a, b = Company.objects.create(code='A'), Company.objects.create(code='B')
    brand = M.VehicleBrand.objects.create(company=b, code='T', label='Toyota')
    model = M.VehicleModel(company=a, code='H', label='Hiace', brand=brand, doors=4, horsepower=120, payload_kg=1000)
    with pytest.raises(ValidationError):
        model.full_clean()


def test_vehicle_form_has_richer_fields_and_scopes_all_catalog_choices():
    a, b = Company.objects.create(code='A'), Company.objects.create(code='B')
    form = VehicleForm(request=SimpleNamespace(company=a))
    assert 'vehicle_model' in form.fields, 'Vehicle specifications editor is missing'
    own = M.VehicleBrand.objects.create(company=a, code='A', label='Own')
    other = M.VehicleBrand.objects.create(company=b, code='B', label='Other')
    assert list(form.fields['brand_catalog'].queryset) == [own]
    assert other not in form.fields['brand_catalog'].queryset
    for name in ['code', 'color', 'manufacture_year', 'registration_date', 'catalog_value', 'purchase_value',
                 'residual_value', 'fiscal_horsepower', 'ticket_retention_rate', 'parcel_retention_rate',
                 'baggage_retention_rate', 'tags', 'parking']:
        assert name in form.fields


def test_custom_driver_type_preserves_legacy_driver_guards():
    assert hasattr(M, 'CrewType'), 'Configurable crew types are missing'
    a = Company.objects.create(code='A')
    driver = M.CrewType.objects.create(company=a, code='PILOT', label='Pilot', is_driver=True)
    crew = M.CrewMember.objects.create(company=a, name='A', phone='690000001', crew_type=driver, role='ATTENDANT', licence_number='P1')
    crew.refresh_from_db()
    assert crew.is_driver
    assert crew.role == M.CrewMember.DRIVER
    driver.is_driver = False
    driver.save()
    crew.refresh_from_db()
    assert not crew.is_driver
    assert crew.role != M.CrewMember.DRIVER


def test_crew_form_requires_licence_for_custom_driver_and_scopes_branch():
    a = Company.objects.create(code='A')
    form = CrewForm(request=SimpleNamespace(company=a))
    assert 'crew_type' in form.fields and 'branch' in form.fields
    driver = M.CrewType.objects.create(company=a, code='D', label='Driver', is_driver=True)
    form = CrewForm(data={'name': 'Pilot', 'sex': 'M', 'role': 'ATTENDANT', 'phone': '690000001', 'status': 'ACTIVE', 'crew_type': driver.pk}, request=SimpleNamespace(company=a))
    assert not form.is_valid()
    assert 'licence_number' in form.errors


def test_warning_horizon_is_company_specific():
    assert hasattr(M, 'FleetSettings'), 'Configurable warning horizon is missing'
    a = Company.objects.create(code='A')
    M.FleetSettings.objects.create(company=a, document_warning_days=60)
    doc = M.VehicleDocument(company=a, expires_on=timezone.localdate()+timedelta(days=45))
    assert doc.state == 'TO_RENEW'
    M.FleetSettings.objects.filter(company=a).update(document_warning_days=0)
    assert doc.state == 'VALID'


def test_custom_mandatory_document_and_expiration_rules():
    assert hasattr(M, 'DocumentType'), 'Configurable document types are missing'
    a = Company.objects.create(code='A')
    dt = M.DocumentType.objects.create(company=a, code='CUSTOM', label='Permit', mandatory=True, requires_expiration=True)
    doc = M.VehicleDocument(company=a, document_type=dt, kind='REGISTRATION', number='X')
    with pytest.raises(ValidationError) as error:
        doc.clean()
    assert 'expires_on' in error.value.message_dict


def test_catalog_editors_expose_every_configuration():
    from apps.fleet import catalog_screens
    names = {s.model.__name__ for s in catalog_screens.SCREENS}
    assert names >= {'VehicleBrand', 'VehicleModel', 'VehicleCategory', 'FuelType', 'TransmissionType',
                     'TractionType', 'VehicleTag', 'DocumentType', 'InterventionType', 'ParkingLocation', 'CrewType', 'FleetSettings', 'Intervention'}


def test_inactive_catalogs_cannot_be_chosen_for_new_vehicle():
    a = Company.objects.create(code='A')
    inactive = M.VehicleBrand.objects.create(company=a, code='OLD', label='Old', active=False)
    form = VehicleForm(request=SimpleNamespace(company=a))
    assert not form.fields['brand_catalog'].queryset.filter(pk=inactive.pk).exists()


def test_vehicle_defaults_rates_and_mandatory_documents():
    from decimal import Decimal
    from apps.transport.models import SeatMap
    a = Company.objects.create(code='A')
    partner = M.Partner.objects.create(company=a, code='P', label='Partner', retention_rate=20)
    seats = SeatMap.objects.create(company=a, code='S', label='Seats')
    brand = M.VehicleBrand.objects.create(company=a, code='T', label='Toyota')
    model = M.VehicleModel.objects.create(company=a, code='H', label='Hiace', brand=brand, doors=4, horsepower=130)
    v = M.Vehicle.objects.create(company=a, plate='ABC', partner=partner, seat_map=seats, vehicle_model=model, ticket_retention_rate=0, parcel_retention_rate=30)
    v.refresh_from_db()
    assert (v.brand, v.doors, v.horsepower) == ('Toyota', 4, 130)
    assert v.revenue_share('TICKET') == Decimal('0')
    assert v.revenue_share('PARCEL') == Decimal('30')
    assert v.revenue_share('BAGGAGE') == Decimal('20')
    custom = M.DocumentType.objects.create(company=a, code='P', label='Permit', mandatory=True)
    optional = M.DocumentType.objects.create(company=a, code='O', label='Optional', mandatory=False)
    expired = timezone.localdate() - timedelta(days=1)
    required_doc = M.VehicleDocument.objects.create(company=a, vehicle=v, document_type=custom, kind='', number='P', expires_on=expired)
    M.VehicleDocument.objects.create(company=a, vehicle=v, document_type=optional, kind='INSURANCE', number='O', expires_on=expired)
    assert v.expired_documents() == [required_doc]


def test_intervention_validates_cost_dates_and_company():
    from apps.fleet.catalog_screens import InterventionForm
    a, b = Company.objects.create(code='A'), Company.objects.create(code='B')
    kind = M.InterventionType.objects.create(company=b, code='OIL', label='Oil')
    form = InterventionForm(data={'intervention_type': kind.pk, 'started_on': '2026-12-10', 'completed_on': '2026-12-09', 'cost': '-1'}, request=SimpleNamespace(company=a))
    assert not form.is_valid()
    assert 'intervention_type' in form.errors
    assert 'cost' in form.errors


def test_non_driver_type_edits_preserve_legacy_courier_role():
    a = Company.objects.create(code='A')
    kind = M.CrewType.objects.create(company=a, code='COURIER', label='Moto boy')
    crew = M.CrewMember.objects.create(company=a, name='Courier', phone='690000001', role='COURIER', crew_type=kind)
    kind.label = 'Messenger'
    kind.save()
    crew.refresh_from_db()
    assert crew.role == 'COURIER'


def test_document_screen_filter_uses_same_warning_setting_as_state():
    from apps.fleet.screens import DocumentScreen
    a = Company.objects.create(code='A')
    M.FleetSettings.objects.create(company=a, document_warning_days=75)
    today, soon = DocumentScreen()._window(SimpleNamespace(company=a))
    assert soon - today == timedelta(days=75)


def test_custom_document_label_survives_legacy_error_consumers():
    a = Company.objects.create(code='A')
    kind = M.DocumentType.objects.create(company=a, code='CUSTOM', label='Transport permit')
    doc = M.VehicleDocument(company=a, document_type=kind, kind='', number='123')
    assert hasattr(doc, 'document_label'), 'Custom document labels are missing from legacy consumers'
    assert doc.document_label == 'Transport permit'
    assert doc.get_kind_display() == 'Transport permit'


def test_legacy_catalog_adoption_preserves_vehicle_document_and_courier_data():
    from importlib import import_module
    from django.apps import apps
    from apps.transport.models import SeatMap
    a = Company.objects.create(code='UPGRADE')
    partner = M.Partner.objects.create(company=a, code='P', label='Partner', retention_rate=17)
    seats = SeatMap.objects.create(company=a, code='S', label='Seats')
    vehicle = M.Vehicle.objects.create(company=a, plate='OLD-1', partner=partner, seat_map=seats, brand='Toyota', kind='VIP', fuel='PETROL', retention_rate=12)
    doc = M.VehicleDocument.objects.create(company=a, vehicle=vehicle, kind='REGISTRATION', number='ORIGINAL')
    crew = M.CrewMember.objects.create(company=a, name='Courier', phone='690000001', role='COURIER')
    adopt = import_module('apps.fleet.migrations.0004_adopt_legacy_catalogs').adopt
    adopt(apps, None)
    adopt(apps, None)  # Upgrade replay does not create duplicate catalogs.
    vehicle.refresh_from_db()
    doc.refresh_from_db()
    crew.refresh_from_db()
    assert (vehicle.plate, vehicle.brand, vehicle.kind, vehicle.fuel, vehicle.retention_rate) == ('OLD-1', 'Toyota', 'VIP', 'PETROL', 12)
    assert (vehicle.brand_catalog.label, vehicle.category.code, vehicle.fuel_type.code) == ('Toyota', 'VIP', 'PETROL')
    assert doc.number == 'ORIGINAL' and doc.document_type.code == 'REGISTRATION'
    assert not doc.document_type.requires_expiration
    assert crew.role == 'COURIER' and crew.crew_type.code == 'COURIER'
    assert set(M.FuelType.objects.filter(company=a).values_list('code', flat=True)) >= {'DIESEL', 'PETROL', 'HYBRID', 'ELECTRIC', 'LPG', 'CNG'}


def test_crew_licence_marker_scopes_driver_types_and_preserves_legacy_fallback():
    from apps.ui.templatetags.ui import field
    a, b = Company.objects.create(code='A'), Company.objects.create(code='B')
    driver = M.CrewType.objects.create(company=a, code='D', label='Driver', is_driver=True)
    helper = M.CrewType.objects.create(company=a, code='H', label='Helper', is_driver=False)
    foreign = M.CrewType.objects.create(company=b, code='D', label='Foreign driver', is_driver=True)
    inactive = M.CrewType.objects.create(company=a, code='OLD', label='Old driver', is_driver=True, active=False)
    form = CrewForm(request=SimpleNamespace(company=a))
    expr = form.ui['licence_number'].get('req_if', '')
    assert expr == f'crew_type={driver.pk}||crew_type=&&role=DRIVER'
    html = str(field(form['licence_number']))
    assert 'data-req-if=' in html and str(driver.pk) in html
    assert all(str(kind.pk) not in expr for kind in [helper, foreign, inactive])
    assert 'req_if' not in CrewForm.ui['licence_number'], 'Do not share tenant UUIDs between form instances'
    other_form = CrewForm(request=SimpleNamespace(company=b))
    assert str(driver.pk) not in other_form.ui['licence_number']['req_if']


def test_crew_non_driver_type_overrides_legacy_driver_licence_requirement():
    a = Company.objects.create(code='A')
    helper = M.CrewType.objects.create(company=a, code='H', label='Helper', is_driver=False)
    form = CrewForm(data={'name': 'Helper', 'sex': 'M', 'role': 'DRIVER', 'phone': '690000001',
                          'status': 'ACTIVE', 'crew_type': helper.pk}, request=SimpleNamespace(company=a))
    assert form.is_valid(), form.errors
