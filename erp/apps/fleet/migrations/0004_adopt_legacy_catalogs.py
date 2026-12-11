"""Keep legacy records usable while moving their classification into editable catalogs."""
from django.db import migrations


def adopt(apps, schema_editor):
    Company = apps.get_model('core', 'Company')
    Vehicle = apps.get_model('fleet', 'Vehicle')
    Crew = apps.get_model('fleet', 'CrewMember')
    Document = apps.get_model('fleet', 'VehicleDocument')
    for company in Company.objects.all():
        def catalog(name, code, label, **extra):
            model = apps.get_model('fleet', name)
            return model.objects.get_or_create(company_id=company.pk, code=code, defaults={'label': label, **extra})[0]
        for code, label in [('STANDARD', 'Classique'), ('VIP', 'VIP'), ('MINIBUS', 'Minibus'), ('TRUCK', 'Camion')]:
            row = catalog('VehicleCategory', code, label)
            Vehicle.objects.filter(company_id=company.pk, kind=code, category__isnull=True).update(category=row)
        for code, label in [('DIESEL', 'Diesel'), ('PETROL', 'Essence'), ('HYBRID', 'Hybride'), ('ELECTRIC', 'Électrique'), ('LPG', 'GPL'), ('CNG', 'Gaz naturel')]:
            row = catalog('FuelType', code, label)
            Vehicle.objects.filter(company_id=company.pk, fuel=code, fuel_type__isnull=True).update(fuel_type=row)
        for code, label in [('REGISTRATION', 'Carte grise'), ('INSURANCE', 'Assurance'), ('INSPECTION', 'Visite technique'), ('BLUE_CARD', 'Carte bleue'), ('PATENT', 'Patente'), ('TRANSPORT_LICENCE', 'Licence de transport')]:
            row = catalog('DocumentType', code, label, mandatory=code in ('REGISTRATION', 'INSURANCE', 'INSPECTION'), requires_expiration=code != 'REGISTRATION')
            Document.objects.filter(company_id=company.pk, kind=code, document_type__isnull=True).update(document_type=row)
        for code, label in [('DRIVER', 'Chauffeur'), ('ATTENDANT', 'Convoyeur'), ('COURIER', 'Moto boy')]:
            row = catalog('CrewType', code, label, is_driver=code == 'DRIVER')
            Crew.objects.filter(company_id=company.pk, role=code, crew_type__isnull=True).update(crew_type=row)
        brands = Vehicle.objects.filter(company_id=company.pk).exclude(brand='').values_list('brand', flat=True).distinct()
        for index, label in enumerate(sorted(set(brands)), 1):
            row = catalog('VehicleBrand', f'LEGACY-{index}', label)
            Vehicle.objects.filter(company_id=company.pk, brand=label, brand_catalog__isnull=True).update(brand_catalog=row)


class Migration(migrations.Migration):
    dependencies = [('fleet', '0003_crewmember_branch_vehicle_baggage_retention_rate_and_more')]
    operations = [migrations.RunPython(adopt, migrations.RunPython.noop)]
