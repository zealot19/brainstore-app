"""Authorized issuance and retrieval using the existing vendor licence service."""
from datetime import timedelta
from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from apps.core.crypto import decrypt
from apps.core.errors import BusinessError
from apps.plateforme.models import InstalledModule
from apps.plateforme.services import bundled, licences
from apps.agency.models import BranchModuleLicence
from .authorization import require_general_admin
from . import db


class GenerateLicenceForm(forms.Form):
    module=forms.ChoiceField(label="Module")
    expires_on=forms.DateField(label="Date d’expiration",widget=forms.DateInput(format="%Y-%m-%d",attrs={"type":"date"}))
    max_users=forms.IntegerField(label="Utilisateurs maximum",min_value=0,max_value=1023,required=False,initial=0,
                                 help_text="0 = illimité")
    max_branches=forms.IntegerField(label="Agences maximum",min_value=0,max_value=255,required=False,initial=0,
                                    help_text="0 = illimité")

    def __init__(self,*args,rows,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['module'].choices=[(row['code'],row['name']) for row in rows if row['code']!='ADMIN']
        for field in self.fields.values():field.widget.attrs['class']='in'

    def clean_expires_on(self):
        value=self.cleaned_data['expires_on']
        if value<timezone.localdate():raise forms.ValidationError("Choisissez aujourd’hui ou une date future.")
        if value>licences.EPOCH+timedelta(days=65535):raise forms.ValidationError("Cette date dépasse la durée prise en charge.")
        return value


def generate_company_licence(actor,tenant_id,data,branch_id=None):
    from .company_admin import selected_company,selected_branch,_audit
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company),db.atomic():
        branch=selected_branch(company,branch_id)
        form=GenerateLicenceForm(data,rows=bundled.catalogue(company,branch))
        if not form.is_valid():raise ValidationError(form.errors.get_json_data())
        values=form.cleaned_data
        code=licences.issue(company.code,values['module'],values['expires_on'],
                            values['max_users'] or 0,values['max_branches'] or 0)
        if branch:
            bundled.activate_branch_module(company,branch,values['module'],code)
        else:
            bundled.activate_company_module(company,values['module'],code)
        module=InstalledModule.objects.get(company=company,code=values['module'])
        _audit(company,actor,tenant,'company_licence_generate',module)
        return code


def saved_company_licences(actor,tenant_id,branch_id=None):
    from .company_admin import selected_company,selected_branch,_audit
    require_general_admin(actor)
    with selected_company(actor,tenant_id) as (tenant,company):
        branch=selected_branch(company,branch_id)
        if branch:
            stored={row.code:row.licence_key_enc for row in BranchModuleLicence.objects.filter(branch=branch)}
        else:
            stored={row.code:row.licence_key_enc for row in InstalledModule.objects.filter(company=company)}
        rows=bundled.catalogue(company,branch)
        shared=[f"{tenant.name} · {company.code}"+(f" · {branch.name}" if branch else "")]
        disclosed=False
        for row in rows:
            row.update(licence_code='',expires_on=None,max_users=None,max_branches=None,expired=False)
            if row['code']=='ADMIN':
                # Administration is free; its permanent code is the software
                # licence an offline agency installation asks for at pairing.
                code=licences.issue(company.code,'ADMIN')
                row.update(licence_code=code)
                shared.append(f"{row['name']} (logiciel d’agence hors ligne) : {code} — permanente")
                disclosed=True
                continue
            code=decrypt(stored.get(row['code']))
            if not code:continue
            try:info=licences.decode(code,company.code,row['code'])
            except BusinessError:continue
            row.update(info,licence_code=code,expired=bool(info['expires_on'] and info['expires_on']<timezone.localdate()))
            expiry=info['expires_on'].strftime('%d/%m/%Y') if info['expires_on'] else 'permanente'
            shared.append(f"{row['name']} : {code} — expiration {expiry}")
            disclosed=True
        # Retrieval is audited without copying licence material into the audit log.
        if disclosed:_audit(company,actor,tenant,'company_licence_view',branch)
        return {'issued_licences':rows,'licence_share_text':'\n'.join(shared) if disclosed else ''}
