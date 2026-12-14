from django.db import migrations


# Keep the historical mapping here so future branding cannot change this migration.
NAMES = {
    "ADMIN": ("Administration", "Pilotis · Administration"),
    "BOOKING": ("G-Booking · Transport", "Transvia · Transport"),
    "HRPAYROLL": ("G-HR & Payroll", "Talencia · RH & Paie"),
    "ACCOUNTING": ("G-Accounting", "Equilibra · Comptabilité"),
    "BUSINESS": ("G-Business", "Mercantis · Commerce & Stock"),
}


def rename(apps, schema_editor):
    for app, model in [("plateforme", "InstalledModule"), ("iam", "ModuleCatalog")]:
        records = apps.get_model(app, model).objects.using(schema_editor.connection.alias)
        for code, (_old, new) in NAMES.items():
            records.filter(code=code).update(name=new)


def restore_names(apps, schema_editor):
    for app, model in [("plateforme", "InstalledModule"), ("iam", "ModuleCatalog")]:
        records = apps.get_model(app, model).objects.using(schema_editor.connection.alias)
        for code, (old, new) in NAMES.items():
            records.filter(code=code, name=new).update(name=old)


class Migration(migrations.Migration):
    dependencies = [
        ("plateforme", "0004_platformoperatorgrant_credential_fingerprint"),
        ("iam", "0002_alter_user_language"),
    ]
    operations = [migrations.RunPython(rename, restore_names)]
