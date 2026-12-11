#!/usr/bin/env python3
"""Per-workstation HTML/PDF printer. Standard library only; never runs on the ERP server."""
import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import platform
import secrets
import shutil
import sqlite3
import subprocess
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

MAX_BYTES = 2 * 1024 * 1024


class JobConflict(ValueError):
    pass


class JobStore:
    """Persist accepted jobs before spooling; an uncertain result requires an explicit new job."""
    def __init__(self, path):
        self.path = str(path)
        self.lock = threading.Lock()
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS jobs (id TEXT PRIMARY KEY, digest TEXT, state TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)')

    def submit(self, job_id, printer, html, spool):
        digest = hashlib.sha256(json.dumps([printer, html], ensure_ascii=False).encode()).hexdigest()
        with self.lock, sqlite3.connect(self.path) as db:
            previous = db.execute('SELECT digest,state FROM jobs WHERE id=?', (job_id,)).fetchone()
            if previous:
                if previous == (digest, 'printed'):
                    return {'printed': True, 'duplicate': True, 'job_id': job_id}
                raise JobConflict('Résultat incertain ou identifiant déjà utilisé. Vérifiez le document avant de réimprimer.')
            db.execute('INSERT INTO jobs(id,digest,state) VALUES(?,?,?)', (job_id, digest, 'accepted'))
        try:
            spool(printer, html)
        except Exception:
            with sqlite3.connect(self.path) as db:
                db.execute('UPDATE jobs SET state=? WHERE id=?', ('failed', job_id))
            raise
        with sqlite3.connect(self.path) as db:
            db.execute('UPDATE jobs SET state=? WHERE id=?', ('printed', job_id))
        return {'printed': True, 'job_id': job_id}


def list_printers():
    if platform.system() == 'Windows':
        out = subprocess.run(['powershell', '-NoProfile', '-Command',
                              'Get-Printer | Select-Object -ExpandProperty Name'],
                             check=True, capture_output=True, text=True, timeout=15)
        return [line.strip() for line in out.stdout.splitlines() if line.strip()]
    out = subprocess.run(['lpstat', '-a'], check=True, capture_output=True, text=True, timeout=15)
    return [line.split()[0] for line in out.stdout.splitlines() if line.strip()]


def find_browser():
    candidates = [os.environ.get('EDGE_PATH'), os.environ.get('CHROME_PATH'),
                  r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
                  r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
                  r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                  shutil.which('chromium'), shutil.which('google-chrome'), shutil.which('chromium-browser')]
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return candidate
    raise RuntimeError('Chrome/Edge introuvable. Définissez CHROME_PATH ou EDGE_PATH sur ce poste.')


def print_document(printer, html):
    browser = find_browser()
    with tempfile.TemporaryDirectory(prefix='brainstore-print-') as folder:
        path = Path(folder)
        source, pdf = path/'document.html', path/'document.pdf'
        # Canonical ERP documents inline assets. No external navigation is needed for printing.
        source.write_text(html, encoding='utf-8')
        subprocess.run([browser, '--headless', '--disable-gpu', '--disable-extensions',
                        '--no-pdf-header-footer', '--disable-background-networking',
                        '--host-resolver-rules=MAP * ~NOTFOUND',
                        f'--user-data-dir={path / "profile"}', f'--print-to-pdf={pdf}', source.as_uri()],
                       check=True, capture_output=True, timeout=60)
        if not pdf.is_file() or pdf.stat().st_size == 0:
            raise RuntimeError('Le navigateur n’a pas produit de PDF.')
        if platform.system() == 'Windows':
            sumatra = Path(os.environ.get('SUMATRA_PATH', str(Path(__file__).with_name('SumatraPDF.exe'))))
            if not sumatra.is_file():
                raise RuntimeError('SumatraPDF.exe introuvable à côté de print_helper.py.')
            command = [str(sumatra), '-print-to', printer, '-silent', str(pdf)]
        else:
            command = ['lp', '-d', printer, str(pdf)]
        subprocess.run(command, check=True, capture_output=True, timeout=30)


def make_server(*, port=9113, token, origins, state_path, printers=list_printers, spool=print_document):
    allowed = set(origins)
    store = JobStore(state_path)
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, status, data):
            body = json.dumps(data, ensure_ascii=False).encode()
            self.send_response(status)
            origin = self.headers.get('Origin', '')
            if origin in allowed:
                self.send_header('Access-Control-Allow-Origin', origin)
                self.send_header('Vary', 'Origin')
                self.send_header('Access-Control-Allow-Private-Network', 'true')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Print-Token')
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers()
            if status != 204:
                self.wfile.write(body)

        def authorized(self):
            origin = self.headers.get('Origin', '')
            host = self.headers.get('Host', '')
            if urlsplit('http://' + host).hostname not in ('localhost', '127.0.0.1', '::1'):
                return False
            return origin in allowed and hmac.compare_digest(self.headers.get('X-Print-Token', ''), token)

        def do_OPTIONS(self):
            self.send_json(204 if self.headers.get('Origin') in allowed else 403, {})

        def do_GET(self):
            if not self.authorized():
                return self.send_json(403, {'error': 'Origine ou code de jumelage invalide.'})
            if self.path.rstrip('/') != '/printers':
                return self.send_json(404, {'error': 'Introuvable'})
            try:
                self.send_json(200, {'printers': printers()})
            except Exception:
                self.send_json(503, {'error': 'Impossible de lire les imprimantes de ce poste.'})

        def do_POST(self):
            if not self.authorized():
                return self.send_json(403, {'error': 'Origine ou code de jumelage invalide.'})
            if self.path.rstrip('/') != '/print':
                return self.send_json(404, {'error': 'Introuvable'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if length < 1 or length > MAX_BYTES:
                    return self.send_json(413, {'error': 'Document trop volumineux ou vide.'})
                self.connection.settimeout(10)
                data = json.loads(self.rfile.read(length))
                job_id, printer, html = data.get('job_id'), data.get('printer'), data.get('html')
                if not isinstance(job_id, str) or not 1 <= len(job_id) <= 100:
                    raise ValueError('Identifiant de travail requis.')
                if not isinstance(html, str) or not html.strip() or not isinstance(printer, str):
                    raise ValueError('Imprimante et document requis.')
                if printer not in printers():
                    raise ValueError('Cette imprimante n’est pas installée sur ce poste.')
                self.send_json(200, store.submit(job_id, printer, html, spool))
            except JobConflict as error:
                self.send_json(409, {'error': str(error), 'uncertain': True})
            except (ValueError, TypeError, AttributeError) as error:
                self.send_json(400, {'error': str(error)})
            except Exception:
                self.send_json(503, {'error': 'Impression non confirmée. Vérifiez la file avant de réimprimer.', 'uncertain': True})

        def log_message(self, *args):
            pass  # Never log document bodies or personal data.

    return ThreadingHTTPServer(('127.0.0.1', port), Handler)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=9113)
    parser.add_argument('--origin', action='append', required=True, help='Exact ERP origin, e.g. https://erp.example.com')
    parser.add_argument('--state-dir', type=Path, default=Path.home()/'.brainstore-print')
    args = parser.parse_args()
    args.state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    key = args.state_dir/'pairing-token'
    if not key.exists():
        key.write_text(secrets.token_urlsafe(32), encoding='utf-8')
        key.chmod(0o600)
    token = key.read_text(encoding='utf-8').strip()
    print(f'Agent local : http://127.0.0.1:{args.port}\nCode de jumelage : {token}')
    print('Origines autorisées : ' + ', '.join(args.origin))
    server = make_server(port=args.port, token=token, origins=args.origin, state_path=args.state_dir/'jobs.sqlite3')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
