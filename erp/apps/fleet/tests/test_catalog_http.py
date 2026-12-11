from django.urls import reverse
import pytest

from conftest import H
from apps.core.models import Company
from apps.fleet.models import VehicleBrand, VehicleModel
from apps.fleet.catalog_screens import SCREENS

pytestmark = pytest.mark.django_db


def test_every_catalog_editor_renders_and_lists(admin_client):
    for screen in SCREENS:
        for name in ('list', 'new'):
            response = admin_client.get(reverse(f'{screen.id}-{name}'), **H)
            assert response.status_code == 200, (screen.id, name, response.content[:500])


def test_brand_crud_and_referenced_delete_protection(admin_client, seeded):
    base = 'bk-flotte-marques'
    response = admin_client.post(reverse(f'{base}-new'), {'code': ' toy ', 'label': 'Toyota', 'active': 'on', 'country_of_origin': 'Japan'}, **H)
    assert response.status_code == 200, response.content
    brand = VehicleBrand.objects.get(company=seeded, code='TOY')
    assert brand.country_of_origin == 'Japan'
    response = admin_client.post(reverse(f'{base}-edit', args=[brand.pk]), {'code': 'TOY', 'label': 'Toyota Motor', 'active': 'on', 'country_of_origin': 'Japan', '_version': brand.version}, **H)
    assert response.status_code == 200, response.content
    brand.refresh_from_db()
    assert brand.label == 'Toyota Motor'
    model = VehicleModel.objects.create(company=seeded, code='HIACE', label='Hiace', brand=brand)
    admin_client.post(reverse(f'{base}-delete', args=[brand.pk]), **H)
    assert VehicleBrand.objects.filter(pk=brand.pk).exists()
    model.soft_delete()
    response = admin_client.post(reverse(f'{base}-delete', args=[brand.pk]), **H)
    assert response.status_code == 200, response.content
    assert not VehicleBrand.objects.filter(pk=brand.pk).exists()


def test_catalog_urls_reject_other_company_records_and_references(admin_client, seeded):
    other = Company.objects.create(code='OTHER')
    brand = VehicleBrand.objects.create(company=other, code='X', label='Foreign brand')
    response = admin_client.get(reverse('bk-flotte-marques-edit', args=[brand.pk]), **H)
    assert response.status_code == 404
    response = admin_client.post(reverse('bk-flotte-modeles-new'), {'code': 'M', 'label': 'Model', 'active': 'on', 'brand': brand.pk}, **H)
    assert response.status_code == 422, response.content
    assert not VehicleModel.objects.filter(company=seeded, code='M').exists()


def test_warning_settings_singleton_is_validated_in_editor(admin_client, seeded):
    from apps.fleet.models import FleetSettings
    url = reverse('bk-flotte-parametres-new')
    response = admin_client.post(url, {'document_warning_days': 60}, **H)
    assert response.status_code == 200, response.content
    response = admin_client.post(url, {'document_warning_days': 10}, **H)
    assert response.status_code == 422
    assert FleetSettings.objects.get(company=seeded).document_warning_days == 60


def test_vehicle_editor_persists_model_defaults_values_tags_and_rates(admin_client, seeded):
    from apps.fleet.models import Partner, Vehicle, VehicleTag
    from apps.transport.models import SeatMap
    partner = Partner.objects.create(company=seeded, code='FLEET', label='Owner')
    seats = SeatMap.objects.create(company=seeded, code='F20', label='20 seats')
    brand = VehicleBrand.objects.create(company=seeded, code='TEST', label='Test brand')
    model = VehicleModel.objects.create(company=seeded, code='BUS', label='Bus', brand=brand, doors=2, horsepower=200)
    tag = VehicleTag.objects.create(company=seeded, code='LUXURY', label='Luxury')
    data = {'plate': ' aa-123 ', 'code': ' bus-1 ', 'name': 'Bus', 'kind': 'VIP', 'fuel': 'DIESEL',
            'partner': partner.pk, 'seat_map': seats.pk, 'vehicle_model': model.pk, 'tags': [tag.pk],
            'manufacture_year': 2024, 'catalog_value': '50000000', 'purchase_value': '45000000',
            'residual_value': '10000000', 'fiscal_horsepower': '12', 'ticket_retention_rate': '0',
            'parcel_retention_rate': '25', 'baggage_retention_rate': '15', 'color': 'Blue'}
    response = admin_client.post(reverse('bk-vehicules-new'), data, **H)
    assert response.status_code == 200, response.content
    vehicle = Vehicle.objects.get(company=seeded, code='BUS-1')
    assert vehicle.plate == 'AA-123' and vehicle.brand == 'Test brand'
    assert (vehicle.doors, vehicle.horsepower, vehicle.catalog_value) == (2, 200, 50000000)
    assert list(vehicle.tags.all()) == [tag]
    assert vehicle.ticket_retention_rate == 0 and vehicle.parcel_retention_rate == 25
    data['manufacture_year'] = 1800
    response = admin_client.post(reverse('bk-vehicules-edit', args=[vehicle.pk]), data, **H)
    assert response.status_code == 422
    vehicle.refresh_from_db()
    assert vehicle.manufacture_year == 2024
