"""Administrator evidence export and inspection; never operational activation."""
from django import forms
from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_http_methods
from apps.iam.decorators import require_priv
from apps.core.models import Branch
from apps.core.errors import BusinessError
from apps.audit.services import emit
from apps.dataio import portability as service
from apps.dataio.models import PortabilityArchive


class ExportForm(forms.Form):
    modules=forms.MultipleChoiceField(label='Modules',choices=[('ACCOUNTING','Comptabilité'),('BUSINESS','Commerce'),('BOOKING','Transport'),('HRPAYROLL','Ressources humaines et paie')],widget=forms.CheckboxSelectMultiple)
    branch=forms.ModelChoiceField(label='Agence',queryset=Branch.objects.none(),required=False,empty_label='Toutes les agences')
    limit=forms.IntegerField(label='Fiches par page',initial=1000,min_value=1,max_value=10000)
    cursor=forms.CharField(label='Curseur de continuation',required=False,max_length=4096,widget=forms.Textarea(attrs={'rows':2}))
    def __init__(self,*args,company,**kwargs):
        super().__init__(*args,**kwargs);self.fields['branch'].queryset=Branch.objects.filter(company=company)
        for name,field in self.fields.items():
            if name!='modules':field.widget.attrs['class']='in'


class InspectForm(forms.Form):
    bundle=forms.FileField(label='Archive ZIP')


@require_priv('ADMIN.routines.export_data','ADMIN.historique.export')
@require_http_methods(['GET','POST'])
def dashboard(request):
    service.authorize(request.company,request.user)
    exporting=request.method=='POST' and request.POST.get('action')=='export'
    inspecting=request.method=='POST' and request.POST.get('action')=='inspect'
    form=ExportForm(request.POST if exporting else None,company=request.company)
    upload=InspectForm(request.POST if inspecting else None,request.FILES if inspecting else None)
    status=200
    try:
        if exporting and form.is_valid():
            values=form.cleaned_data
            data=service.export_bundle(request.company,request.user,values['modules'],values['branch'],values['limit'],values['cursor'])
            response=HttpResponse(data,content_type='application/zip')
            response['Content-Disposition']='attachment; filename="brainstore-portability.zip"'
            response['Cache-Control']='no-store';return response
        if inspecting and upload.is_valid():
            file=upload.cleaned_data['bundle']
            if file.size>service.MAX_BYTES:raise BusinessError('BUNDLE_LIMIT')
            receipt=service.stage_bundle(request.company,request.user,file.read(service.MAX_BYTES+1))
            return redirect('dataio:portability')
        if request.method=='POST':status=422
    except BusinessError as error:
        (form if exporting else upload).add_error(None,error.message);status=422
    return render(request,'dataio/portability.html',{'form':form,'upload':upload,
        'receipts':PortabilityArchive.objects.filter(company=request.company).select_related('created_by')[:50]},status=status)


@require_priv('ADMIN.routines.export_data','ADMIN.historique.export')
@require_http_methods(['GET'])
def download(request,pk):
    receipt=get_object_or_404(PortabilityArchive,pk=pk,company=request.company)
    data=service.read_bundle(receipt,request.user)
    event=emit('ADMIN','portabilite','export',obj=receipt,company=request.company,user=request.user,force=True,
               label='Téléchargement de l’archive de contrôle',params={'checksum':receipt.checksum})
    if event is None:raise BusinessError('EXPORT_AUDIT')
    response=HttpResponse(data,content_type='application/zip')
    response['Content-Disposition']='attachment; filename="brainstore-inspection.zip"'
    response['Cache-Control']='no-store';return response
