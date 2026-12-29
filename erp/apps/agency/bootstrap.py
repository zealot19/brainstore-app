"""Dependency-complete scoped first download, with private content transfer."""
import copy
import hashlib
import json
import logging
import os
from pathlib import Path
import shutil
import tempfile
import uuid

from django.apps import apps
from django.conf import settings

logger=logging.getLogger(__name__)
from django.core import serializers
from django.core.exceptions import PermissionDenied,ValidationError
from django.db import connections
from django.db.models import ForeignKey,FileField,BinaryField,AutoField,Max
from django.http import FileResponse,JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_GET,require_POST
from django.views.decorators.csrf import csrf_exempt

from apps.core.models import Company,Branch
from apps.iam.models import User
from apps.sync import membership
from apps.sync.capture import suspend_capture
from apps.sync.models import ChangeLog,SyncPeer,SyncCursor
from apps.sync.schema import schema_fingerprint
from apps.sync.security import scope_queryset,authenticate_peer,_SHARED
from apps.tenancy import db
from apps.tenancy.context import current_scope,TenantScope,tenant_scope
from apps.tenancy.storage import media_root,private_path
from apps.tenancy.native import json_bytes
from apps.plateforme.services.agency_entitlements import issue_agency_grant,verify_agency_grant
from .models import AgencyInstallation
from .replication_policy import restrict_peer, module_for, module_versions

FORMAT="brainstore-agency-bootstrap/1"
DENIED_APPS={"tenancy","agency","sessions","auth","sync"}
DENIED_MODELS=set(membership.BLOCKLIST_MODELS)|{"messagerie.mailserver","messagerie.mailaccount"}
# Legacy replication endpoints belong to the cloud host, not the installed node.
# Keep this mapping explicit: unexpected private dependencies must still block.
DETACHED_LOCAL_LINKS={("core.branch","site")}


def _key(value):return str(value)


def _permitted_model(model):
    return model._meta.app_label not in DENIED_APPS and model._meta.label_lower not in DENIED_MODELS


def _reference(source,company,branch):
    target=User(id=source.pk,company=company,username="actor."+source.pk.hex[:24],
        work_email="actor+"+source.pk.hex+"@reference.invalid",last_name=source.full_name[:60],
        status=User.INACTIVE,is_superuser=False,is_replica_reference=True,default_branch=branch)
    # Never saved here: auto_now would leave updated_at empty in the raw-loaded snapshot.
    target.created_at=source.created_at or timezone.now()
    target.updated_at=source.updated_at or timezone.now()
    target.set_unusable_password()
    return target


def _collect(peer):
    selected={};queue=[];login_ids=set()
    def add(obj):
        label=obj._meta.label_lower;key=_key(obj.pk)
        if key not in selected.setdefault(label,{}):selected[label][key]=obj;queue.append(obj)
    for label in sorted(set(peer.read_entities)):
        try:model=apps.get_model(label)
        except LookupError:raise ValidationError("Unsupported bootstrap model") from None
        if not _permitted_model(model) or model._meta.auto_created:continue
        try:rows=scope_queryset(model,peer)
        except PermissionDenied:continue
        if label=="iam.user":rows=rows.filter(is_superuser=False,status=User.ACTIVE,is_deleted=False)
        for obj in rows.iterator():
            if label=="iam.user":
                if not obj.has_usable_password():continue
                login_ids.add(str(obj.pk))
            add(obj)
    if not login_ids:raise ValidationError("Affectez au moins un employé actif ayant un mot de passe à cette agence avant de télécharger le personnel.")
    add(peer.company);add(peer.branch)
    index=0
    while index<len(queue):
        obj=queue[index];index+=1
        for field in obj._meta.concrete_fields:
            if not isinstance(field,ForeignKey):continue
            if (obj._meta.label_lower,field.name) in DETACHED_LOCAL_LINKS:continue
            identifier=getattr(obj,field.attname)
            if identifier is None:continue
            related=field.related_model;label=related._meta.label_lower
            if str(identifier) in selected.get(label,{}):continue
            if hasattr(peer, 'licensed_modules') and module_for(label) not in peer.licensed_modules:
                if field.null:
                    continue
                raise ValidationError("Required dependency belongs to an inactive module")
            target=related._base_manager.filter(pk=identifier).first()
            if target is None:raise ValidationError("Missing bootstrap dependency: "+obj._meta.label_lower+"."+field.name)
            if label=="iam.user":
                if target.company_id!=peer.company_id:raise PermissionDenied("Foreign company actor dependency")
                add(_reference(target,peer.company,peer.branch));continue
            if not _permitted_model(related):raise ValidationError("Private bootstrap dependency requires explicit mapping: "+label)
            if label=="core.company":
                if target.pk!=peer.company_id:raise PermissionDenied("Foreign company dependency")
            elif hasattr(target,"company_id") and target.company_id!=peer.company_id:
                raise PermissionDenied("Foreign company dependency")
            elif label not in _SHARED and label not in {"core.branch","contenttypes.contenttype"}:
                try:allowed=scope_queryset(related,peer).filter(pk=target.pk).exists()
                except PermissionDenied:allowed=False
                if not allowed:raise ValidationError("Dependency is outside approved agency scope: "+label)
            add(target)
    return selected,login_ids


def _rows(selected,login_ids,peer,company_url):
    output=[]
    for label,values in sorted(selected.items()):
        for obj in values.values():
            clone=copy.copy(obj)
            for field in obj._meta.concrete_fields:
                if (isinstance(field, ForeignKey) and hasattr(peer, 'licensed_modules')
                        and module_for(field.related_model._meta.label_lower) not in peer.licensed_modules):
                    setattr(clone, field.attname, None)
                if (label,field.name) in DETACHED_LOCAL_LINKS:setattr(clone,field.attname,None)
                if isinstance(field,BinaryField) and field.name.endswith("_enc"):setattr(clone,field.attname,None)
            if label=="iam.user":
                clone.is_superuser=False
                if str(obj.pk) in login_ids:
                    clone.is_replica_reference=False;clone.default_branch_id=peer.branch_id
            if label=="core.companysettings":
                clone.replication_url=company_url
                clone.replication_secret_enc=None
                clone.replication_site_code=peer.branch.code
            row=json.loads(serializers.serialize("json",[clone]))[0]
            for field in obj._meta.many_to_many:
                values=row["fields"].get(field.name,[])
                approved=selected.get(field.related_model._meta.label_lower,{})
                row["fields"][field.name]=[value for value in values if str(value) in approved]
                if label=="iam.user" and field.name=="branches":row["fields"][field.name]=[str(peer.branch_id)] if str(obj.pk) in login_ids else []
                if label=="iam.user" and field.name=="profiles" and str(obj.pk) not in login_ids:row["fields"][field.name]=[]
            output.append(row)
    return output


def _cloud_root(peer,package_id):
    return Path(settings.TENANT_CONFIG_ROOT).resolve()/"bootstrap"/str(peer.node_id)/str(package_id)


def prepare_bootstrap(peer, *, refresh=False):
    scope=current_scope()
    if scope is None or scope.mode!="tenant" or peer._state.db!=scope.database:raise PermissionDenied("Select the peer's cloud company")
    peer=SyncPeer.objects.select_related("company","branch").get(pk=peer.pk,revoked_at__isnull=True)
    if peer.expires_at<=timezone.now():raise PermissionDenied("Peer credential expired")
    device=AgencyInstallation.objects.get(peer=peer,revoked_at__isnull=True)
    if device.branch_licensing:
        # Before the read-only snapshot: the branch receives the company's licences.
        from apps.plateforme.services.bundled import inherit_company_licences
        inherit_company_licences(peer.company,peer.branch)
    package_id=uuid.uuid4();root=_cloud_root(peer,package_id)
    root.mkdir(mode=0o700,parents=True,exist_ok=False)
    with db.atomic():
        if connections[scope.database].vendor=="postgresql":
            with connections[scope.database].cursor() as cursor:cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
        grant=issue_agency_grant(peer)
        if refresh and (device.state != 'READY' or not device.branch_licensing):
            raise PermissionDenied("Only an active agency can refresh its module data")
        # The local outbox retains its branch-scoped ceiling across later licence additions.
        policy_reads, policy_writes = peer.read_entities, peer.write_entities
        if device.branch_licensing:
            restrict_peer(peer, grant["payload"]["modules"])
        selected,login_ids=_collect(peer)
        from .models import PairingCode
        approval=PairingCode.objects.filter(installation=device,consumed_at__isnull=False).order_by("-consumed_at").first()
        if approval is None:raise ValidationError("Enrollment approval evidence missing")
        company_url=approval.company_url
        rows=_rows(selected,login_ids,peer,company_url)
        files={}
        for values in selected.values():
            for obj in values.values():
                for field in obj._meta.concrete_fields:
                    if not isinstance(field,FileField):continue
                    name=str(getattr(obj,field.attname) or "")
                    if not name or name in files:continue
                    source=private_path(media_root(),name)
                    if not source.is_file():raise ValidationError("A required agency file is missing: "+name)
                    size=source.stat().st_size
                    if size>256*1024*1024:raise ValidationError("Agency file exceeds supported transfer limit")
                    data=source.read_bytes();digest=hashlib.sha256(data).hexdigest()
                    target=root/digest
                    if not target.exists():target.write_bytes(data);target.chmod(0o600)
                    files[name]={"name":name,"size":len(data),"sha256":digest,
                        "url":company_url+"api/v1/agency/bootstrap/files/"+str(package_id)+"/"+digest+"/"}
        package={"format":FORMAT,"package_id":str(package_id),"company_id":str(peer.company_id),"branch_id":str(peer.branch_id),
            "installation_id":str(device.pk),"company_slug":scope.slug,"company_url":company_url,"schema":schema_fingerprint(),
            "watermark":ChangeLog.objects.aggregate(value=Max("id"))["value"] or 0,"rows":rows,"files":list(files.values()),"licence_grant":grant,
            "installation":{"label":device.label,"reference_namespace":device.reference_namespace,"offline_hours":device.offline_hours,
                "app_version":device.app_version,"branch_licensing":device.branch_licensing,"read_entities":policy_reads,"write_entities":policy_writes,
                "credential_expires_at":peer.expires_at.isoformat()}}
        if device.branch_licensing:
            package["module_versions"] = module_versions(peer, grant["payload"]["modules"])
        package["package_sha256"]=hashlib.sha256(json_bytes(package)).hexdigest()
        if len(json_bytes(package))>64*1024*1024:raise ValidationError("Bootstrap exceeds supported JSON size; prepare a bounded transfer")
        path=root/"manifest.json";path.write_bytes(json_bytes(package));path.chmod(0o600)
    if refresh:
        return package
    device.bootstrap_sha256=package["package_sha256"]
    device.authorized_user_ids=sorted(login_ids)
    device.save(update_fields=["bootstrap_sha256","authorized_user_ids"])
    return package


def _peer(request):
    scope=current_scope()
    if scope is None or scope.mode!="tenant" or getattr(settings,"NODE_ROLE","master")!="master":raise PermissionDenied("Cloud agency endpoint required")
    peer=authenticate_peer(request)
    if peer is None:raise PermissionDenied("Invalid agency credential")
    if request.headers.get("X-Schema-Version")!=schema_fingerprint():raise ValidationError("Incompatible schema")
    return peer


@require_GET
def bootstrap_download(request):
    try:package=prepare_bootstrap(_peer(request), refresh=request.GET.get("refresh") == "modules")
    except PermissionDenied:return JsonResponse({"detail":"Agency credential or licence refused"},status=403)
    except ValidationError as error:
        # The authenticated device and the operator both need the actual reason.
        reason="; ".join(error.messages)
        logger.warning("Agency bootstrap refused: %s",reason)
        return JsonResponse({"detail":"Agency preparation refused: "+reason},status=409)
    response=JsonResponse(package);response["Cache-Control"]="private, no-store";return response


@require_GET
def bootstrap_file(request,package_id,digest):
    try:
        peer=_peer(request)
        if len(digest)!=64 or any(ch not in "0123456789abcdef" for ch in digest):raise PermissionDenied
        root=_cloud_root(peer,package_id);manifest=json.loads((root/"manifest.json").read_bytes())
        if (manifest["installation_id"]!=peer.node_id or manifest["company_id"]!=str(peer.company_id)
                or digest not in {item["sha256"] for item in manifest["files"]}):raise PermissionDenied
        if peer.installation.branch_licensing:
            live = issue_agency_grant(peer)["payload"]["modules"]
            if not set(manifest["licence_grant"]["payload"]["modules"]).issubset(live):
                raise PermissionDenied
        source=root/digest
        if hashlib.sha256(source.read_bytes()).hexdigest()!=digest:raise ValidationError("File changed")
    except (OSError,ValueError,PermissionDenied,ValidationError):return JsonResponse({"detail":"Agency file unavailable"},status=404)
    response=FileResponse(source.open("rb"),as_attachment=True,filename=digest)
    response["Cache-Control"]="private, no-store";return response


def _private_json(path,value):
    descriptor,temp=tempfile.mkstemp(dir=path.parent,prefix=".bootstrap-")
    try:
        with os.fdopen(descriptor,"wb") as out:out.write(json_bytes(value));out.flush();os.fsync(out.fileno())
        os.chmod(temp,0o600);os.replace(temp,path)
    finally:
        if Path(temp).exists():Path(temp).unlink()


def install_bootstrap(package,data_dir,*,fetch_file):
    from .runtime_setup import load_instance,write_instance
    from .enrollment import EnrollmentError
    root=Path(data_dir);instance=load_instance(root)
    if instance["state"]=="READY":raise ValidationError("An operational agency cannot be overwritten by bootstrap")
    if not isinstance(package,dict) or package.get("format")!=FORMAT or package.get("installation_id")!=instance["installation_id"]:
        raise ValidationError("Bootstrap installation identity mismatch")
    proof=dict(package);expected=proof.pop("package_sha256",None)
    if hashlib.sha256(json_bytes(proof)).hexdigest()!=expected:raise ValidationError("Bootstrap checksum differs")
    if package.get("schema")!=schema_fingerprint():raise ValidationError("Bootstrap schema mismatch")
    for field in ("company_id","branch_id","installation_id"):uuid.UUID(package[field])
    credential=json.loads((root/"credential.json").read_bytes())
    if credential.get("company_url")!=package["company_url"] or credential.get("installation_id")!=instance["installation_id"]:
        raise ValidationError("Bootstrap differs from authenticated enrollment")
    pin_path=root/"pinned-public-key.txt"
    document=package["licence_grant"]
    pin=pin_path.read_text().strip() if pin_path.is_file() else document["public_key"]
    grant=verify_agency_grant(document,package["company_id"],package["branch_id"],package["installation_id"],pin)
    rows=package.get("rows")
    if not isinstance(rows,list) or not rows:raise ValidationError("Empty bootstrap")
    login_rows=[]
    for row in rows:
        model=apps.get_model(row["model"])
        if not _permitted_model(model):raise PermissionDenied("Private authority cannot be imported")
        if row["model"]=="iam.user":
            fields=row["fields"]
            if fields.get("is_superuser"):raise PermissionDenied("Cloud administrators cannot be imported")
            if not fields.get("is_replica_reference") and fields.get("status")==User.ACTIVE and not str(fields.get("password","")).startswith("!"):login_rows.append(row)
    if not login_rows:raise ValidationError("No authorized employee can log in")
    staging=root/"state"/"bootstrap-files";staging.mkdir(mode=0o700,parents=True,exist_ok=True)
    for item in package["files"]:
        private_path(media_root(),item["name"])
        if not 0<=item["size"]<=256*1024*1024:raise ValidationError("Invalid file size")
        stage=staging/item["sha256"]
        if stage.is_file() and stage.stat().st_size==item["size"] and hashlib.sha256(stage.read_bytes()).hexdigest()==item["sha256"]:continue
        data=fetch_file(item)
        if len(data)!=item["size"] or hashlib.sha256(data).hexdigest()!=item["sha256"]:raise ValidationError("Required bootstrap file checksum differs")
        stage.write_bytes(data);stage.chmod(0o600)
    state_path=root/"state"/"bootstrap-receipt.json"
    previous=json.loads(state_path.read_bytes()) if state_path.is_file() else None
    if Company.objects.exists() and (previous is None or previous.get("package_sha256")!=expected):raise ValidationError("Existing agency data cannot be replaced")
    _private_json(state_path,{"installation_id":instance["installation_id"],"package_sha256":expected,"state":"APPLYING"})
    connection=connections["default"]
    with suspend_capture(),connection.constraint_checks_disabled(),db.atomic():
        models={apps.get_model(row["model"]) for row in rows}
        with connection.cursor() as cursor:
            for model in models:
                for field in model._meta.many_to_many:
                    if field.remote_field.through._meta.auto_created:cursor.execute("DELETE FROM "+connection.ops.quote_name(field.remote_field.through._meta.db_table))
                cursor.execute("DELETE FROM "+connection.ops.quote_name(model._meta.db_table))
        deserialized=list(serializers.deserialize("json",json.dumps(rows),using="default"))
        relations=[(entry.object,dict(entry.m2m_data or {})) for entry in deserialized]
        for entry in deserialized:entry.save(using="default",save_m2m=False)
        # Django clears m2m_data even when save_m2m=False; retain memberships
        # separately until all referenced objects have been inserted.
        for obj,relation_values in relations:
            for name,values in relation_values.items():getattr(obj,name).set(values)
        if Company.objects.count()!=1 or not Company.objects.filter(pk=package["company_id"]).exists():raise ValidationError("Company identity differs")
        company=Company.objects.get(pk=package["company_id"]);branch=Branch.objects.get(pk=package["branch_id"],company=company)
        meta=package["installation"]
        peer,_=SyncPeer.objects.update_or_create(node_id=instance["installation_id"],defaults={"company":company,"branch":branch,
            "token_digest":hashlib.sha256(credential["credential"].encode()).hexdigest(),"read_entities":meta["read_entities"],"write_entities":meta["write_entities"],
            "expires_at":meta["credential_expires_at"]})
        AgencyInstallation.objects.update_or_create(pk=instance["installation_id"],defaults={"company":company,"branch":branch,"peer":peer,
            "label":meta["label"],"app_version":meta["app_version"],"schema_version":package["schema"],"state":"READY",
            "branch_licensing":meta.get("branch_licensing",False),"offline_hours":meta["offline_hours"],"reference_namespace":meta["reference_namespace"],"bootstrap_sha256":expected,
            "authorized_user_ids":[str(row["pk"]) for row in login_rows]})
        SyncCursor.objects.update_or_create(company=company,defaults={"pull_cursor":package["watermark"]})
        connection.check_constraints()
        for model in models:
            expected_ids=[row["pk"] for row in rows if row["model"]==model._meta.label_lower]
            if model._base_manager.filter(pk__in=expected_ids).count()!=len(expected_ids):raise ValidationError("Bootstrap row count differs")
    for item in package["files"]:
        target=private_path(media_root(),item["name"]);target.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        shutil.copyfile(staging/item["sha256"],target);target.chmod(0o600)
    if meta.get("branch_licensing"):
        _private_json(root/"state"/"replicated-modules.json", package["module_versions"])
    _private_json(root/"licence-grant.json",document)
    if pin_path.is_file() and pin_path.read_text().strip()!=pin:raise PermissionDenied("Pinned issuer changed")
    pin_path.write_text(pin);pin_path.chmod(0o600)
    instance.update(state="READY",company_id=package["company_id"],branch_id=package["branch_id"],company_slug=package["company_slug"],
        company_url=package["company_url"],bootstrap_package_sha256=expected,app_version=package["installation"]["app_version"])
    write_instance(root,instance)
    _private_json(state_path,{"installation_id":instance["installation_id"],"package_sha256":expected,"state":"READY"})
    return {"ready":True,"company_id":package["company_id"],"branch_id":package["branch_id"]}


@csrf_exempt
@require_POST
def heartbeat(request):
    try:
        peer=_peer(request)
        if len(request.body)>8192:raise ValidationError("Heartbeat too large")
        data=json.loads(request.body or b"{}")
        if not isinstance(data,dict):raise ValidationError("Invalid heartbeat")
        pending=data.get("pending_count",0)
        if type(pending) is not int or not 0<=pending<=1000000000:raise ValidationError("Invalid pending count")
        with db.atomic():
            device=AgencyInstallation.objects.select_for_update().get(peer=peer,revoked_at__isnull=True)
            if device.state!="READY" and (not device.bootstrap_sha256 or data.get("bootstrap_package_sha256")!=device.bootstrap_sha256):
                raise ValidationError("A verified initial snapshot must be acknowledged before readiness")
            if device.branch_licensing:
                # Licences bought online later reach the agency at its next contact.
                from apps.plateforme.services.bundled import inherit_company_licences
                inherit_company_licences(peer.company,peer.branch)
            grant=issue_agency_grant(peer)
            current={str(value) for value in User.objects.filter(company=peer.company,is_superuser=False,status=User.ACTIVE).filter(
                __import__("django.db.models",fromlist=["Q"]).Q(default_branch=peer.branch)|__import__("django.db.models",fromlist=["Q"]).Q(branches=peer.branch)).values_list("pk",flat=True).distinct()}
            disabled=sorted(set(device.authorized_user_ids)-current)
            device.authorized_user_ids=sorted(current)
            device.last_contact_at=timezone.now();device.last_reported_pending=pending;device.state="READY"
            device.save(update_fields=["authorized_user_ids","last_contact_at","last_reported_pending","state"])
        result={"state":"READY","licence_grant":grant,"disabled_user_ids":disabled,"reference_refresh_at":device.last_contact_at.isoformat()}
        if device.branch_licensing:
            result["module_versions"] = module_versions(peer, grant["payload"]["modules"])
    except PermissionDenied:return JsonResponse({"detail":"Device or licence authorization refused"},status=403)
    except (ValidationError,ValueError,TypeError,AgencyInstallation.DoesNotExist):return JsonResponse({"detail":"Bootstrap, heartbeat or schema differs"},status=409)
    response=JsonResponse(result);response["Cache-Control"]="private, no-store";return response
