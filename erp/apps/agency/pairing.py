"""Company-scoped one-use device enrollment using established bearer credentials."""
import base64
from dataclasses import dataclass,field
from datetime import timedelta
import hashlib
import re
import secrets
from urllib.parse import urlsplit,urlunsplit
import uuid

from django.apps import apps
from django.conf import settings
from django.core.exceptions import PermissionDenied,ValidationError
from django.utils import timezone
from django.views.decorators.debug import sensitive_variables

from apps.core.models import Company,Branch,CompanyOwnership
from apps.iam.models import User
from apps.iam.services.privileges import compute_effective
from apps.sync import registry
from apps.sync.models import SyncPeer
from apps.sync.schema import schema_fingerprint
from apps.sync.security import scope_queryset,_SHARED,_BRANCH_PATH,_WRITABLE
from apps.tenancy import db
from apps.tenancy.context import current_scope
from apps.tenancy.support import deny_identity_changes
from .models import AgencyInstallation,PairingCode


@dataclass(frozen=True)
class PairingOffer:
    record: PairingCode
    code: str=field(repr=False)

    @property
    def synchronization_token(self):
        return "BS1."+urlsplit(self.record.company_url).path.strip("/")+"."+self.code


@dataclass(frozen=True)
class Enrollment:
    installation: AgencyInstallation
    credential: str=field(repr=False)

    def payload(self):
        device=self.installation
        return {"installation_id":str(device.pk),"company_id":str(device.company_id),"company_name":device.company.settings.name,
            "branch_id":str(device.branch_id),"branch_name":device.branch.name,"credential":self.credential,
            "credential_expires_at":device.peer.expires_at.isoformat(),"offline_hours":device.offline_hours,
            "schema":device.schema_version,"state":device.state}


def _scope():
    scope=current_scope()
    if scope is None or scope.mode!="tenant" or getattr(settings,"NODE_ROLE","master")!="master":
        raise PermissionDenied("Company cloud context required")
    return scope


def authorize(actor,company,branch=None,privilege="provision"):
    scope=_scope();deny_identity_changes()
    if actor is None or getattr(getattr(actor,"_state",None),"db",None)!=scope.database:
        raise PermissionDenied("Company installation permission required")
    current=User.objects.filter(pk=actor.pk,company=company,status=User.ACTIVE).first()
    if current is None or not current.company.is_active:
        raise PermissionDenied("Active company installation permission required")
    owner=CompanyOwnership.objects.filter(company=company,owner=current).exists() and current.is_superuser
    if not owner and "ADMIN.installations."+privilege not in compute_effective(current):
        raise PermissionDenied("Explicit company installation permission required")
    if branch is not None:
        if branch._state.db!=scope.database or branch.company_id!=current.company_id or branch.is_deleted or branch.status!="ACTIVE":
            raise ValidationError("Select an active agency in this company")
        if not owner and current.default_branch_id!=branch.pk and not current.branches.filter(pk=branch.pk).exists():
            raise PermissionDenied("Installation permission is limited to assigned agencies")
    return current


def _url(value):
    scope=_scope()
    try:
        parsed=urlsplit(str(value));port=parsed.port
    except ValueError:
        raise ValidationError("Invalid company HTTPS address") from None
    local=getattr(settings,"DEBUG",False) and parsed.hostname in {"localhost","127.0.0.1","::1"}
    if (not parsed.hostname or (parsed.scheme!="https" and not(local and parsed.scheme=="http"))
            or parsed.username or parsed.password or parsed.query or parsed.fragment or parsed.path.rstrip("/")!="/"+scope.slug):
        raise ValidationError("Use this company's exact HTTPS address")
    host=parsed.hostname.lower()
    if ":" in host:host="["+host+"]"
    authority=host+(":"+str(port) if port and not(parsed.scheme=="https" and port==443) else "")
    result=urlunsplit((parsed.scheme,authority,"/"+scope.slug+"/","",""))
    origin=getattr(settings,"SAAS_PUBLIC_ORIGIN","").rstrip("/")
    if origin and result!=origin+"/"+scope.slug+"/":
        raise ValidationError("Company address differs from the configured public origin")
    return result


def _policy(company,branch):
    peer=SyncPeer(company=company,branch=branch)
    from apps.sync import membership
    labels={model._meta.label_lower for model in membership.syncable_models()}|{model._meta.label_lower for model in membership.syncable_m2m_throughs()}|set(registry.all_specs())|_SHARED|set(_BRANCH_PATH)|_WRITABLE|{"core.company","core.branch","iam.user"}
    reads=[]
    for label in sorted(labels):
        try:scope_queryset(apps.get_model(label),peer)
        except (LookupError,PermissionDenied):continue
        reads.append(label)
    writes=[label for label in reads if label in _WRITABLE and not(registry.spec_for(label) and registry.spec_for(label).direction==registry.DOWN)]
    return reads,writes


def _audit(actor,company,function,**parameters):
    from apps.audit.services import emit
    if emit("ADMIN","installations",function,company=company,user=actor,security=True,params=parameters,
            label="Installation d'agence · "+function) is None:
        raise ValidationError("Installation approval audit unavailable")


@sensitive_variables("raw")
def _offer(company,branch,actor,url,expires_minutes,offline_hours,installation=None,reason=""):
    if len(str(reason))>500:raise ValidationError("Approval reason too long")
    if type(expires_minutes) is not int or not 1<=expires_minutes<=60 or type(offline_hours) is not int or not 1<=offline_hours<=168:
        raise ValidationError("Pairing lasts 1–60 minutes; offline approval lasts 1–168 hours")
    with db.atomic():
        branch=Branch.objects.select_for_update().get(pk=branch.pk)
        actor=authorize(actor,company,branch)
        if installation is None and SyncPeer.objects.filter(branch=branch,revoked_at__isnull=True).exists():
            raise ValidationError("This agency already has a writer; revoke or rotate that installation first")
        now=timezone.now()
        PairingCode.objects.filter(branch=branch,consumed_at__isnull=True,revoked_at__isnull=True).update(revoked_at=now)
        raw=base64.b32encode(secrets.token_bytes(20)).decode()
        reads,writes=_policy(company,branch)
        record=PairingCode.objects.create(company=company,branch=branch,created_by=actor,company_url=url,
            code_digest=hashlib.sha256(raw.encode()).hexdigest(),expires_at=now+timedelta(minutes=expires_minutes),
            offline_hours=offline_hours,read_entities=reads,write_entities=writes,
            purpose="ROTATE" if installation else "ENROLL",installation=installation)
        _audit(actor,company,"pairing_issue",pairing_id=str(record.pk),branch_id=str(branch.pk),purpose=record.purpose,offline_hours=offline_hours,reason=reason)
        return PairingOffer(record,"-".join(raw[i:i+4] for i in range(0,len(raw),4)))


def issue_pairing(company,branch,actor,expires_minutes=15,*,company_url,offline_hours=72):
    actor=authorize(actor,company,branch)
    return _offer(company,branch,actor,_url(company_url),expires_minutes,offline_hours)


def issue_rotation(installation,actor,expires_minutes=15,*,reason="Credential rotation approved"):
    authorize(actor,installation.company,installation.branch)
    if installation._state.db!=_scope().database or installation.revoked_at or installation.peer.revoked_at:
        raise ValidationError("Only a current installation can rotate its credential")
    previous=PairingCode.objects.filter(installation=installation).order_by("-created_at").first()
    if previous is None:
        # Initial enrollment's consumed code is linked when redeemed.
        raise ValidationError("Installation enrollment evidence missing")
    return _offer(installation.company,installation.branch,actor,_url(previous.company_url),expires_minutes,installation.offline_hours,installation,reason=reason)


@sensitive_variables("code","normalized","credential","software_key")
def redeem_pairing(company_url,code,node_identity,*,software_key):
    from apps.agency import software
    from apps.core.crypto import encrypt
    _scope();url=_url(company_url)
    if not isinstance(node_identity,dict) or set(node_identity)-{"node_id","label","version","schema","branch_id","company_id"}:
        raise ValidationError("Invalid installation identity")
    try:node=uuid.UUID(str(node_identity["node_id"]))
    except (KeyError,ValueError,TypeError):raise ValidationError("A fresh UUID installation identity is required") from None
    label=str(node_identity.get("label","")).strip();version=str(node_identity.get("version","")).strip()
    if node.version!=4 or not 1<=len(label)<=100 or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:[-+][A-Za-z0-9.-]+)?",version) or len(version)>40:
        raise ValidationError("Invalid installation name or application version")
    if node_identity.get("schema")!=schema_fingerprint():
        raise ValidationError("Installation schema is incompatible; install the matching application version")
    normalized=str(code or "").replace("-","").replace(" ","").upper()
    if not re.fullmatch(r"[A-Z2-7]{32}",normalized):
        raise PermissionDenied("Pairing approval is invalid, expired or already used")
    digest=hashlib.sha256(normalized.encode()).hexdigest()
    candidate=PairingCode.objects.filter(code_digest=digest,company_url=url).values("pk","branch_id").first()
    if candidate is None:raise PermissionDenied("Pairing approval is invalid, expired or already used")
    with db.atomic():
        branch=Branch.objects.select_for_update().get(pk=candidate["branch_id"])
        # Lock only the code: PostgreSQL refuses FOR UPDATE on the nullable installation join.
        record=PairingCode.objects.select_for_update(of=("self",)).select_related("company","created_by","installation__peer").get(pk=candidate["pk"])
        now=timezone.now()
        if record.consumed_at or record.revoked_at or record.expires_at<=now:
            raise PermissionDenied("Pairing approval is invalid, expired or already used")
        software.validate(record.company,software_key)
        actor=authorize(record.created_by,record.company,branch)
        for key,expected in (("company_id",record.company_id),("branch_id",record.branch_id)):
            if key in node_identity and str(node_identity[key])!=str(expected):raise PermissionDenied("Company or agency differs from the approval")
        credential=secrets.token_urlsafe(48)
        if record.purpose=="ROTATE":
            device=AgencyInstallation.objects.select_for_update().select_related("peer","company","branch").get(pk=record.installation_id)
            if device.pk!=node or device.revoked_at or device.peer.revoked_at:
                raise PermissionDenied("Rotation is bound to the approved installation")
            peer=device.peer
            peer.token_digest=hashlib.sha256(credential.encode()).hexdigest();peer.expires_at=now+timedelta(days=90);peer.save(update_fields=["token_digest","expires_at"])
            device.software_licence_enc=encrypt(software_key)
            device.credential_rotated_at=now;device.app_version=version;device.schema_version=node_identity["schema"];device.save()
        else:
            if SyncPeer.objects.filter(branch=branch,revoked_at__isnull=True).exists() or SyncPeer.objects.filter(node_id=str(node)).exists() or AgencyInstallation.objects.filter(pk=node).exists():
                raise ValidationError("An agency or installation writer already exists")
            Company.objects.select_for_update().get(pk=record.company_id)
            index=AgencyInstallation.objects.filter(company_id=record.company_id).count()+1
            alphabet="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            suffix="";number=index
            while number:number,digit=divmod(number,36);suffix=alphabet[digit]+suffix
            namespace="A"+suffix
            while AgencyInstallation.objects.filter(company_id=record.company_id,reference_namespace=namespace).exists():
                namespace="A"+uuid.uuid4().hex[:8].upper()
            peer=SyncPeer(company=record.company,branch=branch,node_id=str(node),token_digest=hashlib.sha256(credential.encode()).hexdigest(),
                read_entities=record.read_entities,write_entities=record.write_entities,expires_at=now+timedelta(days=90))
            peer.full_clean();peer.save()
            device=AgencyInstallation.objects.create(id=node,company=record.company,branch=branch,peer=peer,label=label,
                branch_licensing=True,software_licence_enc=encrypt(software_key),
                app_version=version,schema_version=node_identity["schema"],offline_hours=record.offline_hours,last_contact_at=now,reference_namespace=namespace)
            record.installation=device
        record.consumed_at=now;record.save(update_fields=["consumed_at","installation"])
        _audit(actor,record.company,"pairing_redeem",pairing_id=str(record.pk),installation_id=str(device.pk),branch_id=str(branch.pk),purpose=record.purpose)
        return Enrollment(device,credential)


def revoke_installation(installation,actor,*,reason):
    actor=authorize(actor,installation.company,installation.branch)
    reason=str(reason or "").strip()
    if not 1<=len(reason)<=500:raise ValidationError("A revocation reason is required")
    with db.atomic():
        Branch.objects.select_for_update().get(pk=installation.branch_id)
        device=AgencyInstallation.objects.select_for_update().select_related("peer").get(pk=installation.pk,company=actor.company)
        now=timezone.now()
        device.peer.revoked_at=now;device.peer.save(update_fields=["revoked_at"])
        device.revoked_at=now;device.state="REVOKED";device.revocation_reason=reason;device.save()
        PairingCode.objects.filter(branch=device.branch,consumed_at__isnull=True,revoked_at__isnull=True).update(revoked_at=now)
        _audit(actor,actor.company,"installation_revoke",installation_id=str(device.pk),reason=reason)
        return device
