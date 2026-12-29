"""Disposable Windows-only REAL pairing/employee HTTP qualification, never production config.

Creates a locally trusted ephemeral TEST CA and an actually migrated isolated SaaS
fixture. Nothing under its private temporary directory is an upload artifact.
"""
import argparse
from datetime import datetime,timedelta,timezone
from html.parser import HTMLParser
import hashlib
from http.cookiejar import CookieJar
import json
import os
from pathlib import Path
import secrets
import re
import stat
import ssl
import subprocess
import sys
import tempfile
import time
import threading
import traceback
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode,urlsplit
from urllib.request import build_opener,HTTPCookieProcessor,Request

ORIGIN='https://localhost:8843'
LOCAL='http://localhost:8790'
_PHASE='startup'
_PRIVATE_STATUS=None


def phase(value):
    global _PHASE
    _PHASE=value


def failure_metadata(error):
    frames=traceback.extract_tb(error.__traceback__)
    frame=frames[-1] if frames else None
    return {'qualification':'paired-tls-http','phase':_PHASE[:80],
            'error_type':type(error).__name__[:80],
            'function':frame.name[:80] if frame else '',
            'line':frame.lineno if frame else 0}


def http_client():
    return build_opener(HTTPCookieProcessor(CookieJar()))


def csrf_token(html):
    class TokenParser(HTMLParser):
        token=None
        def handle_starttag(self,tag,attrs):
            values=dict(attrs)
            if tag=='input' and values.get('name')=='csrfmiddlewaretoken':self.token=values.get('value')
    parser=TokenParser();parser.feed(html)
    if not parser.token:raise RuntimeError('Actual HTTP form did not supply CSRF protection')
    return parser.token


def windows_account(domain,user):
    return domain + chr(92) + user


def checked(args):
    result=subprocess.run(args,capture_output=True,creationflags=0x08000000 if os.name=='nt' else 0)
    if result.returncode:raise RuntimeError('Qualification host operation failed')


def certificates(root):
    from cryptography import x509
    from cryptography.x509.oid import NameOID
    from cryptography.hazmat.primitives import hashes,serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    ca_key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    leaf_key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    now=datetime.now(timezone.utc)
    name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'BrainStore disposable qualification TEST CA '+secrets.token_hex(6))])
    ca=(x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(ca_key.public_key())
        .serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(minutes=5)).not_valid_after(now+timedelta(days=1))
        .add_extension(x509.BasicConstraints(ca=True,path_length=0),critical=True)
        .add_extension(x509.KeyUsage(digital_signature=False,content_commitment=False,key_encipherment=False,
            data_encipherment=False,key_agreement=False,key_cert_sign=True,crl_sign=True,
            encipher_only=None,decipher_only=None),critical=True)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(ca_key.public_key()),critical=False)
        .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()),critical=False)
        .sign(ca_key,hashes.SHA256()))
    leaf=(x509.CertificateBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'localhost')]))
        .issuer_name(name).public_key(leaf_key.public_key()).serial_number(x509.random_serial_number())
        .not_valid_before(now-timedelta(minutes=5)).not_valid_after(now+timedelta(days=1))
        .add_extension(x509.BasicConstraints(ca=False,path_length=None),critical=True)
        .add_extension(x509.KeyUsage(digital_signature=True,content_commitment=False,key_encipherment=True,
            data_encipherment=False,key_agreement=False,key_cert_sign=False,crl_sign=False,
            encipher_only=None,decipher_only=None),critical=True)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(leaf_key.public_key()),critical=False)
        .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()),critical=False)
        .add_extension(x509.SubjectAlternativeName([x509.DNSName('localhost')]),critical=False)
        .add_extension(x509.ExtendedKeyUsage([x509.oid.ExtendedKeyUsageOID.SERVER_AUTH]),critical=False)
        .sign(ca_key,hashes.SHA256()))
    (root/'test-ca.cer').write_bytes(ca.public_bytes(serialization.Encoding.DER))
    (root/'leaf.pem').write_bytes(leaf.public_bytes(serialization.Encoding.PEM))
    (root/'leaf-key.pem').write_bytes(leaf_key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
    return ca.fingerprint(hashes.SHA1()).hex()  # Windows certificate-store identifier, not a signature algorithm.


def task_sync_verified(local,receipt,status,started):
    try:
        from uuid import UUID
        task=str(UUID(local['task_id']))
        return (str(UUID(receipt['task_id']))==task and receipt['count']==1
                and local['captured_count']>0 and local['unacked_count']==0
                and status['state']=='CONNECTED' and status['pending_count']==0
                and datetime.fromisoformat(status['last_contact_at'])>=started)
    except (KeyError,ValueError,TypeError):return False


def local_task_snapshot(database,title,node):
    import psycopg
    with psycopg.connect(dbname=database['NAME'],user=database['USER'],password=database['PASSWORD'],
                         host=database['HOST'],port=database['PORT'],connect_timeout=10) as connection:
        with connection.cursor() as cursor:
            cursor.execute('SELECT t.id FROM espace_task t JOIN iam_user u ON u.id=t.user_id WHERE t.title=%s AND u.username=%s',
                           (title,'local.employee'))
            rows=cursor.fetchall()
            if len(rows)!=1:raise RuntimeError('Employee HTTP task did not persist exactly once locally')
            task=str(rows[0][0])
            cursor.execute('SELECT COUNT(*),COUNT(*) FILTER (WHERE synced_at IS NULL) FROM sync_changelog WHERE entity=%s AND object_id=%s AND origin_node=%s',
                           ('espace.task',task,node))
            captured,unacked=cursor.fetchone()
            return {'task_id':task,'captured_count':captured,'unacked_count':unacked}


def booking_read_tree(tree):
    privileges={key:['read'] for key,verbs in tree['privileges'].items()
                if key.startswith('BOOKING/') and 'read' in verbs}
    functions=[key.split('/',1)[1] for key in privileges]
    return {'modules':['BOOKING'],'functions':{'BOOKING':functions},'privileges':privileges}


def serve(root):
    import django
    django.setup()
    from django.conf import settings
    from django.core.management import call_command
    from django.core.files.base import ContentFile
    from django.utils import timezone as django_timezone
    from apps.tenancy.context import tenant_scope,TenantScope
    from apps.tenancy.provisioning import provision_company,run_provisioning
    from apps.tenancy.invitations import issue_owner_invite,accept_owner_invite
    from apps.iam.models import User,Profile
    from apps.core.models import Company,Branch
    from apps.plateforme import manifests
    from apps.plateforme.services.catalogue import sync_catalog
    from apps.plateforme.services.licences import issue
    from apps.iam.services.privileges import grant_full,save_profile_tree
    from apps.agency.pairing import issue_pairing
    phase('cloud-control-migration')
    call_command('saas_init',username='general',email='general@example.test',password_file=str(root/'password.txt'),verbosity=0)
    password=(root/'password.txt').read_text()
    with tenant_scope(TenantScope.control()):
        general=User.objects.get(username='general')
        phase('cloud-company-provisioning')
        job=run_provisioning(provision_company(general,dict(name='TLS qualification company',code='TLSQA',slug='tls-qualification',country='CM',language='fr-FR',city='Douala',admin_username='admin',admin_email='admin@example.test',admin_last_name='Owner',modules=['ADMIN']),secrets.token_hex(16)))
        if job.status!='READY':raise RuntimeError('Migrated test company provisioning failed')
        job.tenant.refresh_from_db();tenant=job.tenant
        invitation=issue_owner_invite(tenant,general)
    with tenant_scope(TenantScope(tenant.pk,tenant.slug,tenant.database_alias)):
        phase('cloud-owner-employee-licence-seed')
        owner=accept_owner_invite(invitation,password)
        company=Company.objects.get(pk=tenant.company_id)
        branch=Branch.objects.create(company=company,code='TLS',name='TLS qualification agency',city='Douala')
        staff=User(company=company,username='local.employee',work_email='employee@example.test',last_name='Employee',default_branch=branch,must_change_password=False,password_changed_at=django_timezone.now())
        staff.set_password(password);staff.save();staff.branches.add(branch)
        profile=Profile.objects.create(company=company,name='BOOKING employee');staff.profiles.add(profile)
        manifest=manifests.get('BOOKING');sync_catalog(manifest)
        licence=issue(company.code,'BOOKING',max_users=20,max_branches=3)
        permissions=booking_read_tree(grant_full(profile,['BOOKING']))
        sync_catalog(manifests.get('ADMIN'))
        permissions['modules'].append('ADMIN')
        permissions['functions']['ADMIN']=['modules']
        permissions['privileges']['ADMIN/modules']=['read']
        save_profile_tree(profile,permissions,owner)
        from apps.core.crypto import encrypt
        from apps.iam import mfa
        from apps.iam.models import MfaDevice
        recovery,hashes=mfa.new_recovery_codes()
        MfaDevice.objects.create(user=owner,secret_enc=encrypt(mfa.new_secret()),
                                 enabled_at=django_timezone.now(),recovery_hashes=hashes)
        from django.test import override_settings
        from apps.iam.mfa import requires_mfa
        with override_settings(REQUIRE_PRIVILEGED_MFA=True):
            if requires_mfa(staff):raise RuntimeError('Read-only employee fixture unexpectedly requires privileged MFA')
        company.settings.logo.save('tls-proof.txt',ContentFile(b'actual-tls-private-media-proof'),save=True)
        approval=issue_pairing(company,branch,owner,company_url=ORIGIN+'/tls-qualification/')
        (root/'offer.json').write_text(json.dumps({'booking_key':licence,'mfa_recovery':recovery[0],'sync_token':approval.synchronization_token,'licence_code':issue(company.code,'ADMIN'),'company_id':str(company.pk),'branch_id':str(branch.pk)}))
    # Observe the actual scoped cloud row; never create a cloud receipt by writing a Task.
    def observe_task_receipt():
        from django.db import connections
        from apps.espace.models import Task
        while True:
            request_file=root/'task-request.json'
            if request_file.is_file():
                try:
                    requested=json.loads(request_file.read_text())
                    with tenant_scope(TenantScope(tenant.pk,tenant.slug,tenant.database_alias)):
                        ids=list(Task.objects.filter(company_id=company.pk,title=requested['title'],user__username='local.employee').values_list('pk',flat=True))
                    if len(ids)==1 and str(ids[0])==requested['task_id']:
                        temporary=root/'task-receipt.tmp'
                        temporary.write_text(json.dumps({'task_id':str(ids[0]),'count':len(ids)}))
                        os.replace(temporary,root/'task-receipt.json')
                except Exception:
                    pass  # Absence of a scoped receipt fails the bounded controller check.
                finally:connections.close_all()
            time.sleep(2)
    threading.Thread(target=observe_task_receipt,daemon=True).start()
    from django.core.wsgi import get_wsgi_application
    from wsgiref.simple_server import make_server,WSGIRequestHandler,WSGIServer
    from socketserver import ThreadingMixIn
    class QuietHandler(WSGIRequestHandler):
        def log_message(self,*args):pass
    class ThreadedServer(ThreadingMixIn,WSGIServer):daemon_threads=True
    application=get_wsgi_application()
    def tls_application(environ,start_response):
        environ['HTTPS']='on';environ['wsgi.url_scheme']='https'
        return application(environ,start_response)
    phase('cloud-tls-server')
    context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);context.load_cert_chain(root/'leaf.pem',root/'leaf-key.pem')
    with make_server('127.0.0.1',8843,tls_application,server_class=ThreadedServer,handler_class=QuietHandler) as server:
        server.socket=context.wrap_socket(server.socket,server_side=True)
        (root/'listening').write_text('ready')
        server.serve_forever()


def safe_private_http_error(root):
    try:
        root=Path(root);state=root/'state';path=state/'last-http-error.json'
        for candidate in (root,state,path):
            if candidate.is_symlink() or getattr(candidate,'is_junction',lambda:False)():raise ValueError('Linked diagnostic')
        descriptor=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0))
        with os.fdopen(descriptor,'rb') as source:
            info=os.fstat(source.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_size>32768:raise ValueError('Invalid diagnostic')
            value=json.loads(source.read(32769))
        if value.get('format')!='brainstore-agency-http-error/1':raise ValueError('Unknown diagnostic')
        timestamp=datetime.fromisoformat(value['timestamp']).isoformat()
        if len(timestamp)>40:raise ValueError('Invalid timestamp')
        exceptions=value['exceptions']
        if not isinstance(exceptions,list) or not 1<=len(exceptions)<=4:raise ValueError('Invalid chain')
        def identifier(value,limit):
            if not isinstance(value,str) or not re.fullmatch(r'[A-Za-z0-9_.<>-]{1,'+str(limit)+'}',value):raise ValueError('Invalid identifier')
            return value
        result=[]
        for error in exceptions:
            frames=error['frames']
            if not isinstance(frames,list) or len(frames)>12:raise ValueError('Invalid frames')
            sanitized=[]
            for frame in frames:
                line=frame['line']
                if type(line) is not int or not 0<=line<=10000000:raise ValueError('Invalid location')
                sanitized.append({'file':identifier(frame['file'],120),'function':identifier(frame['function'],80),'line':line})
            result.append({'class':identifier(error['class'],80),'frames':sanitized})
        return {'format':value['format'],'timestamp':timestamp,'exceptions':result}
    except Exception:return {'unavailable':True}


def http_evidence(label,status,url):
    return {'qualification':'paired-tls-http','request':label,'status':status,
            'final_path':urlsplit(url).path[:200]}


def unlock_session(opener,origin):
    """An idle employee session locks (HTTP 423); unlock it with the password, as the lock screen does."""
    jar=next((h.cookiejar for h in opener.handlers if isinstance(h,HTTPCookieProcessor)),None)
    token=next((c.value for c in (jar or []) if c.name=='csrftoken'),'')
    request=Request(origin+'/moi/session/deverrouiller/',data=urlencode({'password':opener.unlock_password}).encode(),
                    headers={'Referer':origin+'/','X-CSRFToken':token,'X-Requested-With':'fetch'})
    try:
        with opener.open(request,timeout=60) as response:return response.status==200
    except (HTTPError,URLError,OSError):return False


def http(opener,path,fields=None,headers=None,evidence=None,*,origin=LOCAL,_unlocked=False):
    data=None if fields is None else urlencode(fields).encode()
    request=Request(origin+path,data=data,headers={'Referer':origin+path,**(headers or {})})
    try:
        with opener.open(request,timeout=300) as response:
            if evidence:print(json.dumps(http_evidence(evidence,response.status,response.geturl())),flush=True)
            status=response.status if fields is not None or response.geturl()==origin+path else 302
            return status,response.read().decode('utf-8')
    except HTTPError as error:
        if error.code==423 and not _unlocked and getattr(opener,'unlock_password',None) and unlock_session(opener,origin):
            return http(opener,path,fields,headers,evidence,origin=origin,_unlocked=True)
        if evidence:print(json.dumps(http_evidence(evidence,error.code,error.geturl())),flush=True)
        return error.code,error.read().decode('utf-8')
    except (URLError,OSError):
        if evidence:print(json.dumps(http_evidence(evidence,0,'')),flush=True)
        return 0,''


def activate_booking(offer,password):
    """Use the designated company's owner login, MFA and CSRF-protected licence form."""
    cloud=http_client()
    prefix='/tls-qualification'
    login=prefix+'/connexion/'
    mfa_path=prefix+'/moi/securite/mfa/'
    catalogue=prefix+'/configuration/licences/?'+urlencode({'agency':offer['branch_id'],'module':'BOOKING'})
    status,page=http(cloud,login,origin=ORIGIN)
    if status!=200:raise RuntimeError('Cloud login unavailable')
    http(cloud,login,{'csrfmiddlewaretoken':csrf_token(page),'username':'admin',
                      'password':password,'next':catalogue},origin=ORIGIN)
    status,page=http(cloud,mfa_path,origin=ORIGIN)
    if status!=200 or 'name="otp_code"' not in page:raise RuntimeError('Owner MFA challenge unavailable')
    http(cloud,mfa_path,{'csrfmiddlewaretoken':csrf_token(page),'action':'verify',
                         'otp_code':offer['mfa_recovery']},origin=ORIGIN)
    status,page=http(cloud,catalogue,origin=ORIGIN)
    if status!=200 or 'name="licence_code"' not in page:raise RuntimeError('Owner agency catalogue unavailable')
    status,page=http(cloud,catalogue,{'csrfmiddlewaretoken':csrf_token(page),'action':'licence',
                                     'module':'BOOKING','licence_code':offer['booking_key']},origin=ORIGIN)
    if status!=200 or 'Licence enregistrée.' not in page:raise RuntimeError('Agency licence activation failed')


def qualify(instance_root,report_path,installer):
    original_digest=hashlib.sha256(installer.read_bytes()).hexdigest()
    erp=Path(__file__).resolve().parents[2]
    sys.path.insert(0,str(erp))
    from apps.agency.runtime_setup import load_instance
    phase('installed-instance-preflight')
    instance=load_instance(instance_root)
    if instance['state']!='UNPAIRED':raise RuntimeError('Qualification requires a fresh unpaired installed service')
    if instance.get('uplink_base_url','').rstrip('/')!=ORIGIN:raise RuntimeError('Fresh installer did not pin the operator-provided HTTPS origin')
    opener=http_client()
    phase('initial-universal-wizard')
    status,page=http(opener,'/setup/')
    if status!=200 or any(f'name="{field}"' not in page for field in ('licence_code','sync_token')):
        raise RuntimeError('Installed first-run form lacks activation fields')
    thumbprint=None;worker=None
    with tempfile.TemporaryDirectory(prefix='brainstore-private-tls-') as temporary:
        root=Path(temporary)
        phase('private-disposable-fixture-acl')
        identity=windows_account(os.environ['USERDOMAIN'],os.environ['USERNAME'])
        checked(['icacls.exe',str(root),'/inheritance:r','/grant:r',identity+':(OI)(CI)F','*S-1-5-18:(OI)(CI)F','*S-1-5-32-544:(OI)(CI)F'])
        try:
            phase('test-ca-profile-and-machine-trust')
            thumbprint=certificates(root)
            checked(['certutil.exe','-addstore','Root',str(root/'test-ca.cer')])
            password='Test-Only-'+secrets.token_urlsafe(24)+'@2026'
            (root/'password.txt').write_text(password)
            configuration="from config.settings.base import *\nSAAS_ENABLED=True\nSAAS_ALLOW_SQLITE=True\nREQUIRE_PRIVILEGED_MFA=True\nEMAIL_BACKEND='django.core.mail.backends.dummy.EmailBackend'\nALLOWED_HOSTS=['localhost']\nSAAS_PUBLIC_ORIGIN="+repr(ORIGIN)+'\n'
            configuration+='DATABASES='+repr({'default':{'ENGINE':'django.db.backends.sqlite3','NAME':str(root/'control.sqlite3')}})+'\n'
            for key,directory in [('TENANT_CONFIG_ROOT','connections'),('TENANT_DATABASE_ROOT','databases'),('TENANT_KEY_ROOT','keys'),('TENANT_LOCK_ROOT','locks'),('MEDIA_ROOT','media'),('BACKUP_ROOT','backups'),('LOG_ROOT','logs')]:configuration+=key+'='+repr(str(root/directory))+'\n'
            configuration+='SECRET_KEY='+repr(secrets.token_urlsafe(48))+'\nLICENCE_SECRET='+repr(secrets.token_urlsafe(48))+'\n'
            (root/'tls_cloud_settings.py').write_text(configuration)
            env=dict(os.environ,DJANGO_SETTINGS_MODULE='tls_cloud_settings',PYTHONPATH=os.pathsep.join([str(root),str(erp)]))
            phase('migrated-cloud-worker-startup')
            worker=subprocess.Popen([sys.executable,str(Path(__file__).resolve()),'--serve',str(root)],cwd=erp,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=0x08000000)
            deadline=time.monotonic()+600
            while not (root/'listening').exists():
                if worker.poll() is not None or time.monotonic()>deadline:
                    diagnostic=root/'worker-failure.json'
                    if diagnostic.is_file():
                        value=json.loads(diagnostic.read_bytes()[:4096])
                        safe={key:str(value.get(key,''))[:80] for key in ('phase','error_type','function','line')}
                        print(json.dumps({'qualification':'disposable-cloud-worker',**safe}),file=sys.stderr)
                    raise RuntimeError('Disposable migrated TLS cloud failed to start')
                time.sleep(1)
            offer=json.loads((root/'offer.json').read_text())
            status,page=http(opener,'/setup/')
            phase('actual-csrf-wizard-post')
            status,page=http(opener,'/setup/',{'csrfmiddlewaretoken':csrf_token(page),'licence_code':offer['licence_code'],'sync_token':offer['sync_token']})
            phase('verified-ready-transition')
            deadline=time.monotonic()+90
            while load_instance(instance_root)['state']!='READY':
                if time.monotonic()>deadline:raise RuntimeError('Real wizard pairing/bootstrap did not reach verified readiness')
                time.sleep(1)
            current=load_instance(instance_root)
            if current.get('uplink_base_url','').rstrip('/')!=ORIGIN.rstrip('/'):raise RuntimeError('Installer did not retain the entered HTTPS origin')
            if current['installation_id']!=instance['installation_id'] or current['company_id']!=offer['company_id'] or current['branch_id']!=offer['branch_id']:raise RuntimeError('Paired identity differs')
            phase('employee-login-and-module-access')
            # New cookie jar after the scoped service reload; actual HTTP sessions only.
            opener=http_client()
            deadline=time.monotonic()+60
            while True:
                status,page=http(opener,'/connexion/')
                if status==200:break
                if time.monotonic()>deadline:raise RuntimeError('Login unavailable after verified READY restart')
                time.sleep(1)
            status,page=http(opener,'/connexion/',{'csrfmiddlewaretoken':csrf_token(page),'username':'local.employee','password':password},evidence='employee-login-post')
            opener.unlock_password=password  # the session locks while the slow runner waits
            if status>=500:print(json.dumps({'qualification':'installed-http-exception','metadata':safe_private_http_error(instance_root)}),flush=True)
            phase('admin-only-employee-catalogue')
            if http(opener,'/transport/')[0]!=403:raise RuntimeError('Booking accessible before activation')
            status,page=http(opener,'/securite/modules/',evidence='administration-module-catalogue')
            if status!=200 or 'Inclus avec le logiciel' not in page or 'Licence requise' not in page:
                raise RuntimeError('Agency catalogue lacks Administration or inactive modules')
            phase('owner-mfa-catalogue-activation')
            activate_booking(offer,password)
            status=http(opener,'/comptabilite/')[0]
            if status!=403:
                print(json.dumps({'qualification':'unlicensed-accounting-status','status':status}),flush=True)
                raise RuntimeError('Unlicensed ACCOUNTING was not denied')
            if http(opener,'/platform/')[0]!=404:raise RuntimeError('Cloud platform was exposed on agency')
            phase('background-tls-heartbeat-and-grant-refresh')
            deadline=time.monotonic()+180
            while True:
                try:sync_status=json.loads((instance_root/'state'/'sync-status.json').read_text())
                except (OSError,ValueError):sync_status={}
                if (sync_status.get('state')=='CONNECTED' and sync_status.get('last_contact_at')
                        and sync_status.get('reference_refresh_at') and sync_status.get('pending_count')==0
                        and http(opener,'/transport/')[0]==200):break
                if time.monotonic()>deadline:
                    # Non-secret worker state, so a failed run says why it never confirmed.
                    print(json.dumps({'qualification':'sync-status-at-timeout','status':{k:sync_status.get(k) for k in
                        ('state','error','pending_count','blocked_count','last_contact_at','reference_refresh_at')},
                        'transport':http(opener,'/transport/')[0]}),flush=True)
                    raise RuntimeError('Background scoped TLS heartbeat/synchronization did not confirm zero pending work')
                time.sleep(2)
            if http(opener,'/transport/')[0]!=200:raise RuntimeError('BOOKING access failed after background verified grant refresh')
            phase('employee-task-csrf-create')
            task_path='/moi/calendrier/nouvelle/'
            status,page=http(opener,task_path,headers={'X-Requested-With':'fetch'})
            if status!=200:raise RuntimeError('Actual employee task form unavailable')
            title='TLS sync task '+secrets.token_hex(16)
            started=datetime.now(timezone.utc)
            status,page=http(opener,task_path,{'csrfmiddlewaretoken':csrf_token(page),'title':title,
                'priority':'3','due_date':started.date().isoformat(),'due_time':'09:00',
                'description':'Disposable HTTP upload qualification'},headers={'X-Requested-With':'fetch'})
            if status!=200 or 'redirect' not in json.loads(page):raise RuntimeError('Employee HTTP task creation refused')
            database=load_instance(instance_root)['database']
            local=local_task_snapshot(database,title,instance['installation_id'])
            temporary=root/'task-request.tmp'
            temporary.write_text(json.dumps({'title':title,'task_id':local['task_id']}))
            os.replace(temporary,root/'task-request.json')
            phase('employee-task-cloud-uuid-and-local-ack')
            deadline=time.monotonic()+180
            while True:
                local=local_task_snapshot(database,title,instance['installation_id'])
                try:receipt=json.loads((root/'task-receipt.json').read_text())
                except (OSError,ValueError):receipt={}
                try:sync_status=json.loads((instance_root/'state'/'sync-status.json').read_text())
                except (OSError,ValueError):sync_status={}
                if task_sync_verified(local,receipt,sync_status,started):break
                if time.monotonic()>deadline:raise RuntimeError('Actual employee task UUID upload and local acknowledgment not confirmed')
                time.sleep(2)
            phase('private-media-and-artifact-integrity')
            media=list((instance_root/'media').rglob('tls-proof*'))
            if not any(path.read_bytes()==b'actual-tls-private-media-proof' for path in media if path.is_file()):raise RuntimeError('Initial scoped private media bytes missing')
            if hashlib.sha256(installer.read_bytes()).hexdigest()!=original_digest:raise RuntimeError('Qualification changed the installer artifact')
            release=json.loads((Path(os.environ['ProgramFiles'])/'BrainStore'/'Agency'/'release.json').read_text())
            if release.get('uplink_base_url'):raise RuntimeError('Qualification must preserve an unconfigured installed release')
            report={'installerSha256':original_digest,'adminOnlyBootstrap':True,'bookingDeniedBeforeActivation':True,'agencyCatalogueAccessible':True,'ownerMfaAgencyLicencePost':True,'actualWizardCsrfPost':True,'verifiedTlsPairing':True,'assignedEmployeeHttpLogin':True,'bookingHttpRead':True,'accountingHttpDenied':True,'platformHttpDenied':True,'initialPrivateMediaBytes':True,'backgroundTlsSyncConnected':True,'verifiedGrantRefreshPreservedBooking':True,'pendingCount':0,'employeeTaskHttpCreated':True,'employeeTaskCloudUuid':local['task_id'],'employeeTaskLocalChangeAcknowledged':True,'universalInstaller':True,'uplinkSuppliedAtInstallation':True,'actualReboot':'not-tested','browserVisual':'not-tested','LAN':'not-tested'}
            report_path.write_text(json.dumps(report))
        finally:
            if worker is not None:
                worker.terminate()
                try:worker.wait(timeout=20)
                except subprocess.TimeoutExpired:worker.kill();worker.wait()
            if thumbprint is not None:checked(['certutil.exe','-delstore','Root',thumbprint])


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--serve',type=Path);parser.add_argument('--instance',type=Path);parser.add_argument('--report',type=Path);parser.add_argument('--installer',type=Path);args=parser.parse_args()
    if os.name!='nt' or os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('RUNNER_ENVIRONMENT')!='github-hosted':raise RuntimeError('Disposable hosted Windows qualification only')
    if args.serve:
        global _PRIVATE_STATUS
        _PRIVATE_STATUS=args.serve/'worker-failure.json'
        serve(args.serve)
    else:qualify(args.instance,args.report,args.installer)

if __name__=='__main__':
    try:main()
    except Exception as error:
        diagnostic=failure_metadata(error)
        if _PRIVATE_STATUS is not None:
            try:_PRIVATE_STATUS.write_text(json.dumps(diagnostic))
            except OSError:pass
        print(json.dumps(diagnostic),file=sys.stderr)
        raise SystemExit(1)
