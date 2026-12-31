"""Offline TOTP (RFC 6238), monotonic replay protection and one-use recovery proof."""
import base64
import hashlib
import hmac
import secrets
import struct
import time
from django.conf import settings
from apps.tenancy import db as transaction
from django.utils import timezone
from apps.core.crypto import decrypt
from apps.iam.models import MfaDevice


def current_counter():
    return int(time.time()) // 30


def totp(secret,counter):
    key=base64.b32decode(secret,casefold=True)
    mac=hmac.new(key,struct.pack('>Q',counter),hashlib.sha1).digest()
    start=mac[-1]&15
    value=struct.unpack('>I',mac[start:start+4])[0]&0x7fffffff
    return f'{value%1000000:06d}'


def new_secret():
    return base64.b32encode(secrets.token_bytes(20)).decode()


def recovery_digest(value):
    normalized=''.join(str(value).upper().split()).replace('-','')
    return hmac.new(settings.SECRET_KEY.encode(),('mfa-recovery:'+normalized).encode(),hashlib.sha256).hexdigest()


def new_recovery_codes():
    raw=[]
    for _ in range(10):
        value=secrets.token_hex(10).upper()
        raw.append('-'.join(value[i:i+5] for i in range(0,20,5)))
    return raw,[recovery_digest(code) for code in raw]


def matching_counter(secret,code,last_counter=-1):
    code=str(code or '').strip()
    if len(code)!=6 or not code.isascii() or not code.isdigit() or not secret:return None
    now=current_counter()
    for counter in (now,now-1,now+1):
        if counter>last_counter and hmac.compare_digest(totp(secret,counter),code):return counter
    return None


def requires_mfa(user):
    if not user.is_authenticated:return False
    if MfaDevice.objects.filter(user=user,enabled_at__isnull=False).exists():return True
    if not getattr(settings,'REQUIRE_PRIVILEGED_MFA',True):return False
    # A personal factor always counts; otherwise only where the General Administrator turned it on.
    from apps.core.models import CompanySettings
    if not CompanySettings.objects.filter(company_id=user.company_id,require_mfa=True).exists():return False
    if user.is_superuser or user.is_platform_operator:return True
    from apps.iam.services.privileges import effective
    sensitive={'validate','invalidate','approve','refund','reverse','close','reopen','open_close','close_day','restore','install','uninstall','licence','edit_privileges','apply'}
    return any((code.startswith('ADMIN.') and code.rsplit('.',1)[-1] not in {'read','print','export'})
        or code.startswith(('ACCOUNTING.','HRPAYROLL.salaires.','HRPAYROLL.paiements.'))
        or (code.startswith('HRPAYROLL.reglementations.') and code.rsplit('.',1)[-1]!='read')
        or code.rsplit('.',1)[-1] in sensitive for code in effective(user))


def assured(request):
    # The support middleware has just revalidated the originating General
    # Administrator's MFA generation, authority and scoped expiring grant.
    from apps.tenancy.support import support_for
    if support_for(request.user):
        return True
    generation=request.session.get('mfa_generation')
    return bool(generation and MfaDevice.objects.filter(user=request.user,enabled_at__isnull=False,generation=generation).exists())


def password_fresh(request):
    stamp=request.session.get('mfa_password_at',0)
    return isinstance(stamp,(int,float)) and 0<=time.time()-stamp<=300


def mark_assured(request,device):
    request.session.cycle_key()
    # SessionSecurityMiddleware binds the application session to its ID, not the
    # Django key. Keep the diagnostic fingerprint aligned after rotation.
    from apps.iam.services.sessions import current
    from apps.iam.models import UserSession
    session=current(request)
    if session:
        session.session_key_hash=UserSession.hash_key(request.session.session_key)
        session.save(update_fields=['session_key_hash','updated_at'])
    request.session['mfa_generation']=str(device.generation)
    request.session.pop('mfa_pending',None)
    request.user.failed_logins=0
    request.user.last_login_at=timezone.now()
    request.user.save(update_fields=['failed_logins','last_login_at'])
    if request.session.pop('mfa_pending_login',False):
        from apps.audit.services import emit
        emit('ADMIN','utilisateurs','login',obj=request.user,user=request.user,security=True,
            label='Connexion · '+request.user.username)


@transaction.atomic
def verify(user,code):
    from apps.iam.models import User
    if not User.objects.filter(pk=user.pk,status='ACTIVE',company__is_active=True).exists():return False
    device=MfaDevice.objects.select_for_update().filter(user=user,enabled_at__isnull=False).first()
    if device is None:return False
    counter=matching_counter(decrypt(device.secret_enc),code,device.last_counter)
    if counter is not None:
        return bool(MfaDevice.objects.filter(pk=device.pk,generation=device.generation,last_counter__lt=counter).update(last_counter=counter))
    digest=recovery_digest(code)
    for stored in device.recovery_hashes:
        if hmac.compare_digest(stored,digest):
            remaining=[item for item in device.recovery_hashes if item!=stored]
            return bool(MfaDevice.objects.filter(pk=device.pk,generation=device.generation,recovery_hashes=device.recovery_hashes).update(recovery_hashes=remaining))
    return False
