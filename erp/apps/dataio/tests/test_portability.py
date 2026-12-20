"""Portable inspection preserves evidence without replaying operational money."""
import io
import json
import zipfile
from pathlib import Path
import pytest
from django.core.files.base import ContentFile
from django.core.exceptions import PermissionDenied
from apps.core.models import Attachment,Company,Branch
from apps.iam.models import User
from apps.accounting.models import Entry
from tests_support.accounting import setup_accounting,post


@pytest.fixture
def ledger(seeded):
    context=setup_accounting(seeded)
    original=post(context,[('5711',10000,0),('7061',0,10000)])
    attachment=Attachment(company=seeded,object_type='accounting.entry',object_id=original.pk,
                          file_name='preuve-école.pdf',size=17,mime='application/pdf',uploaded_by=context['admin'])
    attachment.file.save('preuve-école.pdf',ContentFile(b'QA attachment PDF'),save=True)
    return context,original,attachment


def test_bundle_roundtrip_keeps_ids_amounts_attachments_and_audit(ledger):
    from apps.dataio.portability import export_bundle,stage_bundle,read_bundle,inspect_bundle
    context,entry,attachment=ledger
    company=entry.company;actor=context['admin']
    data=export_bundle(company,actor,['ACCOUNTING'])
    parsed=inspect_bundle(data,company)
    row=next(row for row in parsed['records'] if row['model']=='accounting.entry' and row['pk']==str(entry.pk))
    assert row['fields']['total_debit']==10000
    assert any(row['fields']['object_id']==str(entry.pk) for row in parsed['audit'])
    assert any(link['record_id']==str(attachment.pk) and link['path']==attachment.file.name for link in parsed['manifest']['file_links'])
    receipt=stage_bundle(company,actor,data)
    assert read_bundle(receipt,actor)==data
    assert b'QA attachment PDF' not in Path(receipt.artifact_path).read_bytes()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        link=next(link for link in parsed['manifest']['file_links'] if link['record_id']==str(attachment.pk))
        assert archive.read(link['member'])==b'QA attachment PDF'


def test_importing_the_same_bundle_twice_creates_one_inspection_receipt_not_money(ledger):
    from apps.dataio.portability import export_bundle,stage_bundle
    from apps.dataio.models import PortabilityArchive
    context,entry,_=ledger
    data=export_bundle(entry.company,context['admin'],['ACCOUNTING']);before=Entry.objects.count()
    first=stage_bundle(entry.company,context['admin'],data)
    second=stage_bundle(entry.company,context['admin'],data)
    assert first.pk==second.pk and PortabilityArchive.objects.count()==1 and Entry.objects.count()==before


def test_portability_never_crosses_company_or_requested_branch(ledger):
    from apps.dataio.portability import export_bundle,inspect_bundle,stage_bundle
    context,entry,_=ledger
    other_branch=Branch.objects.filter(company=entry.company).exclude(pk=entry.branch_id).first()
    other_entry=post(dict(context,branch=other_branch),[('5711',20000,0),('7061',0,20000)])
    data=export_bundle(entry.company,context['admin'],['ACCOUNTING'],branch=entry.branch)
    parsed=inspect_bundle(data,entry.company)
    ids={row['pk'] for row in parsed['records'] if row['model']=='accounting.entry'}
    assert str(entry.pk) in ids and str(other_entry.pk) not in ids
    foreign=Company.objects.create(code='FOREIGN-BUNDLE')
    actor=User.objects.create(company=foreign,username='foreign-bundle',last_name='Other',is_superuser=True)
    with pytest.raises(PermissionDenied):export_bundle(entry.company,actor,['ACCOUNTING'])
    with pytest.raises(PermissionDenied):stage_bundle(foreign,actor,data)


def test_tampered_bundle_is_rejected_before_creating_receipt(ledger):
    from apps.dataio.portability import export_bundle,stage_bundle
    from apps.dataio.models import PortabilityArchive
    from apps.core.errors import BusinessError
    context,entry,_=ledger;data=export_bundle(entry.company,context['admin'],['ACCOUNTING'])
    out=io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as source,zipfile.ZipFile(out,'w') as target:
        for name in source.namelist():
            payload=source.read(name)
            if name=='records.ndjson':payload=payload.replace(b'10000',b'99999')
            target.writestr(name,payload)
    with pytest.raises(BusinessError):stage_bundle(entry.company,context['admin'],out.getvalue())
    assert not PortabilityArchive.objects.exists()


def test_paged_export_can_continue_without_repeating_source_ids(ledger):
    from apps.dataio.portability import export_bundle,inspect_bundle
    context,entry,_=ledger
    first=inspect_bundle(export_bundle(entry.company,context['admin'],['ACCOUNTING'],limit=2),entry.company)
    assert first['manifest']['next_cursor']
    second=inspect_bundle(export_bundle(entry.company,context['admin'],['ACCOUNTING'],limit=2,cursor=first['manifest']['next_cursor']),entry.company)
    ids=lambda part:{(row['model'],row['pk']) for row in part['records'] if row['model']!='core.attachment'}
    assert not ids(first)&ids(second)


def test_missing_file_link_is_rejected_even_when_members_are_unchanged(ledger):
    from apps.dataio.portability import export_bundle,inspect_bundle
    from apps.core.errors import BusinessError
    context,entry,_=ledger;data=export_bundle(entry.company,context['admin'],['ACCOUNTING'])
    out=io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as source,zipfile.ZipFile(out,'w') as target:
        for name in source.namelist():
            content=source.read(name)
            if name=='manifest.json':
                manifest=json.loads(content);manifest['file_links']=[]
                content=json.dumps(manifest).encode()
            target.writestr(name,content)
    with pytest.raises(BusinessError):inspect_bundle(out.getvalue(),entry.company)


def test_portability_screen_and_upload_inspection(ledger,admin_client):
    from apps.dataio.portability import export_bundle
    from django.core.files.uploadedfile import SimpleUploadedFile
    context,entry,_=ledger;client=admin_client
    response=client.get('/administration/portabilite/')
    assert response.status_code==200
    assert b'Inspection' in response.content
    data=export_bundle(entry.company,context['admin'],['ACCOUNTING'])
    response=client.post('/administration/portabilite/',{'action':'inspect','bundle':SimpleUploadedFile('test.zip',data)})
    assert response.status_code==302
    from apps.dataio.models import PortabilityArchive
    receipt=PortabilityArchive.objects.get()
    response=client.get('/administration/portabilite/'+str(receipt.pk)+'/')
    assert response.status_code==200 and response.content==data
