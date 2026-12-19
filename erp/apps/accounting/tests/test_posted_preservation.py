"""Posted evidence is retained; all corrections are linked, reasoned entries."""
from datetime import date
import pytest
from apps.accounting import services as S
from apps.accounting.models import Entry,EntryLine,Journal
from apps.core.errors import BusinessError
from tests_support.accounting import setup_accounting,post

@pytest.fixture
def acc(seeded):return setup_accounting(seeded)


def entry(acc):return post(acc,[('5711',10000,0),('7061',0,10000)])


@pytest.mark.parametrize('change',[{'label':'Changed'},{'status':'DRAFT'},{'is_deleted':True}])
def test_posted_header_cannot_be_changed_or_hidden(acc,change):
    obj=entry(acc)
    for name,value in change.items():setattr(obj,name,value)
    with pytest.raises(BusinessError):obj.save()


@pytest.mark.parametrize('target,operation',[('header','update'),('header','delete'),('line','update'),('line','delete')])
def test_bulk_paths_cannot_rewrite_posted_evidence(acc,target,operation):
    obj=entry(acc)
    qs=Entry.objects.filter(pk=obj.pk) if target=='header' else EntryLine.objects.filter(entry=obj)
    with pytest.raises(BusinessError):
        qs.delete() if operation=='delete' else qs.update(**({'label':'Changed'} if target=='header' else {'debit':123}))


def test_old_edit_validated_setting_never_reopens_a_posted_entry(acc):
    obj=entry(acc);original=list(obj.lines.values_list('pk','account_id','debit','credit'))
    st=S.settings_for(obj.company);st.allow_edit_validated=True;st.save()
    header={'date':obj.date,'journal':obj.journal,'branch':obj.branch,'template':None,'label':'Changed','detail':''}
    lines=[{'account':'5711','label':'','debit':100,'credit':0},{'account':'7061','label':'','debit':0,'credit':100}]
    with pytest.raises(BusinessError):S.save_entry(obj.company,acc['admin'],obj,header,lines,validate=True)
    assert list(obj.lines.values_list('pk','account_id','debit','credit'))==original


def test_invalidation_does_not_reopen_the_original(acc):
    obj=entry(acc)
    with pytest.raises(BusinessError):S.invalidate_entry(obj.company,acc['admin'],obj,'Wrong account')
    obj.refresh_from_db();assert obj.status=='VALIDATED'


def test_reversal_requires_a_reason(acc):
    obj=entry(acc)
    with pytest.raises(BusinessError):S.reverse_entry(obj.company,acc['admin'],obj)


def test_reasoned_reversal_preserves_original_and_cannot_be_replayed(acc):
    obj=entry(acc);before=list(obj.lines.values_list('pk','account_id','debit','credit'))
    reverse=S.reverse_entry(obj.company,acc['admin'],obj,reason='Wrong account selected',on=obj.date)
    assert reverse.reversal_of_id==obj.pk and reverse.correction_reason=='Wrong account selected'
    S.validate_entry(obj.company,acc['admin'],reverse)
    with pytest.raises(BusinessError):S.reverse_entry(obj.company,acc['admin'],obj,reason='Repeated request',on=obj.date)
    assert list(obj.lines.values_list('pk','account_id','debit','credit'))==before
    assert S.solde(S.account_balances(obj.company,year=acc['year']),'5711')==0


def test_adding_or_moving_lines_cannot_change_a_posted_original(acc):
    obj=entry(acc)
    with pytest.raises(BusinessError):EntryLine.objects.bulk_create([EntryLine(entry=obj,account=obj.lines.first().account,debit=1)])
    draft=post(acc,[('5711',10,0),('7061',0,10)],validate=False)
    line=obj.lines.first();line.entry=draft
    with pytest.raises(BusinessError):line.save()


def test_reopening_preserves_generated_entries_with_linked_balancing_reversals(acc):
    obj=entry(acc);company=obj.company
    before={n:d-c for n,(d,c) in S.account_balances(company,year=acc['year']).items()}
    result=S.close_year(company,acc['admin'],acc['year'],early_ok=True)
    originals=list(Entry.objects.filter(company=company,system_kind__in=['CLOSING','OPENING']))
    snapshots={e.pk:list(e.lines.values_list('pk','account_id','debit','credit')) for e in originals}
    S.reopen_year(company,acc['admin'],acc['year'],'Correct year-end classification')
    for original in originals:
        original.refresh_from_db();assert not original.is_deleted and original.status=='VALIDATED'
        assert list(original.lines.values_list('pk','account_id','debit','credit'))==snapshots[original.pk]
        correction=Entry.objects.get(reversal_of=original)
        assert correction.status=='VALIDATED' and correction.correction_reason=='Correct year-end classification'
    after={n:d-c for n,(d,c) in S.account_balances(company,year=acc['year']).items()}
    assert {n:v for n,v in before.items() if v}=={n:v for n,v in after.items() if v}


def test_correction_prepares_linked_replacement_and_posts_both_atomically(acc):
    obj=entry(acc)
    replacement=S.prepare_correction(obj.company,acc['admin'],obj,'Correct the income account',on=obj.date)
    inverse=Entry.objects.get(reversal_of=obj)
    assert replacement.correction_of_id==obj.pk and replacement.status=='DRAFT' and inverse.status=='DRAFT'
    assert replacement.correction_reason=='Correct the income account'
    line=replacement.lines.get(credit__gt=0)
    from apps.accounting.models import Account
    line.account=Account.objects.get(company=obj.company,number='7063');line.save()
    S.validate_entry(obj.company,acc['admin'],replacement)
    inverse.refresh_from_db();replacement.refresh_from_db();obj.refresh_from_db()
    assert inverse.status==replacement.status==obj.status=='VALIDATED'
    balances=S.account_balances(obj.company,year=acc['year'])
    assert S.solde(balances,'5711')==10000 and S.solde(balances,'7061')==0 and S.solde(balances,'7063')==-10000


def test_invalid_replacement_leaves_inverse_draft_and_original_untouched(acc):
    obj=entry(acc)
    replacement=S.prepare_correction(obj.company,acc['admin'],obj,'Correct amount',on=obj.date)
    replacement.lines.filter(debit__gt=0).update(debit=1)
    with pytest.raises(BusinessError):S.validate_entry(obj.company,acc['admin'],replacement)
    assert Entry.objects.get(reversal_of=obj).status=='DRAFT'
    obj.refresh_from_db();assert obj.status=='VALIDATED' and obj.total_debit==10000


def test_audit_failure_rolls_back_reversal(acc):
    from unittest.mock import patch
    obj=entry(acc);before=Entry.objects.count()
    with patch('apps.accounting.services.emit',return_value=None),pytest.raises(BusinessError):
        S.reverse_entry(obj.company,acc['admin'],obj,reason='Correction',on=obj.date)
    assert Entry.objects.count()==before


def test_bulk_update_cannot_post_a_draft_without_validation(acc):
    draft=post(acc,[('5711',10,0),('7061',0,10)],validate=False)
    with pytest.raises(BusinessError):Entry.objects.filter(pk=draft.pk).update(status='VALIDATED')


def test_bulk_update_cannot_move_a_draft_line_into_posted_entry(acc):
    obj=entry(acc);draft=post(acc,[('5711',10,0),('7061',0,10)],validate=False)
    with pytest.raises(BusinessError):draft.lines.filter(debit__gt=0).update(entry_id=obj.pk)


def test_correction_reason_cannot_be_removed_before_posting(acc):
    obj=entry(acc);inverse=S.reverse_entry(obj.company,acc['admin'],obj,reason='Wrong account',on=obj.date)
    inverse.correction_reason='';inverse.save()
    with pytest.raises(BusinessError):S.validate_entry(obj.company,acc['admin'],inverse)


def test_reclose_and_reopen_do_not_duplicate_or_erase_system_effects(acc):
    obj=entry(acc);company=obj.company
    original={n:d-c for n,(d,c) in S.account_balances(company,year=acc['year']).items()}
    for index in range(2):
        S.close_year(company,acc['admin'],acc['year'],early_ok=True)
        S.reopen_year(company,acc['admin'],acc['year'],'Reopen review '+str(index))
        current={n:d-c for n,(d,c) in S.account_balances(company,year=acc['year']).items()}
        assert {n:v for n,v in current.items() if v}=={n:v for n,v in original.items() if v}
    assert not Entry.all_objects.filter(company=company,status='VALIDATED',is_deleted=True).exists()


def delegated_accountant(acc,branch):
    from apps.iam.models import User,Profile,ProfileModule,ProfileFunction,ProfilePrivilege,PrivilegeCatalog
    company=acc['admin'].company
    user=User.objects.create(company=company,username='branch-accountant',work_email='branch-accountant@example.test',last_name='Accountant',default_branch=branch)
    user.branches.add(branch)
    profile=Profile.objects.create(company=company,name='BRANCH ACCOUNTANT')
    ProfileModule.objects.create(profile=profile,module_code='ACCOUNTING')
    for code in ['read','create','edit','validate','reverse','any_journal']:
        privilege=PrivilegeCatalog.objects.get(function__module_code='ACCOUNTING',function__code='ecritures',code=code)
        ProfileFunction.objects.get_or_create(profile=profile,function=privilege.function)
        ProfilePrivilege.objects.create(profile=profile,privilege=privilege)
    user.profiles.add(profile)
    return user


def test_correction_and_validation_cannot_escape_assigned_branch(acc):
    from apps.core.models import Branch
    from django.core.exceptions import PermissionDenied
    obj=entry(acc)
    other=Branch.objects.filter(company=obj.company).exclude(pk=obj.branch_id).first()
    user=delegated_accountant(acc,other)
    with pytest.raises(PermissionDenied):S.prepare_correction(obj.company,user,obj,'Outside branch',on=obj.date)
    with pytest.raises(PermissionDenied):S.reverse_entry(obj.company,user,obj,reason='Outside branch',on=obj.date)
    draft=post(acc,[('5711',1,0),('7061',0,1)],validate=False)
    with pytest.raises(PermissionDenied):S.validate_entry(obj.company,user,draft)


def test_entry_list_does_not_reveal_other_branch_entries(acc):
    from apps.core.models import Branch
    from apps.accounting.screens import EntryScreen
    from django.test import RequestFactory
    obj=entry(acc)
    other=Branch.objects.filter(company=obj.company).exclude(pk=obj.branch_id).first()
    user=delegated_accountant(acc,other)
    request=RequestFactory().get('/comptabilite/saisie/operations/')
    request.user,request.company,request.branch=user,obj.company,other
    assert not EntryScreen().get_queryset(request).filter(pk=obj.pk).exists()


def test_correction_links_are_translated_in_english(acc):
    from django.template.loader import render_to_string
    from apps.ui.i18n import catalog,translate_html
    obj=entry(acc)
    replacement=S.prepare_correction(obj.company,acc['admin'],obj,'Correct account',on=obj.date)
    inverse=Entry.objects.get(reversal_of=obj)
    body=render_to_string('accounting/entry_detail.html',{'obj':obj,'reversal':inverse,'replacement':replacement})
    translated=translate_html(body,catalog('en'),None)
    assert 'reversed by' in translated
    assert 'contre-passée par' not in translated


def test_report_parameters_reject_out_of_branch_and_default_to_assigned_branch(acc):
    from apps.core.models import Branch
    from apps.accounting.views import report_params
    from django.test import RequestFactory
    from django.core.exceptions import PermissionDenied
    original=entry(acc)
    other=Branch.objects.filter(company=original.company).exclude(pk=original.branch_id).first()
    user=delegated_accountant(acc,other)
    request=RequestFactory().get('/comptabilite/etats/balance/',{'agence':str(original.branch_id)})
    request.user,request.company,request.branch=user,original.company,other
    with pytest.raises(PermissionDenied):report_params(request,'balance')
    request=RequestFactory().get('/comptabilite/etats/balance/')
    request.user,request.company,request.branch=user,original.company,other
    assert report_params(request,'balance')['branch'].pk==other.pk


def test_accounting_dashboard_does_not_aggregate_other_branches(acc,client):
    from apps.core.models import Branch
    from tests_support.roles import user_with_rights
    from conftest import PWD
    original=entry(acc)
    other=Branch.objects.filter(company=original.company).exclude(pk=original.branch_id).first()
    user=user_with_rights(original.company,'local-finance-viewer',other,['ACCOUNTING.tableau_de_bord.read'])
    user.set_password(PWD);user.save()
    assert client.post('/connexion/',{'username':user.username,'password':PWD}).status_code==302
    response=client.get('/comptabilite/')
    assert response.status_code==200
    assert response.context['n_valid']==0
