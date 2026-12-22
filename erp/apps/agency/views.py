"""Separate browser approvals from proof-authenticated machine enrollment."""
import hashlib
import json
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.cache import cache
from django.core.exceptions import PermissionDenied,ValidationError
from django.db.models import Q
from django.http import Http404,JsonResponse
from django.shortcuts import get_object_or_404,redirect,render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.debug import sensitive_post_parameters,sensitive_variables
from django.views.decorators.http import require_POST
from apps.core.models import Branch,CompanyOwnership
from .forms import PairingForm,InstallationActionForm
from .models import AgencyInstallation
from . import pairing


def private(response):
    response["Cache-Control"]="private, no-store"
    response["Referrer-Policy"]="same-origin"
    response["X-Content-Type-Options"]="nosniff"
    return response


def _branches(request):
    try:pairing.authorize(request.user,request.user.company,privilege="read")
    except PermissionDenied:pairing.authorize(request.user,request.user.company)
    branches=Branch.objects.filter(company=request.user.company,is_deleted=False)
    if not CompanyOwnership.objects.filter(company=request.user.company,owner=request.user).exists():
        branches=branches.filter(Q(users=request.user)|Q(pk=request.user.default_branch_id)).distinct()
    return branches.order_by("code")


@login_required
@sensitive_post_parameters("password")
def installations(request):
    branches=_branches(request)
    form=PairingForm(request.POST if request.method=="POST" else None,request=request,branches=branches.filter(status="ACTIVE"))
    if request.method=="POST" and form.is_valid():
        pairing.authorize(request.user,request.user.company,form.cleaned_data["branch"])
        try:
            offer=pairing.issue_pairing(request.user.company,form.cleaned_data["branch"],request.user,
                expires_minutes=form.cleaned_data["expires_minutes"],offline_hours=form.cleaned_data["offline_hours"],
                company_url=request.build_absolute_uri(request.company_prefix))
        except ValidationError as error:form.add_error(None,error)
        else:return private(render(request,"agency/pairing_offer.html",{"offer":offer}))
    devices=AgencyInstallation.objects.filter(company=request.user.company,branch__in=branches).select_related("branch","peer").order_by("-enrolled_at")
    return private(render(request,"agency/installations.html",{"form":form,"devices":devices}))


@login_required
@sensitive_post_parameters("password")
def installation_action(request,pk,operation):
    if operation not in {"rotate","revoke"}:raise Http404
    device=get_object_or_404(AgencyInstallation.objects.select_related("company","branch","peer"),pk=pk,company=request.user.company)
    pairing.authorize(request.user,request.user.company,device.branch)
    form=InstallationActionForm(request.POST if request.method=="POST" else None,request=request)
    if request.method=="POST" and form.is_valid():
        try:
            if operation=="rotate":
                offer=pairing.issue_rotation(device,request.user,reason=form.cleaned_data["reason"])
                return private(render(request,"agency/pairing_offer.html",{"offer":offer}))
            pairing.revoke_installation(device,request.user,reason=form.cleaned_data["reason"])
        except ValidationError as error:form.add_error(None,error)
        else:
            messages.success(request,"Installation révoquée. Conservez et réconciliez ses opérations non synchronisées avant remplacement.")
            return redirect("agency:installations")
    return private(render(request,"agency/installation_action.html",{"form":form,"device":device,"operation":operation}))


@csrf_exempt
@require_POST
@sensitive_post_parameters("code")
@sensitive_variables("data","enrollment")
def pair(request):
    key="agency:pair-attempt:"+hashlib.sha256(request.META.get("REMOTE_ADDR","").encode()).hexdigest()
    cache.add(key,0,900)
    try:attempts=cache.incr(key)
    except ValueError:attempts=1;cache.set(key,1,900)
    if attempts>20:return private(JsonResponse({"detail":"Trop de tentatives. Réessayez dans quinze minutes."},status=429))
    if len(request.body)>8192:return private(JsonResponse({"detail":"Requête trop volumineuse."},status=413))
    try:
        data=json.loads(request.body)
        if not isinstance(data,dict) or not {"company_url","code","node_identity"}<=set(data) or set(data)-{"company_url","code","node_identity","licence_code"}:raise ValidationError("Invalid enrollment request")
        expected=pairing._url(request.build_absolute_uri(request.company_prefix))
        if pairing._url(data["company_url"])!=expected:raise PermissionDenied
        if data.get("licence_code"):
            from apps.plateforme.services import licences
            from apps.plateforme.models import InstalledModule
            from apps.core.models import Company
            from apps.core.errors import BusinessError
            from django.utils import timezone
            company=Company.objects.get(is_active=True)
            valid=False
            for module in InstalledModule.objects.filter(company=company).exclude(code="ADMIN"):
                try:info=licences.decode(data["licence_code"],company.code,module.code)
                except BusinessError:continue
                if info["expires_on"] is None or info["expires_on"]>=timezone.localdate():valid=True
            if not valid:raise PermissionDenied
        enrollment=pairing.redeem_pairing(data["company_url"],data["code"],data["node_identity"])
    except PermissionDenied:return private(JsonResponse({"detail":"Approbation invalide, expirée ou déjà utilisée."},status=403))
    except (ValidationError,ValueError,TypeError):return private(JsonResponse({"detail":"Identité, agence ou version incompatible."},status=400))
    return private(JsonResponse(enrollment.payload()))
