"""Windows host provisioning. No customer data or vendor issuance secrets."""
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time
import uuid

FORMAT = 'brainstore-agency-instance/1'
DB_SERVICE = 'BrainStoreDatabase'


def validate_root(root):
    root = Path(root)
    if not root.is_absolute() or root == Path(root.anchor):
        raise ValueError('An absolute private instance directory is required')
    return root


def new_instance():
    release_file = Path(sys.executable).parent / 'release.json'
    release = json.loads(release_file.read_text(encoding='utf-8')) if release_file.is_file() else {}
    return {'format': FORMAT, 'installation_id': str(uuid.uuid4()), 'state': 'UNPAIRED',
            'company_id': None, 'branch_id': None, 'company_slug': None, 'company_url': None,
            'uplink_base_url': os.environ.get('BRAINSTORE_UPLINK_URL', release.get('uplink_base_url', '')),
            'bind_host': '127.0.0.1', 'port': 8790, 'setup_complete': False,
            # Branch server by default: once paired it serves the branch's other computers.
            'lan': os.environ.get('BRAINSTORE_LAN', '1') != '0',
            'local_licence_validation_secret': secrets.token_urlsafe(64),
            'django_secret_key': secrets.token_urlsafe(64)}


def write_instance(root, instance):
    root = validate_root(root)
    descriptor, temporary = tempfile.mkstemp(dir=root, prefix='.instance-', suffix='.tmp')
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as output:
            json.dump(instance, output)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary, root / 'instance.json')
    finally:
        if Path(temporary).exists(): Path(temporary).unlink()


def load_instance(root):
    instance = json.loads((validate_root(root) / 'instance.json').read_text(encoding='utf-8'))
    if instance.get('format') != FORMAT or instance.get('state') not in {'UNPAIRED', 'BOOTSTRAPPING', 'READY'}:
        raise ValueError('Unsupported agency instance configuration')
    uuid.UUID(instance['installation_id'])
    return instance


def checked(arguments):
    # Suppress child output: database errors may include connection secrets.
    result = subprocess.run([str(arg) for arg in arguments], capture_output=True,
                            creationflags=0x08000000 if os.name == 'nt' else 0)
    if result.returncode:
        # Operation names are fixed executable names; never emit arguments/output.
        print('Host provisioning operation failed: '+Path(str(arguments[0])).name, file=sys.stderr)
        raise RuntimeError('Host provisioning operation failed')


def protect(path, identities=()):
    checked(['icacls.exe', path, '/inheritance:r', '/grant:r',
             '*S-1-5-18:(OI)(CI)F', '*S-1-5-32-544:(OI)(CI)F',
             *[f'{identity}:(OI)(CI)M' for identity in identities]])


def installer_identity():
    import win32api
    import win32con
    import win32security
    token=win32security.OpenProcessToken(win32api.GetCurrentProcess(),win32con.TOKEN_QUERY)
    try:
        sid=win32security.GetTokenInformation(token,win32security.TokenUser)[0]
        return '*'+win32security.ConvertSidToStringSid(sid)
    finally:
        token.Close()


def migrate_schema():
    from django.core.management import call_command
    from apps.tenancy.context import tenant_scope, TenantScope
    with tenant_scope(TenantScope.agency()):
        call_command('migrate', interactive=False, verbosity=0)


def initialize(root, postgres_bin):
    if os.name != 'nt': raise RuntimeError('Native Windows provisioning required')
    import ctypes
    if not ctypes.windll.shell32.IsUserAnAdmin(): raise RuntimeError('Administrator setup rights required')
    root = validate_root(root)
    postgres_bin = Path(postgres_bin).resolve(strict=True)
    for executable in ('initdb.exe', 'pg_ctl.exe', 'postgres.exe', 'pg_dump.exe'):
        if not (postgres_bin / executable).is_file(): raise ValueError('Incomplete PostgreSQL runtime')
    if (root / 'instance.json').exists():
        raise RuntimeError('Existing instance requires controlled repair; data preserved')
    dbroot = root.parent / 'AgencyDatabase'
    if dbroot.exists(): raise RuntimeError('Existing database preserved; recovery required')
    from apps.agency.enrollment import https_origin
    instance = new_instance()
    instance['uplink_base_url'] = https_origin(instance['uplink_base_url'])
    root.mkdir(parents=True, exist_ok=True)
    dbroot.mkdir()
    protect(root)
    # initdb re-executes with Administrators disabled. Give its actual user
    # temporary access instead of depending on the elevated group membership.
    installer=installer_identity()
    protect(dbroot,[installer])
    for directory in ('media', 'backups', 'logs', 'state', 'company-keys', 'capture-locks'):
        (root / directory).mkdir(exist_ok=True)
    owner_password, app_password = secrets.token_urlsafe(48), secrets.token_urlsafe(48)
    password_file = dbroot / 'owner-password'
    password_file.write_text(owner_password, encoding='utf-8')
    dbdata = dbroot / 'data'
    try:
        checked([postgres_bin / 'initdb.exe', '-D', dbdata, '-U', 'brainstore_owner',
                 '--pwfile', password_file, '--auth-host=scram-sha-256', '--auth-local=scram-sha-256', '--encoding=UTF8'])
    finally:
        # The random superuser password is never made available to app services.
        password_file.unlink(missing_ok=True)
    with (dbdata / 'postgresql.conf').open('a', encoding='utf-8') as config:
        config.write("\nlisten_addresses = '127.0.0.1'\nport = 55432\npassword_encryption = 'scram-sha-256'\n")
    checked([postgres_bin / 'pg_ctl.exe', 'register', '-N', DB_SERVICE, '-D', dbdata, '-S', 'auto'])
    checked(['sc.exe', 'config', DB_SERVICE, 'obj=', 'NT SERVICE\\' + DB_SERVICE])
    checked(['sc.exe', 'sidtype', DB_SERVICE, 'unrestricted'])
    protect(dbroot, ['NT SERVICE\\' + DB_SERVICE])
    if installer != '*S-1-5-18':
        checked(['icacls.exe',dbroot,'/remove:g',installer])
    checked(['sc.exe', 'start', DB_SERVICE])
    import psycopg
    connection = None
    for attempt in range(60):
        try:
            connection = psycopg.connect(dbname='postgres', user='brainstore_owner', password=owner_password,
                                         host='127.0.0.1', port=55432, autocommit=True, connect_timeout=2)
            break
        except psycopg.OperationalError:
            time.sleep(1)
    if connection is None: raise RuntimeError('Private PostgreSQL did not become ready')
    from psycopg import sql
    with connection:
        connection.execute(sql.SQL('CREATE ROLE brainstore_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD {}').format(sql.Literal(app_password)))
        connection.execute('CREATE DATABASE brainstore_agency OWNER brainstore_app')
        connection.execute('REVOKE CONNECT ON DATABASE brainstore_agency FROM PUBLIC')
    with psycopg.connect(dbname='brainstore_agency', user='brainstore_owner', password=owner_password,
                         host='127.0.0.1', port=55432, autocommit=True, connect_timeout=10) as database:
        database.execute('REVOKE CREATE ON SCHEMA public FROM PUBLIC')
    instance['database'] = {'ENGINE': 'django.db.backends.postgresql', 'NAME': 'brainstore_agency',
                            'USER': 'brainstore_app', 'PASSWORD': app_password,
                            'HOST': '127.0.0.1', 'PORT': '55432', 'CONN_MAX_AGE': 60}
    write_instance(root, instance)
    os.environ['BRAINSTORE_AGENCY_DATA_DIR'] = str(root)
    os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings.agency'
    import django
    django.setup()
    migrate_schema()
    instance['setup_complete'] = True
    write_instance(root, instance)
    # App accounts are created by SCM registration after successful provisioning.
    return instance
