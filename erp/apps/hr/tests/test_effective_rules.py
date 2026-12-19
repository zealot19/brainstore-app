"""Synthetic rates: scheduling selects payroll-period rules, never rewrites history."""
from datetime import date
from decimal import Decimal
from unittest.mock import patch
import pytest
from apps.core.errors import BusinessError
from apps.hr.models import Rule,RuleVersion
from apps.payroll.engine import Context
from tests_support.hr import setup_hr


@pytest.fixture
def rules(seeded):
    ctx=setup_hr(seeded)
    rule=Rule.objects.create(company=seeded,code='QAFLAT',label='Synthetic fixed amount',source='return p.flat;',params='flat=100')
    RuleVersion.objects.create(rule=rule,version=1,source=rule.source,params=rule.params,created_by=ctx['admin'])
    return ctx,rule


def schedule(rules,first=date(2040,1,1),last=None,amount=200):
    from apps.hr.rule_schedule import schedule_rule
    ctx,rule=rules
    return schedule_rule(rule.company,ctx['admin'],rule,first,last,rule.source,'flat='+str(amount),'Approved synthetic change')


def test_future_schedule_does_not_change_current_or_prior_payroll(rules):
    ctx,rule=rules;version=schedule(rules)
    before=Context(rule.company,on=date(2039,12,1))
    after=Context(rule.company,on=date(2040,1,1))
    assert before.eval_rule(rule,{},'QAFLAT')==Decimal(100)
    assert after.eval_rule(rule,{},'QAFLAT')==Decimal(200)
    rule.refresh_from_db();assert rule.params=='flat=100' and rule.current_version==1
    assert after.snapshot()['rules']['QAFLAT']==version.version.version


def test_overlapping_rule_windows_are_rejected_without_extra_versions(rules):
    schedule(rules,last=date(2040,3,31))
    before=RuleVersion.objects.filter(rule=rules[1]).count()
    with pytest.raises(BusinessError):schedule(rules,first=date(2040,3,1),last=date(2040,4,30))
    assert RuleVersion.objects.filter(rule=rules[1]).count()==before


def test_rule_schedule_cannot_cross_company(rules):
    from apps.core.models import Company
    from apps.hr.rule_schedule import schedule_rule
    from django.core.exceptions import PermissionDenied
    other=Company.objects.create(code='OTHER-RULE')
    with pytest.raises(PermissionDenied):schedule_rule(other,rules[0]['admin'],rules[1],date(2040,1,1),None,'return 300;','','Other company')


def test_scheduling_preserves_existing_payrun_snapshot(rules):
    from apps.payroll.models import PayRun
    from apps.payroll.services import get_period
    ctx,rule=rules
    snapshot=Context(rule.company,on=date(2039,12,1)).snapshot()
    run=PayRun.objects.create(period=get_period(rule.company,'2039-12'),config_snapshot=snapshot,status='DONE',user=ctx['admin'])
    schedule(rules)
    run.refresh_from_db();assert run.config_snapshot==snapshot
    assert Context(rule.company,on=date(2039,12,1)).eval_rule(rule,{},'QAFLAT')==100


def test_cancelling_future_schedule_preserves_evidence_and_reverts_selection(rules):
    from apps.hr.rule_schedule import cancel_schedule
    obj=schedule(rules)
    cancel_schedule(obj,rules[0]['admin'],'Incorrect future amount')
    obj.refresh_from_db();assert obj.status=='CANCELLED' and obj.version.source=='return p.flat;'
    assert Context(rules[1].company,on=date(2040,1,1)).eval_rule(rules[1],{},'QAFLAT')==100


def test_schedule_audit_failure_rolls_back_configuration(rules):
    from apps.hr.models import RuleSchedule
    with patch('apps.hr.rule_schedule.emit',return_value=None),pytest.raises(BusinessError):schedule(rules)
    assert not RuleSchedule.objects.filter(rule=rules[1]).exists()
    assert RuleVersion.objects.filter(rule=rules[1]).count()==1


def test_real_payroll_deduction_uses_scheduled_version_and_retains_line_version(rules):
    from apps.hr.models import Deduction
    from apps.payroll.engine import compute
    from apps.payroll.services import get_period
    ctx,rule=rules
    Deduction.objects.create(company=rule.company,code='QAFEE',label='Synthetic scheduled deduction',rule=rule,attribution='AUTO')
    scheduled=schedule(rules)
    data=compute(Context(rule.company),ctx['contract'],get_period(rule.company,'2040-01'))
    line=next(row for row in data['deductions'] if row['code']=='QAFEE')
    assert line['emp']==200 and line['rule_version']==scheduled.version.version


def test_authorized_form_schedules_without_rewriting_baseline(rules,admin_client):
    ctx,rule=rules
    response=admin_client.post('/rh/configuration/reglementations/'+str(rule.pk)+'/programmations/',{
        'source':rule.source,'params':'flat=250','active':'on','effective_from':'2040-01-01',
        'effective_until':'','reason':'Approved future rate'})
    assert response.status_code in (200,302)
    rule.refresh_from_db();assert rule.params=='flat=100'
    assert Context(rule.company,on=date(2040,1,1)).eval_rule(rule,{},'QAFLAT')==250


def test_later_schedule_closes_open_predecessor_and_cancellation_restores_it(rules):
    from apps.hr.rule_schedule import cancel_schedule
    first=schedule(rules)
    second=schedule(rules,first=date(2041,1,1),amount=300)
    first.refresh_from_db();assert first.effective_until==date(2040,12,31)
    assert Context(rules[1].company,on=date(2041,1,1)).eval_rule(rules[1],{},'QAFLAT')==300
    cancel_schedule(second,rules[0]['admin'],'Future change withdrawn')
    first.refresh_from_db();assert first.effective_until is None
    assert Context(rules[1].company,on=date(2041,1,1)).eval_rule(rules[1],{},'QAFLAT')==200


def test_normal_editor_cannot_rewrite_the_baseline_source(rules,admin_client):
    _,rule=rules
    response=admin_client.post('/rh/configuration/reglementations/'+str(rule.pk)+'/modifier/',{
        'code':rule.code,'label':rule.label,'active':'on','scale':'','params':'flat=999','source':'return 999;'})
    assert response.status_code in (200,302)
    rule.refresh_from_db();assert rule.params=='flat=100' and rule.source=='return p.flat;'


def test_non_calendar_pay_period_uses_its_actual_start_date(rules):
    from apps.hr.services import settings_for
    from apps.payroll.services import simulate
    ctx,rule=rules
    config=settings_for(rule.company);config.period_first_day=25;config.save()
    schedule(rules)
    january=simulate(rule.company,'2040-01',ctx['admin'])
    february=simulate(rule.company,'2040-02',ctx['admin'])
    assert january.config_snapshot['rules_as_of']=='2039-12-25'
    assert january.config_snapshot['rule_sources']['QAFLAT']['params']=='flat=100'
    assert february.config_snapshot['rules_as_of']=='2040-01-25'
    assert february.config_snapshot['rule_sources']['QAFLAT']['params']=='flat=200'


def test_started_schedule_cannot_be_cancelled(rules):
    from apps.hr.rule_schedule import cancel_schedule
    obj=schedule(rules)
    with patch('apps.hr.rule_schedule.timezone.localdate',return_value=date(2040,1,2)),pytest.raises(BusinessError):
        cancel_schedule(obj,rules[0]['admin'],'Attempt after effect')
    obj.refresh_from_db();assert obj.status=='SCHEDULED'
