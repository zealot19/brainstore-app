"""Permission-scoped recovery. Only the root soft-delete query guard is removed."""
from copy import copy
from dataclasses import dataclass
from django.apps import apps
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import IntegrityError
from apps.tenancy import db as transaction
from django.db.models import Q
from django.http import Http404
from apps.core import context
from apps.core.errors import BusinessError

READ, RESTORE = 'ADMIN.corbeille.read', 'ADMIN.corbeille.restore'

@dataclass
class Resource:
    key: str
    title: str
    module: str
    model: object
    screen: object = None
    read: str = ''
    write: str = ''
    search: tuple = ()
    owner: str = ''

    @property
    def display_title(self):
        from apps.core.module_names import module_label
        from apps.ui.registry import MENU_LABEL
        section = MENU_LABEL.get(getattr(self.screen, 'menu', ''), '')
        return ' · '.join(filter(None, [module_label(self.module), section, self.title]))

    def allowed(self, request, writing=False):
        if self.screen:
            return self.screen.has(request,'.read') and (not writing or self.screen.has(request,'.delete'))
        return (not self.read or request.user.has_priv(self.read)) and (not writing or not self.write or request.user.has_priv(self.write))


def registry():
    from config.urls import SCREENS
    items = {s.id:Resource(s.id,s.title,s.module,s.model,screen=s,search=tuple(s.search_fields)) for s in SCREENS
             if any(f.name=='is_deleted' for f in s.model._meta.concrete_fields)}
    for key,app,model,title,module,read,write,search,owner in [
        ('personal-tasks','espace','Task','Tâches personnelles','ADMIN','','',('title','description'),'user_id'),
        ('personal-preferences','espace','UserPreference','Préférences personnelles','ADMIN','','',('key',),'user_id'),
        ('pay-items','payroll','PayItemAssignment','Attributions de paie','HRPAYROLL','HRPAYROLL.elements_de_paie.read','HRPAYROLL.elements_de_paie.attrib',('contract__person__last_name','allowance__label'),''),
        ('account-mappings','accounting','ImportSource','Correspondances comptables','ACCOUNTING','ACCOUNTING.parametrage.read','ACCOUNTING.parametrage.edit',('source_code','label','account'),''),
        ('installed-modules','plateforme','InstalledModule','Modules installés','ADMIN','ADMIN.modules.read','ADMIN.modules.configure',('code','name'),''),
    ]:items[key]=Resource(key,title,module,apps.get_model(app,model),read=read,write=write,search=search,owner=owner)
    return items


def _authorize(request,writing=False):
    u=request.user
    if not u.is_authenticated or not u.is_active or not u.company.is_active or request.company.pk!=u.company_id:raise PermissionDenied
    from apps.plateforme.models import InstalledModule
    statuses = ['ACTIVE'] if writing else ['ACTIVE', 'READ_ONLY']
    if not InstalledModule.objects.filter(company=request.company,code='ADMIN',status__in=statuses).exists():raise PermissionDenied
    if not u.has_priv(READ) or (writing and not u.has_priv(RESTORE)):raise PermissionDenied


def resource(request,key,writing=False):
    from apps.plateforme.models import InstalledModule
    _authorize(request,writing)
    item=registry().get(key)
    if item is None:raise Http404
    if not item.allowed(request,writing):raise PermissionDenied
    statuses=['ACTIVE'] if writing else ['ACTIVE','READ_ONLY']
    if not InstalledModule.objects.filter(company=request.company,code=item.module,status__in=statuses).exists():raise PermissionDenied
    return item


def available(request):
    from apps.plateforme.models import InstalledModule
    _authorize(request)
    live=set(InstalledModule.objects.filter(company=request.company,status__in=['ACTIVE','READ_ONLY']).values_list('code',flat=True))
    return sorted((r for r in registry().values() if r.module in live and r.allowed(request)),key=lambda r:(r.module,r.title,r.key))


def deleted_queryset(request,key):
    item=resource(request,key)
    if item.screen:
        qs=item.screen.get_queryset(request).all()
        where=qs.query.where
        if where.connector!='AND' or where.negated:raise PermissionDenied
        removed=[]
        for child in where.children:
            lhs=getattr(child,'lhs',None)
            if (getattr(child,'lookup_name',None)=='exact' and getattr(child,'rhs',None) is False
                and getattr(getattr(lhs,'target',None),'name',None)=='is_deleted'
                and getattr(lhs,'alias',None)==qs.query.base_table):removed.append(child)
        if not removed:raise PermissionDenied
        where.children=[c for c in where.children if c not in removed]
    else:
        qs=item.model.all_objects.all()
        if item.owner:qs=qs.filter(**{item.owner:request.user.pk})
        if key=='pay-items':
            from apps.transport.scope import scope
            qs=scope(qs,request,'contract__branch')
    return qs.filter(company=request.company,is_deleted=True)


def find(request,key,pk):
    qs=deleted_queryset(request,key)
    try:return qs.get(pk=pk)
    except (qs.model.DoesNotExist,ValueError,ValidationError):raise Http404


def revision(obj):return str(obj.version) if hasattr(obj,'version') else obj.updated_at.isoformat()

_AUDIT_FKS={'created_by','updated_by','validated_by','closed_by','uploaded_by','checked_by'}
_FINANCIAL={'accounting.entry','accounting.importbatch','treasury.operation','treasury.cashsession','payroll.payment',
 'payroll.loan','business.document','business.settlement','business.operation','ticketing.ticket','courier.baggage',
 'courier.parcel','hr.careermove','hr.transfer','hr.leaverequest','hr.absence','hr.suspension','hr.mission','hr.training'}


def _dependencies(obj):
    for f in obj._meta.concrete_fields:
        if not f.is_relation or f.name in _AUDIT_FKS:continue
        value=getattr(obj,f.attname)
        if value is None:continue
        target=f.remote_field.model._base_manager.filter(pk=value).first()
        if target is None or getattr(target,'is_deleted',False) or (hasattr(target,'company_id') and target.company_id!=obj.company_id):
            raise BusinessError('RECYCLE_DEPENDENCY',name=str(f.verbose_name))
    for f in obj._meta.many_to_many:
        target=f.remote_field.model
        if not any(x.name=='is_deleted' for x in target._meta.concrete_fields):continue
        ids=f.remote_field.through._base_manager.filter(**{f.m2m_field_name()+'_id':obj.pk}).values_list(f.m2m_reverse_field_name()+'_id',flat=True)
        if target._base_manager.filter(pk__in=ids).filter(Q(is_deleted=True)|~Q(company_id=obj.company_id)).exists():
            raise BusinessError('RECYCLE_DEPENDENCY',name=str(f.verbose_name))


def _prepare(request,item,obj):
    from apps.sync.guard import _readonly_here
    label=obj._meta.label_lower
    if _readonly_here(label):raise PermissionDenied
    if label=='plateforme.installedmodule':raise BusinessError('RECYCLE_MODULE')
    if label=='espace.contact':
        from apps.espace.services import can_edit_contact
        if not can_edit_contact(request.user,obj):raise PermissionDenied
    if label=='iam.user':
        from apps.iam.services.users import _protect_operator_identity
        _protect_operator_identity(obj,request.user)
        if not request.user.has_priv('ADMIN.utilisateurs.edit') or (obj.is_superuser and not request.user.is_superuser):raise PermissionDenied
        if '~' in obj.username or obj.work_email.startswith('deleted+'):raise BusinessError('RECYCLE_LEGACY_USER')
        if item.model.all_objects.exclude(pk=obj.pk).filter(Q(username__iexact=obj.username)|Q(work_email__iexact=obj.work_email)).exists():raise BusinessError('RECYCLE_CONFLICT')
        obj.status='INACTIVE';obj.must_change_password=True
    if label=='iam.profile':
        from apps.iam.services.privileges import effective,profile_tree,tree_codes
        if not request.user.has_priv('ADMIN.profils.edit_privileges'):raise PermissionDenied
        if not request.user.is_superuser and (obj.name=='ADMINISTRATEUR' or tree_codes(profile_tree(obj))-effective(request.user)):raise PermissionDenied
        obj.status='INACTIVE'
    if label in _FINANCIAL and item.screen:
        ok,_=item.screen.can_delete(obj)
        if not ok:raise BusinessError('RECYCLE_FINANCIAL')
    if obj._meta.app_label in ('hr','payroll'):
        from apps.payroll.models import PayPeriod
        period=getattr(obj,'pay_period','') or (getattr(obj,'period','') if isinstance(getattr(obj,'period',''),str) else '')
        if period and PayPeriod.objects.filter(company=obj.company,period=period,status='CLOSED').exists():raise BusinessError('PERIOD_CLOSED',periode=period)
    if label in ('accounting.entry','accounting.importbatch'):
        year=getattr(obj,'fiscal_year',None)
        if year and year.status!='OPEN':raise BusinessError('YEAR_CLOSED')
        if label=='accounting.importbatch':
            from apps.accounting.models import FiscalYear
            if FiscalYear.objects.filter(company=obj.company,status='CLOSED',start_date__lte=obj.period_to,end_date__gte=obj.period_from).exists():raise BusinessError('YEAR_CLOSED')
        if label=='accounting.entry' and obj.system_kind:raise BusinessError('RECYCLE_FINANCIAL')
    if label=='accounting.fiscalyear':
        from apps.accounting.models import FiscalYear
        if FiscalYear.objects.filter(company=obj.company,start_date__lte=obj.end_date,end_date__gte=obj.start_date).exclude(pk=obj.pk).exclude(status='CANCELLED').exists():raise BusinessError('RECYCLE_CONFLICT')
    _dependencies(obj)
    obj.is_deleted=False
    if hasattr(obj,'deleted_at'):obj.deleted_at=None
    try:obj.full_clean(validate_constraints=False)
    except ValidationError as exc:raise BusinessError('RECYCLE_INVALID',detail=' ; '.join(exc.messages)) from exc
    clash=_constraint_clash(obj)
    if clash:raise BusinessError('RECYCLE_CONFLICT_FIELDS',fields=clash)
    return obj


def _constraint_clash(obj):
    """Name the value an active record already uses, instead of the database constraint (QA DEF-16)."""
    from django.db.models import UniqueConstraint
    for constraint in obj._meta.constraints:
        try:constraint.validate(type(obj),obj)
        except ValidationError:
            if not isinstance(constraint,UniqueConstraint) or not constraint.fields:return 'Une référence unique'
            names=[name for name in constraint.fields if name!='company'] or list(constraint.fields)
            parts=[]
            for name in names:
                field=obj._meta.get_field(name)
                value=getattr(obj,field.attname if field.is_relation else name)
                shown=str(getattr(obj,name)) if field.is_relation else str(value)
                parts.append(f"{str(field.verbose_name).capitalize()} « {shown} »")
            return ', '.join(parts)
    return ''


def blocker(request,key,obj):
    try:_prepare(request,resource(request,key,writing=True),copy(obj))
    except PermissionDenied:return 'Vous ne disposez pas des droits nécessaires pour restaurer cette fiche.'
    except BusinessError as exc:return exc.message
    return ''


@transaction.atomic
def _restore(request,key,pk,reason,expected_version):
    item=resource(request,key,writing=True)
    if not (reason or '').strip() or len(reason.strip())>500:raise BusinessError('RECYCLE_REASON')
    from apps.core.models import Company
    Company.objects.select_for_update().get(pk=request.company.pk)
    find(request,key,pk)
    try:obj=item.model._base_manager.select_for_update().get(pk=pk,company=request.company,is_deleted=True)
    except item.model.DoesNotExist:raise Http404
    if not deleted_queryset(request,key).filter(pk=obj.pk).exists():raise Http404
    if str(expected_version)!=revision(obj):raise BusinessError('RECYCLE_CHANGED')
    _prepare(request,item,obj)
    with context.acting_as(request.user,request.company):
        obj.save()
        if obj._meta.label_lower=='iam.user':
            from apps.iam.services.sessions import end_user_sessions
            end_user_sessions(obj,'ACCOUNT_DISABLED')
            from django.utils import timezone
            obj.reset_tokens.filter(used_at__isnull=True).update(used_at=timezone.now())
        from apps.audit.services import emit
        event=emit(item.module,'corbeille','restore',obj=obj,user=request.user,company=request.company,
            label='Restauration · '+str(obj)[:130],params={'reason':reason.strip(),'resource':key},force=True)
        if event is None:raise BusinessError('RECYCLE_AUDIT')
    return obj


def restore(request,key,pk,*,reason,expected_version):
    try:return _restore(request,key,pk,reason,expected_version)
    except IntegrityError as exc:raise BusinessError('RECYCLE_CONFLICT') from exc
