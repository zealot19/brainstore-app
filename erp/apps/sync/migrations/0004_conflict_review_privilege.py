import uuid
from django.db import migrations

def add_review(apps,schema_editor):
    database=schema_editor.connection.alias
    function=apps.get_model('iam','FunctionCatalog').objects.using(database).filter(module_code='ADMIN',code='replication').first()
    if function is None:return
    apps.get_model('iam','PrivilegeCatalog').objects.using(database).update_or_create(
        id=uuid.uuid5(uuid.UUID('5b2f0d7e-61c4-4d0b-9a51-2c7d8e9f0a13'),'ADMIN/replication/review'),
        defaults={'function':function,'code':'review','label':'Réconcilier les conflits','sort_order':10,'is_read':False,'is_active':True})

class Migration(migrations.Migration):
    dependencies=[('sync','0003_rejectedstockattempt_site_company_syncbatch_branch_and_more'),('iam','0004_mfadevice')]
    operations=[migrations.RunPython(add_review,migrations.RunPython.noop)]
