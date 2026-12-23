import io
import json
import zipfile
from pathlib import Path
from django.conf import settings
from django.http import HttpResponse, JsonResponse, FileResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET
from apps.documents.print_forms import PrintSettingsForm
from apps.documents.printing import PRINT_DOCUMENTS, print_config, print_settings, printable_document
from apps.iam.decorators import require_priv
from apps.ui.crud import is_fetch


@require_GET
@require_priv('ADMIN.modeles.read','BOOKING.vente.sell','BOOKING.bagages.read','BOOKING.colis.read', any_of=True)
def workstation(request):
    return render(request,'documents/workstation.html',{'documents':PRINT_DOCUMENTS.items()})


@require_GET
@require_priv('ADMIN.modeles.read','BOOKING.vente.sell','BOOKING.bagages.read','BOOKING.colis.read',
              'BOOKING.statistique.read','BOOKING.sessions.read', any_of=True)
def configuration(request):
    return JsonResponse(print_config(request.company))


@require_priv('ADMIN.modeles.read')
def appearance(request):
    obj = print_settings(request.company)
    can_edit = request.user.has_priv('ADMIN.modeles.edit')
    if request.method == 'POST':
        from django.core.exceptions import PermissionDenied
        if not can_edit:
            raise PermissionDenied
        data = request.POST.copy()
        if any(name.startswith('paper.') for name in data):
            data['paper_sizes'] = json.dumps({code:{axis:data.get(f'paper.{code}.{axis}','') for axis in ('width','height')}
                for code in PRINT_DOCUMENTS if f'paper.{code}.width' in data})
        if 'agency_name' in data:
            data['agencies'] = json.dumps([{'name':name,'address':address,'phone':phone} for name,address,phone in
                zip(data.getlist('agency_name'),data.getlist('agency_address'),data.getlist('agency_phone')) if name.strip()])
        elif any(name.startswith('paper.') for name in data):
            data['agencies'] = '[]'
        form = PrintSettingsForm(data, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            from apps.audit.services import emit
            emit('ADMIN','modeles','edit',label='Configuration des documents et formats papier')
            if is_fetch(request):
                return JsonResponse({'toast':'Configuration enregistrée'})
        else:
            return render(request,'documents/print_settings.html',settings_context(request,form,can_edit),status=400)
    else:
        form = PrintSettingsForm(instance=obj)
    return render(request,'documents/print_settings.html',settings_context(request,form,can_edit))


def settings_context(request,form,can_edit):
    from apps.documents.printing import DEFAULT_PAPER
    sizes = form.instance.paper_sizes or {}
    rows=[]
    for code,label in PRINT_DOCUMENTS.items():
        size=sizes.get(code,DEFAULT_PAPER.get(code,{'width':210,'height':297}))
        rows.append({'code':code,'label':label,**size})
    return {'form':form,'can_edit':can_edit,'documents':PRINT_DOCUMENTS.items(),'paper_rows':rows}


@require_GET
@require_priv('ADMIN.modeles.read','BOOKING.vente.sell','BOOKING.bagages.read','BOOKING.colis.read',any_of=True)
def helper_download(request):
    archive=io.BytesIO()
    root=Path(settings.BASE_DIR)/'tools/print-helper'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as output:
        for name in ('print_helper.py','README.md','start-print-agent.bat'):
            output.write(root/name,name)
    archive.seek(0)
    return FileResponse(archive,as_attachment=True,filename='brainstore-print-agent.zip')


@require_GET
def document(request, code, pk):
    from django.contrib.auth.views import redirect_to_login
    if not request.user.is_authenticated:
        return redirect_to_login(request.path)
    return HttpResponse(printable_document(request,code,pk),content_type='text/html; charset=utf-8')


def _layout_draft(request,spec):
    """An inactive HTML layout already started for this document (reused instead of creating another)."""
    from apps.documents.models import DocumentTemplate
    return DocumentTemplate.objects.filter(company=request.company,module_code=spec.module,doc_type=spec.doc_type,
        is_active=False,branch__isnull=True).order_by('-updated_at').first()


@require_priv('ADMIN.modeles.read')
def html_layouts(request):
    from django.core.exceptions import PermissionDenied
    from apps.tenancy import db as transaction
    from apps.documents.layouts import LAYOUTS,template_for,starter_html
    from apps.documents.models import DocumentTemplate
    from apps.documents.services import save_template
    from apps.plateforme.models import InstalledModule
    from django.urls import reverse
    installed=set(InstalledModule.objects.filter(company=request.company).exclude(status=InstalledModule.UNINSTALLED).values_list('code',flat=True))
    specs=[s for s in LAYOUTS.values() if s.module in installed]
    if request.method=='POST':
        if not request.user.has_priv('ADMIN.modeles.create') or not request.user.has_priv('ADMIN.modeles.edit_file'):raise PermissionDenied
        code=request.POST.get('code');spec=LAYOUTS.get(code)
        if spec is None or spec.module not in installed:
            from django.http import Http404
            raise Http404
        with transaction.atomic():
            tpl=template_for(request,code,fallback=False) or _layout_draft(request,spec)
            if tpl is None:
                # Inactive until saved in the editor: opening the editor must not replace the standard document.
                tpl=DocumentTemplate(company=request.company,module_code=spec.module,doc_type=spec.doc_type,is_active=False,
                    label=spec.label+' — HTML',source=starter_html(code),
                    params=f'largeur_mm={spec.width};hauteur_mm={spec.height};marges=4',
                    width_px=round(spec.width*96/25.4),height_px=round((spec.height or 297)*96/25.4))
                save_template(tpl,True,request.user)
        return redirect(reverse('conf-modeles-source',args=[tpl.pk]))
    cards=[{'spec':s,'template':template_for(request,s.key,fallback=False) or _layout_draft(request,s)} for s in specs]
    return render(request,'documents/html_layouts.html',{'cards':cards,'can_create':request.user.has_priv('ADMIN.modeles.create') and request.user.has_priv('ADMIN.modeles.edit_file'),
        'can_edit':request.user.has_priv('ADMIN.modeles.edit_file')})
