import pytest
from django.core.exceptions import PermissionDenied
from apps.core.models import Company,Branch
from apps.iam.models import User
from apps.dataio.models import ImportRoutine,ImportRoutineField
from apps.dataio.services import export
from apps.espace.models import Contact
from tests_support.roles import user_with_rights


def test_direct_export_service_rejects_other_company_actor(seeded):
    other=Company.objects.create(code='OTHER-EXPORT')
    actor=User.objects.create(company=other,username='other-exporter',last_name='Other',is_superuser=True)
    routine=ImportRoutine.objects.filter(company=seeded,main_table='core_branch').first()
    with pytest.raises(PermissionDenied):export(routine,actor)


def test_private_contacts_are_not_exported_by_another_user(seeded):
    actor=User.objects.get(company=seeded,username='admin')
    owner=User.objects.create(company=seeded,username='private-owner',last_name='Private')
    Contact.objects.create(company=seeded,owner=owner,scope='PRIVATE',last_name='SECRET-CONTACT-NAME')
    Contact.objects.create(company=seeded,scope='PUBLIC',last_name='PUBLIC-CONTACT-NAME')
    routine=ImportRoutine.objects.create(company=seeded,module_code='ADMIN',main_table='ws_contact',label='QA contacts',headers='Nom')
    ImportRoutineField.objects.create(routine=routine,source_column='Nom',target_field='last_name')
    csv,_=export(routine,actor)
    assert 'PUBLIC-CONTACT-NAME' in csv and 'SECRET-CONTACT-NAME' not in csv


def test_branch_export_uses_assigned_branches(seeded):
    branches=list(Branch.objects.filter(company=seeded).order_by('code'))
    actor=user_with_rights(seeded,'local-exporter',branches[0],['ADMIN.routines.export_data','ADMIN.agences.export'])
    routine=ImportRoutine.objects.filter(company=seeded,main_table='core_branch').first()
    csv,count=export(routine,actor)
    assert branches[0].code in csv and branches[1].code not in csv and count==1
