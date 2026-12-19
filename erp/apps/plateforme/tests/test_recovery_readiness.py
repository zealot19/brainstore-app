"""Recovery must retain evidence and local work rather than rewind it silently."""
import json
from datetime import timedelta
from pathlib import Path
from unittest.mock import patch

import pytest
from django.core import serializers
from django.utils import timezone

from apps.audit.models import AuditEvent
from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.plateforme.models import Backup, InstalledModule
from apps.plateforme.services import archive, backups


def test_fifteen_minute_policy_is_due_at_boundary(seeded):
    from apps.plateforme.models import BACKUP_FREQ
    assert '15MIN' in dict(BACKUP_FREQ)
    module=InstalledModule.objects.get(company=seeded,code='ADMIN')
    module.backup_data_every='15MIN';module.backup_files_every='NEVER';module.save()
    now=timezone.now()
    Backup.objects.create(company=seeded,module_code='ADMIN',kind='DATA',status='DONE',started_at=now-timedelta(minutes=14,seconds=59))
    assert ('ADMIN','DATA') not in backups.due_backups(seeded,now)
    assert ('ADMIN','DATA') in backups.due_backups(seeded,now+timedelta(seconds=1))


def test_backup_contains_audit_and_checked_company_identity(seeded):
    event=emit('ADMIN','recovery','create',company=seeded,label='Evidence before backup')
    backup=backups.run_backup(seeded,'ADMIN')
    manifest,payload=archive.unpack(Path(backup.file_path).read_bytes())
    assert manifest['company_id']==str(seeded.pk)
    assert any(row['model']=='audit.auditevent' and row['pk']==event.pk for row in json.loads(payload))


def test_restoring_old_admin_data_keeps_newer_audit_events(seeded):
    first=emit('ADMIN','recovery','create',company=seeded,label='Before snapshot')
    payload,_=backups._dump_data('ADMIN',seeded)
    second=emit('ADMIN','recovery','create',company=seeded,label='Unsent after snapshot')
    backups._restore_data(seeded,'ADMIN',payload)
    assert AuditEvent.objects.filter(pk__in=[first.pk,second.pk]).count()==2
    assert AuditEvent.objects.get(pk=second.pk).label=='Unsent after snapshot'


def test_restore_rejects_changed_audit_identity(seeded):
    event=emit('ADMIN','recovery','create',company=seeded,label='Original evidence')
    rows=json.loads(serializers.serialize('json',[event]));rows[0]['fields']['label']='Rewritten evidence'
    with pytest.raises(BusinessError):backups._restore_data(seeded,'ADMIN',json.dumps(rows))
    event.refresh_from_db();assert event.label=='Original evidence'


def test_old_accounting_backup_cannot_erase_new_posted_entry(seeded):
    from tests_support.accounting import setup_accounting,post
    from apps.accounting.models import Entry
    context=setup_accounting(seeded)
    payload,_=backups._dump_data('ACCOUNTING',seeded)
    original=post(context,[('5711',100,0),('7061',0,100)])
    with pytest.raises(BusinessError):backups._restore_data(seeded,'ACCOUNTING',payload)
    assert Entry.objects.get(pk=original.pk).status=='VALIDATED'


def test_archive_cannot_rewrite_posted_header_via_raw_deserializer(seeded):
    from tests_support.accounting import setup_accounting,post
    original=post(setup_accounting(seeded),[('5711',100,0),('7061',0,100)])
    payload,_=backups._dump_data('ACCOUNTING',seeded)
    rows=json.loads(payload)
    for row in rows:
        if row['model']=='accounting.entry' and row['pk']==str(original.pk):row['fields']['label']='Changed by restore'
    with pytest.raises(BusinessError):backups._restore_data(seeded,'ACCOUNTING',json.dumps(rows))
    original.refresh_from_db();assert original.label!='Changed by restore'


def test_restore_checks_manifest_before_safety_backup(seeded):
    backup=backups.run_backup(seeded,'ADMIN')
    manifest,payload=archive.unpack(Path(backup.file_path).read_bytes())
    manifest['module']='ACCOUNTING'
    Path(backup.file_path).write_bytes(archive.pack(manifest,payload))
    before=Backup.objects.count()
    with pytest.raises(BusinessError):backups.restore(backup,'Pilotis · Administration')
    assert Backup.objects.count()==before


def test_readiness_exposes_unverified_recovery_controls(seeded,settings):
    from apps.plateforme.services.recovery import recovery_status
    settings.BACKUP_ENCRYPTION_KEY=''
    settings.RECOVERY_OFFSITE_EVIDENCE=''
    settings.RECOVERY_RESTORE_DRILL_EVIDENCE=''
    report=recovery_status(seeded)
    assert report['ready'] is False
    codes={item['code'] for item in report['issues']}
    assert {'dedicated_backup_key','offsite_copy','restore_drill','backup_freshness'} <= codes


def test_backup_captures_drafts_and_restore_preserves_newer_work(seeded):
    from apps.core.models import Draft
    from apps.iam.models import User
    user=User.objects.get(company=seeded,username='admin')
    draft=Draft.objects.create(company=seeded,user=user,screen='sale',data={'amount':100})
    payload,_=backups._dump_data('ADMIN',seeded)
    assert any(row['model']=='core.draft' and row['pk']==str(draft.pk) for row in json.loads(payload))
    draft.data={'amount':200};draft.save()
    later=Draft.objects.create(company=seeded,user=user,screen='sale',data={'amount':300})
    backups._restore_data(seeded,'ADMIN',payload)
    draft.refresh_from_db();assert draft.data=={'amount':200}
    assert Draft.objects.get(pk=later.pk).data=={'amount':300}


def test_restore_audit_failure_rolls_back_data(seeded):
    from apps.core.models import Branch
    backup=backups.run_backup(seeded,'ADMIN')
    branch=Branch.objects.filter(company=seeded).first()
    Branch.objects.filter(pk=branch.pk).update(name='Newer branch name')
    with patch('apps.plateforme.services.backups.emit',return_value=None),pytest.raises(BusinessError):
        backups.restore(backup,'Pilotis · Administration')
    branch.refresh_from_db();assert branch.name=='Newer branch name'
    backup.refresh_from_db();assert backup.restored_at is None


def test_recovery_inventory_detects_missing_record_and_file(seeded,settings):
    from apps.core.models import Branch
    from apps.plateforme.services.recovery import recovery_inventory,compare_inventory
    folder=Path(settings.MEDIA_ROOT)/'company';folder.mkdir(parents=True,exist_ok=True)
    logo=folder/'drill.txt';logo.write_text('drill attachment')
    config=seeded.settings
    config.logo.name='company/drill.txt';config.save()
    before=recovery_inventory(seeded)
    assert compare_inventory(before,recovery_inventory(seeded))['matches']
    Branch.objects.filter(company=seeded).first().soft_delete()
    logo.unlink()
    result=compare_inventory(before,recovery_inventory(seeded))
    assert not result['matches'] and result['differences']
