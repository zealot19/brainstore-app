import uuid
from django.db import migrations

NAMESPACE=uuid.UUID('5b2f0d7e-61c4-4d0b-9a51-2c7d8e9f0a13')

def add_catalog(apps,schema_editor):
    database=schema_editor.connection.alias
    functions=apps.get_model('iam','FunctionCatalog').objects.using(database)
    privileges=apps.get_model('iam','PrivilegeCatalog').objects.using(database)
    function,_=functions.update_or_create(id=uuid.uuid5(NAMESPACE,'BOOKING/mobilemoney'),defaults={
        'module_code':'BOOKING','code':'mobilemoney','label':'Mobile Money','menu_path':'Trésorerie','sort_order':50,'is_active':True})
    for order,(code,label) in enumerate([('read','Consulter'),('validate','Demander un paiement'),('refund','Rembourser')]):
        privileges.update_or_create(id=uuid.uuid5(NAMESPACE,'BOOKING/mobilemoney/'+code),defaults={
            'function':function,'code':code,'label':label,'sort_order':order,'is_read':code=='read','is_active':True})

class Migration(migrations.Migration):
    dependencies=[('treasury','0010_operation_uniq_momo_operation_reference'),('iam','0004_mfadevice')]
    operations=[migrations.RunPython(add_catalog,migrations.RunPython.noop)]
