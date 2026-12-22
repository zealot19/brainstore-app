"""Cloud-validated module delegations using the established Ed25519 library.

The tenant delegation key is separate from vendor/package/field keys. Devices
receive only the public key and a bounded, identity-specific signed document.
"""
import base64
import binascii
import json
import os
import stat
import tempfile
from pathlib import Path
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from django.core.exceptions import PermissionDenied, ImproperlyConfigured
from django.utils import timezone
from apps.core.crypto import decrypt
from apps.core.errors import BusinessError
from apps.plateforme.models import InstalledModule
from . import licences
from .entitlements import BUSINESS_MODULES


def _bytes(payload):
    data=json.dumps(payload,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode('ascii')
    if len(data)>16384:
        raise ValueError('Delegation too large')
    return data


def _signer():
    from apps.tenancy.keys import _path
    path=_path().with_suffix('.agency-delegation.pem')
    if not path.exists():
        descriptor,temporary=tempfile.mkstemp(dir=path.parent,prefix=".agency-delegation-",suffix=".tmp")
        try:
            with os.fdopen(descriptor,'wb') as output:
                output.write(Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.PEM,
                    serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
                output.flush();os.fsync(output.fileno())
            try:
                # Publish a complete key without replacing a concurrent winner.
                os.link(temporary,path)
            except FileExistsError:
                pass
        finally:
            Path(temporary).unlink(missing_ok=True)
    descriptor=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
    with os.fdopen(descriptor,'rb') as source:
        mode=os.fstat(source.fileno()).st_mode
        if not stat.S_ISREG(mode) or (os.name!='nt' and stat.S_IMODE(mode)&0o077):
            raise PermissionDenied('Private delegation key permissions required')
        key=serialization.load_pem_private_key(source.read(),password=None)
    if not isinstance(key,Ed25519PrivateKey):
        raise PermissionDenied('Invalid delegation key type')
    return key


def issue_agency_grant(peer):
    from apps.tenancy.context import current_scope
    from apps.tenancy.models import Tenant
    from apps.sync.models import SyncPeer
    from apps.agency.models import AgencyInstallation
    scope=current_scope()
    if not scope or scope.mode!='tenant' or peer._state.db!=scope.database:
        raise PermissionDenied('Explicit cloud company scope required')
    peer=SyncPeer.objects.select_related('company','branch').get(pk=peer.pk)
    now=timezone.now()
    installation=AgencyInstallation.objects.filter(peer=peer,revoked_at__isnull=True).first()
    if (installation is None or installation.state not in ('ENROLLED','READY')
            or peer.revoked_at or peer.expires_at<=now or not installation.offline_hours
            or peer.branch.company_id!=peer.company_id
            or (installation.company_id,installation.branch_id)!=(peer.company_id,peer.branch_id)
            or not Tenant.objects.filter(pk=scope.tenant_id,company_id=peer.company_id,status='READY').exists()):
        raise PermissionDenied('Active company installation required')
    expires=min(now+timedelta(hours=installation.offline_hours),peer.expires_at)
    entitlements={}
    if installation.branch_licensing:
        from apps.agency.software import expiry_for
        from .bundled import live_branch_licences
        software_expiry = expiry_for(installation)
        if software_expiry:
            expires = min(expires, software_expiry)
        live = live_branch_licences(peer.company, peer.branch)
    else:
        from .entitlements import _live_vendor_info
        rows = InstalledModule.objects.filter(company=peer.company, code__in=BUSINESS_MODULES,
                                              status=InstalledModule.ACTIVE)
        live = {module.code: info for module in rows if (info := _live_vendor_info(module, peer.company))}
    for code, info in live.items():
        end=None
        if info['expires_on'] is not None:
            end=datetime.combine(info['expires_on']+timedelta(days=1),time.min,
                                 tzinfo=ZoneInfo(peer.company.settings.timezone))
            if end<=now:
                continue
            expires=min(expires,end)
        entitlements[code]={
            'expires_on':info['expires_on'].isoformat() if end else None,
            'max_users':info['max_users'],'max_branches':info['max_branches']}
    if not entitlements and not installation.branch_licensing:
        raise PermissionDenied('A valid vendor business licence is required')
    payload={'version':1,'company_id':str(peer.company_id),'branch_id':str(peer.branch_id),
             'installation_id':str(installation.pk),'issued_at':int(now.timestamp()),
             'expires_at':int(expires.timestamp()),'modules':entitlements}
    key=_signer()
    public=key.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)
    return {'payload':payload,'signature':base64.b64encode(key.sign(_bytes(payload))).decode('ascii'),
            'public_key':base64.b64encode(public).decode('ascii')}


def verify_agency_grant(document,expected_company,expected_branch,expected_installation,pinned_public_key):
    """Verify a document against a previously HTTPS-pinned key; never self-trust."""
    try:
        if not isinstance(document,dict) or document.get('public_key')!=pinned_public_key:
            raise ValueError('Pinned key mismatch')
        public=base64.b64decode(pinned_public_key,validate=True)
        payload=document['payload']
        Ed25519PublicKey.from_public_bytes(public).verify(
            base64.b64decode(document['signature'],validate=True),_bytes(payload))
        ids=tuple(str(getattr(v,'pk',v)) for v in (expected_company,expected_branch,expected_installation))
        if payload['version']!=1 or tuple(payload[k] for k in ('company_id','branch_id','installation_id'))!=ids:
            raise ValueError('Installation identity mismatch')
        issued,expires=payload['issued_at'],payload['expires_at']
        now=int(timezone.now().timestamp())
        if type(issued) is not int or type(expires) is not int or not issued<=now<expires:
            raise ValueError('Expired or future delegation')
        modules=payload['modules']
        if not isinstance(modules,dict) or set(modules)-set(BUSINESS_MODULES):
            raise ValueError('Invalid delegated modules')
        for info in modules.values():
            if not isinstance(info,dict):
                raise ValueError('Invalid entitlement')
            for cap in ('max_users','max_branches'):
                if info[cap] is not None and (type(info[cap]) is not int or info[cap]<=0):
                    raise ValueError('Invalid cap')
        return payload
    except (ValueError,TypeError,KeyError,InvalidSignature,binascii.Error,OverflowError) as error:
        raise PermissionDenied('Agency licence delegation refused') from error
