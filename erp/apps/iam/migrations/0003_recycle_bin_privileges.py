"""Seed recovery privileges for existing deployments without granting new roles."""
import uuid
from django.db import migrations


def seed(apps, schema_editor):
    namespace = uuid.UUID('5b2f0d7e-61c4-4d0b-9a51-2c7d8e9f0a13')
    db = schema_editor.connection.alias
    fn, _ = apps.get_model('iam', 'FunctionCatalog').objects.using(db).update_or_create(
        id=uuid.uuid5(namespace, 'ADMIN/corbeille'), defaults=dict(module_code='ADMIN',code='corbeille',label='Corbeille',menu_path='Sécurité',is_active=True))
    for code, label in [('read','Consulter'),('restore','Restaurer')]:
        apps.get_model('iam','PrivilegeCatalog').objects.using(db).update_or_create(
            id=uuid.uuid5(namespace,'ADMIN/corbeille/'+code), defaults=dict(function=fn,code=code,label=label,is_read=code=='read',is_active=True))


class Migration(migrations.Migration):
    dependencies = [('iam', '0002_alter_user_language')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
