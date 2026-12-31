"""Explicit General Administrator operations; no employee impersonation."""
from contextlib import contextmanager
from django import forms
from django.core.exceptions import PermissionDenied, ValidationError
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from urllib.parse import urlencode
from django.http import Http404
from django.urls import reverse
from apps.core import context
from apps.core.models import Branch, Company, CompanyOwnership
from apps.core.errors import BusinessError
from apps.plateforme.services import bundled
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


class LicenceForm(forms.Form):
    module = forms.ChoiceField(label='Module')
    licence_code = forms.CharField(label='Licence du module', max_length=100,
                                   widget=forms.PasswordInput(render_value=False))

    def __init__(self, *args, rows, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['module'].choices = [(row['code'], row['name']) for row in rows if row['code'] != 'ADMIN']
        for field in self.fields.values():
            field.widget.attrs['class'] = 'in'


def selected_branch(company, branch_id):
    if not branch_id:
        return None
    try:
        return get_object_or_404(Branch, company=company, pk=branch_id)
    except ValidationError as exc:
        raise Http404 from exc


def licence_context(request, company):
    branch = selected_branch(company, request.GET.get('agency'))
    rows = bundled.catalogue(company, branch)
    form = LicenceForm(request.POST if request.method == 'POST' and request.POST.get('action') == 'licence' else None,
                       rows=rows, initial={'module': request.GET.get('module')})
    return {'agency': branch, 'agencies': list(Branch.objects.filter(company=company).order_by('name')),
            'catalogue': list(rows), 'licence_form': form}


def scope_redirect(path, branch):
    return redirect(path + ('?' + urlencode({'agency': str(branch.pk)}) if branch else ''))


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
        if Branch.objects.filter(company=company, code=agency.code).exists():
            raise BusinessError("BRANCH_EXISTS", field="code")
        agency.full_clean()
        from apps.core.services.references import save_branch
        save_branch(agency,is_new=True)
        _audit(company,actor,tenant,'company_agency_create',agency)
        return agency


def assign_company_licence(actor,tenant_id,module_code,key,branch_id=None):
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company),db.atomic():
        branch = selected_branch(company, branch_id)
        if branch:
            info = bundled.activate_branch_module(company, branch, module_code, key)
        else:
            info = bundled.activate_company_module(company, module_code, key)
        _audit(company,actor,tenant,'company_licence_assign',branch)
        return info


def set_company_mfa(actor,tenant_id,required):
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company),db.atomic():
        current=company.settings
        current.require_mfa=bool(required)
        current.save(update_fields=['require_mfa'])
        _audit(company,actor,tenant,'company_mfa_on' if current.require_mfa else 'company_mfa_off')


def is_company_owner(user,company):
    from .support import current_support
    scope=current_scope()
    return bool(scope and scope.mode=='tenant' and current_support() is None and user and user.is_active
                and user._state.db==scope.database and user.company_id==company.pk
                and CompanyOwnership.objects.filter(company=company,owner_id=user.pk).exists())


@general_only
def manage(request,pk):
    tenant=get_object_or_404(Tenant,pk=pk,status=Tenant.Status.READY)
    action = request.POST.get('action')
    agency_form = AgencyForm(request.POST if action == 'agency' else None)
    with selected_company(request.user,tenant.pk) as (_,company):
        page = licence_context(request, company)
        page['mfa_required'] = company.settings.require_mfa
    from .licence_issuance import GenerateLicenceForm,generate_company_licence,saved_company_licences
    generation_form=GenerateLicenceForm(request.POST if action=='generate_licence' else None,rows=page['catalogue'])
    if request.method == 'POST':
        form = page['licence_form']
        try:
            if action == 'mfa':
                set_company_mfa(request.user, tenant.pk, request.POST.get('required') == '1')
            elif action == 'agency' and agency_form.is_valid():
                create_agency(request.user,tenant.pk,agency_form.cleaned_data)
            elif action == 'generate_licence' and generation_form.is_valid():
                generate_company_licence(request.user,tenant.pk,generation_form.cleaned_data,
                                         getattr(page['agency'],'pk',None))
            elif action == 'licence' and form.is_valid():
                assign_company_licence(request.user, tenant.pk, form.cleaned_data['module'],
                                       form.cleaned_data['licence_code'], getattr(page['agency'], 'pk', None))
            else:
                raise ValidationError('Vérifiez les champs du formulaire.')
        except BusinessError as error:
            if action == "agency" and error.code == "BRANCH_EXISTS":
                agency_form.add_error("code", "Ce code est déjà utilisé par une agence de cette entreprise.")
            else:
                messages.error(request, str(error))
        except ValidationError:
            messages.error(request,'Opération refusée. Vérifiez les données et la licence.')
        else:
            messages.success(request,'Opération enregistrée.')
            response=scope_redirect(reverse('platform-company-manage', kwargs={'pk':tenant.pk}), page['agency'])
            response['Cache-Control']='private, no-store'
            return response
    page.update(saved_company_licences(request.user,tenant.pk,getattr(page['agency'],'pk',None)))
    response=render(request,'tenancy/company_manage.html',dict(page,tenant=tenant,agency_form=agency_form,
                    generation_form=generation_form))
    response['Cache-Control']='private, no-store'
    response['Referrer-Policy']='same-origin'
    return response


@login_required(login_url="iam:login")
def owner_licences(request):
    company=getattr(request,'company',None)
    if company is None or not is_company_owner(getattr(request,'user',None),company):
        raise PermissionDenied
    page = licence_context(request, company)
    form = page['licence_form']
    if request.method == 'POST' and form.is_valid():
        code, key = form.cleaned_data['module'], form.cleaned_data['licence_code']
        try:
            with db.atomic():
                if page['agency']:
                    bundled.activate_branch_module(company, page['agency'], code, key, user=request.user)
                else:
                    bundled.activate_company_module(company, code, key, user=request.user)
        except (BusinessError, ValidationError):
            form.add_error(None,'Licence refusée. Vérifiez l’entreprise, le module et la date de validité.')
        else:
            messages.success(request,'Licence enregistrée.')
            return scope_redirect(request.path, page['agency'])
    return render(request,'tenancy/owner_licences.html',page)
