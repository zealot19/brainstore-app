"""User-owned branch-server drafts and durable checkout lookup."""
import re
import uuid
from apps.tenancy import db as transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from apps.core.models import Draft
from apps.core.errors import BusinessError
from apps.treasury.models import Treasury
from apps.business.models import PosCheckout
from apps.business.services import D
from apps.iam.decorators import require_priv
from apps.transport.scope import all_branches


def desks(company,user):
    qs=Treasury.objects.filter(company=company,kind='CASH',active=True,use_sale=True).order_by('code')
    if not all_branches(user):qs=qs.filter(branch__in=user.branches.all())
    return [desk for desk in qs if user.is_superuser or not desk.managers.exists() or desk.managers.filter(pk=user.pk).exists()]


def draft_for(company,user,desk):
    identity=uuid.uuid5(uuid.NAMESPACE_URL,f'brainstore-pos:{company.pk}:{user.pk}:{desk.pk}')
    draft,_=Draft.objects.get_or_create(pk=identity,company=company,user=user,screen='business.pos',object_id=desk.pk,
        defaults={'data':{'_request_key':uuid.uuid4().hex,'ref':[],'qty':[],'mode':'CASH'}})
    return draft


@require_priv('BUSINESS.point_de_vente.sell')
@require_http_methods(['GET','POST'])
@transaction.atomic
def draft_view(request):
    values=request.POST if request.method=='POST' else request.GET
    desk=next((item for item in desks(request.company,request.user) if str(item.pk)==values.get('desk')),None)
    if desk is None:return JsonResponse({'message':'Caisse non autorisée.'},status=404)
    if request.method=='GET':
        attempt=PosCheckout.objects.filter(company=request.company,user=request.user,treasury=desk,request_key=values.get('key','')).select_related('document').first()
        return JsonResponse({'completed':bool(attempt and attempt.document_id),'document':str(attempt.document_id) if attempt else None,
            'number':attempt.document.number if attempt and attempt.document_id else None})
    # Serialize draft changes with checkout so a delayed autosave cannot overwrite completion.
    from apps.core.models import Company
    Company.objects.select_for_update(no_key=True).get(pk=request.company.pk)
    if values.get('action')=='new':
        draft=draft_for(request.company,request.user,desk)
        draft.data={'_request_key':uuid.uuid4().hex,'ref':[],'qty':[],'mode':'CASH'}
    else:
        key=values.get('_request_key','')
        if not re.fullmatch(r'[A-Za-z0-9_-]{8,64}',key):return JsonResponse({'message':'Référence invalide.'},status=422)
        draft=Draft.objects.filter(company=request.company,user=request.user,screen='business.pos',object_id=desk.pk).first()
        if (draft and draft.data.get('_request_key')!=key) or PosCheckout.objects.filter(company=request.company,request_key=key).exists():
            return JsonResponse({'message':'Cette vente est terminée ou a changé. Rechargez son résultat avant une nouvelle vente.'},status=409)
        if draft is None:draft=draft_for(request.company,request.user,desk)
        refs=values.getlist('ref');qty=values.getlist('qty')
        if len(refs)>100 or len(refs)!=len(qty) or any(len(ref)>80 for ref in refs):return JsonResponse({'message':'Panier invalide.'},status=422)
        try:
            if any(D(number)<=0 for number in qty):raise BusinessError('POS_EMPTY')
        except BusinessError as error:return JsonResponse({'message':error.message},status=422)
        data={key:values.get(key,'')[:200] for key in ['customer','mode','received','transport','delivery','_request_key']}
        data.update(ref=refs,qty=qty);draft.data=data
    draft.updated_at=timezone.now();draft.save(update_fields=['data','updated_at'])
    return JsonResponse({'saved':True,'key':draft.data['_request_key'],'saved_at':draft.updated_at.isoformat()})
