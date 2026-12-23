import io
import time
from urllib.parse import quote,urlencode
from django.contrib.auth.decorators import login_required
from apps.tenancy import db as transaction
from django.shortcuts import render,redirect
from django.urls import reverse
from django.utils import timezone
from apps.tenancy.urls import safe_next
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods
from apps.core.crypto import encrypt,decrypt
from apps.iam import mfa
from apps.iam.models import MfaDevice
from apps.iam.services import auth


MFA_LABELS={'mfa_verified':'Vérification en deux étapes réussie','mfa_enabled':'Vérification en deux étapes activée'}


def _audit(request,verb):
    from apps.audit.services import emit
    emit('ADMIN','authentification',verb,obj=request.user,user=request.user,security=True,label=MFA_LABELS.get(verb,verb))


def _failure(request):
    auth.register_failure(request.user,request,'mfa_failed')
    if request.user.status!='ACTIVE':
        auth.logout(request)
        return redirect('iam:login')
    return None


def _destination(request):
    target=request.session.pop('mfa_next','')
    from apps.iam.services import passwords
    if passwords.is_expired(request.user):
        if target and safe_next(request,target):
            request.session['password_change_next'] = target
        return reverse('iam:password_change')
    if target and safe_next(request,target):return target
    from apps.iam.views import _home
    return _home(request.user)


@login_required
@never_cache
@require_http_methods(['GET','POST'])
def challenge(request):
    user=request.user
    device=MfaDevice.objects.filter(user=user,enabled_at__isnull=False).first()
    if mfa.assured(request):return redirect(_destination(request))
    data={'enrolling':device is None,'fresh':mfa.password_fresh(request)}
    if request.method=='POST':
        if auth.rate_limited(user.username,request):
            auth.logout(request);return redirect('iam:login')
        action=request.POST.get('action','')
        if action=='password':
            if user.check_password(request.POST.get('password','')):
                request.session['mfa_password_at']=time.time()
                return redirect('iam:mfa')
            denied=_failure(request)
            if denied:return denied
            data['error']='Mot de passe incorrect.'
        elif not mfa.password_fresh(request):
            data['error']='Confirmez votre mot de passe pour continuer.'
        elif device:
            if mfa.verify(user,request.POST.get('otp_code','')):
                mfa.mark_assured(request,device);_audit(request,'mfa_verified')
                return redirect(_destination(request))
            denied=_failure(request)
            if denied:return denied
            data['error']='Code invalide ou déjà utilisé. Attendez le prochain code ou utilisez un code de récupération.'
        else:
            pending=request.session.get('mfa_pending') or {}
            secret=decrypt((pending.get('secret') or '').encode())
            counter=mfa.matching_counter(secret,request.POST.get('otp_code','')) if time.time()-pending.get('at',0)<=300 else None
            if counter is not None:
                codes,hashes=mfa.new_recovery_codes()
                with transaction.atomic():
                    # A competing enrolment must never replace an enabled factor.
                    device,created=MfaDevice.objects.get_or_create(user=user,defaults={'secret_enc':encrypt(secret),
                        'enabled_at':timezone.now(),'last_counter':counter,'recovery_hashes':hashes})
                    if not created:return redirect('iam:mfa')
                mfa.mark_assured(request,device);_audit(request,'mfa_enabled')
                return render(request,'iam/mfa.html',{'recovery_codes':codes,'continue_url':_destination(request)})
            denied=_failure(request)
            if denied:return denied
            data['error']='Code invalide ou déjà utilisé. Attendez le prochain code ou utilisez un code de récupération.'
    if data['enrolling'] and mfa.password_fresh(request):
        pending=request.session.get('mfa_pending') or {}
        if time.time()-pending.get('at',0)>300 or not pending.get('secret'):
            pending={'secret':encrypt(mfa.new_secret()).decode(),'at':time.time()}
            request.session['mfa_pending']=pending
        secret=decrypt(pending['secret'].encode())
        uri='otpauth://totp/'+quote('Brainstore:'+user.username,safe='')+'?'+urlencode({'secret':secret,'issuer':'Brainstore','digits':6,'period':30})
        import qrcode
        import qrcode.image.svg
        svg=qrcode.make(uri,image_factory=qrcode.image.svg.SvgPathImage)
        buffer=io.BytesIO();svg.save(buffer)
        data.update(secret=secret,uri=uri,qr=buffer.getvalue().decode())
    return render(request,'iam/mfa.html',data,status=400 if data.get('error') else 200)
