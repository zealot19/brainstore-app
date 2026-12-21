"""Company-scoped future rule changes with retained version/effective-date evidence."""
from datetime import date,timedelta
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import F,Max,Q
from django.utils import timezone
from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.hr.models import Rule,RuleVersion,RuleSchedule
from apps.hr.rules import compile_rule,parse_params


def authorize(company,user,rule):
    if not user.is_active or user.company_id!=company.pk or rule.company_id!=company.pk or not user.has_priv('HRPAYROLL.reglementations.edit'):
        raise PermissionDenied


def lock_rule(rule):
    obj=Rule.objects.select_for_update().get(pk=rule.pk,company=rule.company)
    # A real write also serializes competing SQLite schedulers before overlap checks.
    Rule.objects.filter(pk=obj.pk).update(version=F('version')+1)
    return obj


def audit(schedule,verb,user,**params):
    event=emit('HRPAYROLL','reglementations',verb,obj=schedule,company=schedule.rule.company,user=user,force=True,
        label='Programmation · '+schedule.rule.code,params={'rule':str(schedule.rule_id),'version':schedule.version.version,**params})
    if event is None:raise BusinessError('RULE_SCHEDULE_AUDIT')


@transaction.atomic
def schedule_rule(company,user,rule,effective_from,effective_until,source,params,reason,active=True):
    authorize(company,user,rule);rule=lock_rule(rule)
    reason=(reason or '').strip()
    if (not isinstance(effective_from,date) or effective_from<=timezone.localdate()
            or (effective_until is not None and (not isinstance(effective_until,date) or effective_until<effective_from))
            or not reason or len(reason)>500):raise BusinessError('RULE_SCHEDULE_DATE')
    compile_rule(source);parse_params(params)
    overlaps=list(RuleSchedule.objects.filter(rule=rule,status='SCHEDULED',effective_from__lte=effective_until or date.max).filter(
            Q(effective_until__isnull=True)|Q(effective_until__gte=effective_from)))
    predecessor=None
    if overlaps:
        if len(overlaps)==1 and overlaps[0].effective_until is None and overlaps[0].effective_from<effective_from:
            predecessor=overlaps[0]
            predecessor.effective_until=effective_from-timedelta(days=1)
            predecessor.save(update_fields=['effective_until'])
        else:raise BusinessError('RULE_SCHEDULE_OVERLAP')
    last=RuleVersion.objects.filter(rule=rule).aggregate(v=Max('version'))['v'] or 0
    version=RuleVersion.objects.create(rule=rule,version=last+1,source=source,params=params,created_by=user)
    obj=RuleSchedule.objects.create(rule=rule,version=version,effective_from=effective_from,effective_until=effective_until,
                                   reason=reason,active=active,created_by=user,supersedes=predecessor)
    audit(obj,'schedule',user,effective_from=effective_from,effective_until=effective_until,reason=reason,
          closed_predecessor=str(predecessor.pk) if predecessor else None,previous_predecessor_end=None)
    return obj


@transaction.atomic
def cancel_schedule(schedule,user,reason):
    authorize(schedule.rule.company,user,schedule.rule);lock_rule(schedule.rule)
    obj=RuleSchedule.objects.select_for_update().select_related('rule','version').get(pk=schedule.pk)
    reason=(reason or '').strip()
    if not reason or len(reason)>500:raise BusinessError('RULE_SCHEDULE_DATE')
    if obj.status=='CANCELLED':return obj
    if obj.effective_from<=timezone.localdate():raise BusinessError('RULE_SCHEDULE_STARTED')
    if RuleSchedule.objects.filter(rule=obj.rule,status='SCHEDULED',effective_from__gt=obj.effective_from).exists():raise BusinessError('RULE_SCHEDULE_SUCCESSOR')
    from apps.payroll.models import PayRun
    if PayRun.objects.filter(period__company=obj.rule.company,payslips__status__in=['VALIDATED','CLOSED'],
            **{'config_snapshot__rules__'+obj.rule.code:obj.version.version}).exists():raise BusinessError('RULE_SCHEDULE_STARTED')
    obj.status='CANCELLED';obj.cancelled_at=timezone.now();obj.cancelled_by=user;obj.cancellation_reason=reason
    obj.save(update_fields=['status','cancelled_at','cancelled_by','cancellation_reason'])
    if obj.supersedes_id:
        RuleSchedule.objects.filter(pk=obj.supersedes_id,status='SCHEDULED').update(effective_until=None)
    audit(obj,'cancel_schedule',user,reason=reason,reopened_predecessor=str(obj.supersedes_id) if obj.supersedes_id else None)
    return obj
