"""Production agency executable interface used by installer and SCM services."""
import argparse
import json
import os
from pathlib import Path
import sys
import threading
import time

from .runtime_setup import initialize, load_instance, validate_root


def parser():
    result = argparse.ArgumentParser(description='BrainStore Agency runtime')
    result.add_argument('mode', choices=('web', 'sync', 'backup', 'health', 'setup'))
    default = os.environ.get('BRAINSTORE_AGENCY_DATA_DIR')
    if default is None and os.name == 'nt':
        default = str(Path(os.environ['ProgramData']) / 'BrainStore' / 'Agency')
    result.add_argument('--data-dir', type=Path, default=default)
    result.add_argument('--initialize', action='store_true')
    result.add_argument('--postgres-bin', type=Path)
    result.add_argument('--non-interactive', action='store_true')
    return result


def configure(root):
    instance = load_instance(root)
    if not instance.get('setup_complete'):
        raise RuntimeError('Agency host provisioning is incomplete')
    os.environ['BRAINSTORE_AGENCY_DATA_DIR'] = str(root)
    os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings.agency'
    import django
    django.setup()
    from .diagnostics import install
    install(root)
    return instance


def health(root):
    instance = configure(root)
    from django.db import connection
    with connection.cursor() as cursor:
        cursor.execute('SELECT 1')
        cursor.fetchone()
    if instance['state'] == 'READY':
        from .sync_loop import run  # noqa: F401; missing worker is unhealthy
    return {'database': 'ready', 'state': instance['state'], 'installation_id': instance['installation_id']}


def restart_web(root):
    from .process_control import request_service_restart
    request_service_restart()
    arguments = [sys.executable]
    if not getattr(sys, 'frozen', False): arguments += ['-m', 'apps.agency.runtime']
    os.execv(sys.executable, arguments + ['web', '--data-dir', str(root)])


def maybe_restart_web(root, initial, *, restart=None):
    from .enrollment import enrollment_lock, EnrollmentError
    keys = ('state', 'company_id', 'branch_id', 'company_slug', 'company_url',
            'bind_host', 'lan', 'port', 'allowed_hosts', 'csrf_trusted_origins', 'cache_epoch')
    def changed(current):
        return current['state'] == 'READY' and any(current.get(key) != initial.get(key) for key in keys)
    if not changed(load_instance(root)): return False
    try:
        # Never interrupt the transaction/files/grant phase of local enrollment.
        with enrollment_lock(root):
            if not changed(load_instance(root)): return False
            (restart or restart_web)(root)
            return True
    except EnrollmentError:
        return False


def web(root):
    instance = configure(root)
    from django.core.wsgi import get_wsgi_application
    from waitress import create_server
    # StaticFilesHandler relies on development finders; use only collected asset
    # bytes and Django's safe path joining through the dedicated WSGI adapter.
    from django.conf import settings
    from django.views.static import serve
    from django.core.handlers.wsgi import WSGIRequest
    app = get_wsgi_application()

    def application(environ, start_response):
        path = environ.get('PATH_INFO', '')
        if path.startswith('/static/'):
            response = serve(WSGIRequest(environ), path[len('/static/'):], document_root=settings.STATIC_ROOT)
            start_response(f'{response.status_code} {response.reason_phrase}', list(response.items()))
            return response
        return app(environ, start_response)

    # Pairing and setup stay on this computer; a paired branch server listens on the LAN.
    if instance['state'] != 'READY':
        host = '127.0.0.1'
    else:
        host = '0.0.0.0' if instance.get('lan') else instance.get('bind_host', '127.0.0.1')
    server = create_server(application, host=host, port=int(instance.get('port', 8790)), threads=8,
                           clear_untrusted_proxy_headers=True)
    initial = instance

    def reload_configuration():
        while True:
            time.sleep(2)
            try:
                maybe_restart_web(root, initial)
            except (OSError, ValueError):
                continue
    threading.Thread(target=reload_configuration, daemon=True).start()
    server.run()


def main(argv=None):
    args = parser().parse_args(argv)
    if args.data_dir is None: raise ValueError('--data-dir is required')
    root = validate_root(args.data_dir)
    if args.mode == 'setup':
        if args.initialize:
            if args.postgres_bin is None: raise ValueError('--postgres-bin is required for initialization')
            initialize(root, args.postgres_bin)
        else:
            import webbrowser
            webbrowser.open('http://localhost:8790/setup/')
    elif args.mode == 'web': web(root)
    elif args.mode == 'health': print(json.dumps(health(root)))
    elif args.mode == 'sync':
        configure(root)
        from .sync_loop import run
        run(root, once=False)
    elif args.mode == 'backup':
        configure(root)
        # Use a private PostgreSQL dump, never a SQLite/source database fallback.
        import subprocess
        from datetime import datetime, timezone
        instance = load_instance(root)
        database = instance['database']
        executable = Path(sys.executable).parent / 'postgresql' / 'bin' / 'pg_dump.exe'
        destination = root / 'backups' / ('database-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ') + '.dump')
        environment = dict(os.environ, PGPASSWORD=database['PASSWORD'])
        subprocess.run([str(executable), '--format=custom', '--host='+database['HOST'],
                        '--port='+str(database['PORT']), '--username='+database['USER'],
                        '--file='+str(destination), database['NAME']], env=environment, check=True,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                        creationflags=0x08000000 if os.name == 'nt' else 0)
        import zipfile
        archive = destination.with_suffix('.zip')
        temporary = archive.with_suffix('.zip.partial')
        with zipfile.ZipFile(temporary, 'w', compression=zipfile.ZIP_DEFLATED) as backup:
            backup.write(destination, 'database.dump')
            for path in root.rglob('*'):
                relative = path.relative_to(root)
                if relative.parts[0] in {'backups', 'logs'}: continue
                if path.is_symlink(): raise RuntimeError('Backup refuses linked instance files')
                if path.is_file(): backup.write(path, 'instance/' + relative.as_posix())
            backup.writestr('manifest.json', json.dumps({'format': 'brainstore-agency-backup/1',
                'installation_id': instance['installation_id'], 'contains_private_recovery_material': True,
                'live_snapshot': True, 'restore_drill': 'required'}))
        os.replace(temporary, archive)
        destination.unlink()
        print(json.dumps({'backup': str(archive), 'contains_private_recovery_material': True,
                          'restore_drill': 'required'}))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except Exception as error:
        # Exceptions may contain database credentials or pairing material.
        import traceback
        frames = [f'{Path(frame.f_code.co_filename).name}:{line}:{frame.f_code.co_name}'
                  for frame,line in traceback.walk_tb(error.__traceback__)]
        # Function locations only: no exception text, source lines, locals or secrets.
        print('Agency runtime failed: '+type(error).__name__+' ['+' > '.join(frames)+']', file=sys.stderr)
        raise SystemExit(1)
