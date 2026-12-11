from django.db import migrations


def seed_types(apps, schema_editor):
    Company = apps.get_model("core", "Company")
    VoyageType = apps.get_model("transport", "VoyageType")
    for company in Company.objects.all().iterator():
        has_default = VoyageType.objects.filter(company_id=company.pk, is_default=True, is_deleted=False).exists()
        for code, label in [("DEPART", "Départ"), ("COMPLEMENT", "Complément"), ("ADDITIF", "Additif")]:
            VoyageType.objects.get_or_create(company_id=company.pk, code=code, is_deleted=False,
                defaults={"label": label, "is_default": code == "DEPART" and not has_default})


class Migration(migrations.Migration):
    dependencies = [("transport", "0003_fare_currency_parceltype_label_en_and_more")]
    operations = [migrations.RunPython(seed_types, migrations.RunPython.noop)]
