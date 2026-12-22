"""Explicit General Administrator operations; no employee impersonation."""
from contextlib import contextmanager
from django import forms
from django.core.exceptions import PermissionDenied, ValidationError
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from apps.core import context
from apps.core.models import Branch, Company, CompanyOwnership
from apps.core.errors import BusinessError
from apps.plateforme.models import InstalledModule
from apps.plateforme.services import licences, modules
from .authorization import require_general_admin
from .context import TenantScope, tenant_scope, current_scope
from .databases import register_database
from .models import Tenant
from .capture import company_operation
from . import db
from .control_views import general_only


class AgencyForm(forms.Form):
    code=forms.RegexField(label="Code de l'agence", regex=r'^[A-Z0-9_-]{1,12}$')
    name=forms.CharField(label="Nom de l'agence",max_length=80)
    city=forms.CharField(label='Ville',max_length=60)


class PackageForm(forms.Form):
    package=forms.FileField(label="Paquet module signé par l’éditeur (.zip)")


class LicenceForm(forms.Form):
    module=forms.ChoiceField(label='Module',choices=[])
    licence_code=forms.CharField(label="Code de licence fourni par l’éditeur",max_length=100,
                                widget=forms.PasswordInput(render_value=False))

    def __init__(self,*args,company,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values():field.widget.attrs['class']='in'
        self.fields['module'].choices=[(m.code,m.display_name) for m in InstalledModule.objects.filter(
            company=company).exclude(code='ADMIN').exclude(status=InstalledModule.UNINSTALLED)]


@contextmanager
def selected_company(actor, tenant_id):
    require_general_admin(actor)
    tenant=Tenant.objects.get(pk=tenant_id,status=Tenant.Status.READY)
    alias=register_database(tenant)
    with tenant_scope(TenantScope(tenant.pk,tenant.slug,alias)), context.acting_as(None,None), company_operation():
        company=Company.objects.get(pk=tenant.company_id,is_active=True)
        with context.acting_as(None,company):
            yield tenant,company


def _audit(company,actor,tenant,action,obj=None):
    from apps.audit.services import emit
    if emit('ADMIN',action,'create' if action=='company_agency_create' else 'attrib',company=company,
            obj=obj,security=True,params={'global_actor_id':str(actor.pk),'tenant_id':str(tenant.pk)},
            label='Administration explicite de l’entreprise') is None:
        raise ValidationError('Audit indisponible ; opération annulée.')


def create_agency(actor,tenant_id,data):
    require_general_admin(actor)
    form=AgencyForm(data)
    if not form.is_valid():
        raise ValidationError('Informations d’agence invalides.')
    with selected_company(actor,tenant_id) as (tenant,company),db.atomic():
        agency=Branch(company=company,**form.cleaned_data)
        agency.full_clean()
        from apps.core.services.references import save_branch
        save_branch(agency,is_new=True)
        _audit(company,actor,tenant,'company_agency_create',agency)
        return agency


def _assign(company,module_code,key,user=None):
    module=InstalledModule.objects.select_for_update().get(company=company,code=module_code)
    if module.code=='ADMIN' or module.status in (InstalledModule.UNINSTALLED,InstalledModule.MAINTENANCE):
        raise ValidationError('Installer un module commercial vérifié avant attribution.')
    info=licences.decode(key,company.code,module.code)
    if info['expires_on'] is not None and info['expires_on'] < timezone.localdate():
        raise ValidationError('Licence expirée.')
    return modules.renew_licence(module,key,user)


def assign_company_licence(actor,tenant_id,module_code,key):
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company),db.atomic():
        info=_assign(company,module_code,key)
        _audit(company,actor,tenant,'company_licence_assign')
        return info


def install_company_module(actor,tenant_id,uploaded):
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company):
        from apps.plateforme.services.entitlements import BUSINESS_MODULES
        manifest=modules.read_package(uploaded.read())
        if manifest['code'] not in BUSINESS_MODULES:
            raise ValidationError('Paquet commercial pris en charge requis.')
        uploaded.seek(0)
        job,module=modules.install_package(company,uploaded,None)
        with db.atomic():
            _audit(company,actor,tenant,'company_module_install',module)
        return job,module


def is_company_owner(user,company):
    from .support import current_support
    scope=current_scope()
    return bool(scope and scope.mode=='tenant' and current_support() is None and user and user.is_active
                and user._state.db==scope.database and user.company_id==company.pk
                and CompanyOwnership.objects.filter(company=company,owner_id=user.pk).exists())


@general_only
def manage(request,pk):
    tenant=get_object_or_404(Tenant,pk=pk,status=Tenant.Status.READY)
    package_form=PackageForm(request.POST if request.method=='POST' and request.POST.get('action')=='package' else None,request.FILES if request.method=='POST' else None)
    agency_form=AgencyForm(request.POST if request.method=='POST' and request.POST.get('action')=='agency' else None)
    with selected_company(request.user,tenant.pk) as (_,company):
        licence_form=LicenceForm(request.POST if request.method=='POST' and request.POST.get('action')=='licence' else None,company=company)
        agencies=list(Branch.objects.filter(company=company))
        installed=list(InstalledModule.objects.filter(company=company))
        from apps.plateforme.services.entitlements import cloud_module_status
        entitlement_status=cloud_module_status(company.pk,installed)
        for module in installed:module.licence_is_valid=entitlement_status.get(module.code)==InstalledModule.ACTIVE
    if request.method=='POST':
        try:
            if request.POST.get('action')=='package' and package_form.is_valid():
                install_company_module(request.user,tenant.pk,package_form.cleaned_data['package'])
            elif request.POST.get('action')=='agency' and agency_form.is_valid():
                create_agency(request.user,tenant.pk,agency_form.cleaned_data)
            elif request.POST.get('action')=='licence' and licence_form.is_valid():
                assign_company_licence(request.user,tenant.pk,licence_form.cleaned_data['module'],licence_form.cleaned_data['licence_code'])
            else:
                raise ValidationError('Vérifiez les champs du formulaire.')
        except (BusinessError,ValidationError,InstalledModule.DoesNotExist):
            messages.error(request,'Opération refusée : vérifiez les données, le module et la licence éditeur valide pour cette entreprise.')
        else:
            messages.success(request,'Opération enregistrée pour cette entreprise.')
            return redirect('platform-company-manage',pk=tenant.pk)
    return render(request,'tenancy/company_manage.html',locals())


def owner_licences(request):
    company=getattr(request,'company',None)
    if company is None or not is_company_owner(getattr(request,'user',None),company):
        raise PermissionDenied
    form=LicenceForm(request.POST if request.method=='POST' else None,company=company)
    if request.method=='POST' and form.is_valid():
        try:
            with db.atomic():
                _assign(company,form.cleaned_data['module'],form.cleaned_data['licence_code'],request.user)
        except (BusinessError,ValidationError,InstalledModule.DoesNotExist):
            form.add_error(None,'Licence refusée : vérifiez entreprise, module et date de validité.')
        else:
            messages.success(request,'Licence enregistrée.')
            return redirect(request.path)
    return render(request,'tenancy/owner_licences.html',{'form':form})
