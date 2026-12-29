"""Bounded HTTPS enrollment client. Company routes come from approved release origin."""
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import sys
import tempfile
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, urljoin, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request


class EnrollmentError(Exception):
    pass


def https_origin(value):
    message = "Saisissez une adresse HTTPS sans identifiants, chemin, paramètres ni fragment."
    if not isinstance(value, str) or not re.fullmatch(
        r'https://(?:[A-Za-z0-9.-]+|\[[0-9A-Fa-f:]+\])(?::[0-9]+)?/?', value
    ):
        raise EnrollmentError(message)
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError:
        raise EnrollmentError(message) from None
    if port == 0 or not parsed.hostname:
        raise EnrollmentError(message)
    return value.rstrip('/')


def route_token(origin, token):
    origin = https_origin(origin)
    match = re.fullmatch(r'BS1\.([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)\.([A-Z2-7 -]{32,64})', str(token).strip())
    if match is None:
        raise EnrollmentError("Saisissez le jeton de synchronisation complet de l’entreprise, qui commence par BS1.")
    code = match.group(2).replace('-', '').replace(' ', '')
    if len(code) != 32: raise EnrollmentError("Le jeton de synchronisation est incomplet.")
    return origin.rstrip('/') + '/' + match.group(1) + '/', code


def scoped_file_url(company_url, descriptor):
    if not isinstance(descriptor, dict) or not isinstance(descriptor.get('url'), str):
        raise EnrollmentError("Description de fichier du téléchargement initial invalide.")
    supplied = descriptor['url']
    # Reject ambiguous path encodings before urljoin/remote decoding can change scope.
    decoded = supplied
    for _ in range(3): decoded = unquote(decoded)
    if '\\' in decoded or any(part in {'.', '..'} for part in urlsplit(decoded).path.split('/')):
        raise EnrollmentError("L’adresse d’un fichier du téléchargement initial sort de l’entreprise approuvée.")
    candidate = urljoin(company_url, supplied)
    expected, actual = urlsplit(company_url), urlsplit(candidate)
    if (actual.scheme != 'https' or actual.netloc != expected.netloc or actual.username or actual.password
            or not actual.path.startswith(expected.path) or actual.fragment or actual.query):
        raise EnrollmentError("L’adresse d’un fichier du téléchargement initial sort de l’entreprise approuvée.")
    return candidate


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise EnrollmentError("Le service de l’entreprise a redirigé la demande de façon inattendue. Contactez le support d’installation.")


def request_bytes(url, *, credential=None, schema=None, payload=None, limit=64*1024*1024):
    headers = {'Accept': 'application/json' if payload is not None or credential is None else '*/*'}
    if credential is not None:
        if not re.fullmatch(r'[A-Za-z0-9_-]{32,512}', credential): raise EnrollmentError("Identifiant enregistré de ce poste invalide.")
        headers['Authorization'] = 'Bearer ' + credential
    if schema is not None: headers['X-Schema-Version'] = schema
    data = None if payload is None else json.dumps(payload).encode('utf-8')
    if data is not None: headers['Content-Type'] = 'application/json'
    try:
        with build_opener(NoRedirect()).open(Request(url, data=data, headers=headers), timeout=90) as response:
            body = response.read(limit+1)
            if len(body) > limit: raise EnrollmentError("La réponse de l’entreprise dépasse la taille de transfert autorisée.")
            return body
    except HTTPError as error:
        if error.code in {401,403,409}:
            raise EnrollmentError("L’approbation ou l’identifiant de ce poste a été refusé. Demandez à l’administrateur de l’entreprise un code de renouvellement pour cette installation.") from None
        raise EnrollmentError("Le service de l’entreprise n’a pas pu terminer la configuration. Réessayez après avoir vérifié son état.") from None
    except (URLError, TimeoutError, OSError):
        raise EnrollmentError("La connexion a été interrompue. Si le jeton a déjà été utilisé, demandez un code de renouvellement pour cette même installation ; n’en créez pas une seconde.") from None


def request_json(url, **kwargs):
    try:
        value = json.loads(request_bytes(url, **kwargs))
    except (ValueError, UnicodeError): raise EnrollmentError("La réponse de l’entreprise est invalide.") from None
    if not isinstance(value, dict): raise EnrollmentError("La réponse de l’entreprise est invalide.")
    return value


def save_credential(root, value):
    descriptor, temporary = tempfile.mkstemp(dir=root, prefix='.credential-', suffix='.tmp')
    try:
        with os.fdopen(descriptor, 'w', encoding='utf-8') as output:
            json.dump(value, output)
            output.flush()
            os.fsync(output.fileno())
        os.chmod(temporary, 0o600)
        os.replace(temporary, root / 'credential.json')
    finally:
        if Path(temporary).exists(): Path(temporary).unlink()


@contextmanager
def enrollment_lock(root):
    # OS locks are released after a crash; stale lock files cannot strand setup.
    path = root / '.enrollment.lock'
    with path.open('a+b') as lock:
        if path.stat().st_size == 0: lock.write(b'0'); lock.flush()
        lock.seek(0)
        try:
            if os.name == 'nt':
                import msvcrt
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError: raise EnrollmentError("La configuration est déjà en cours. Attendez la fin de l’opération.") from None
        try: yield
        finally:
            lock.seek(0)
            if os.name == 'nt': msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
            else: fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def enroll(data_dir, sync_token, licence_code):
    from apps.agency.runtime_setup import load_instance, write_instance
    from apps.sync.schema import schema_fingerprint
    from apps.agency.bootstrap import install_bootstrap
    root = Path(data_dir)
    with enrollment_lock(root):
        instance = load_instance(root)
        if instance['state'] == 'READY': raise EnrollmentError("Cette installation est déjà configurée.")
        company_url, code = route_token(instance.get('uplink_base_url', ''), sync_token)
        schema = schema_fingerprint()
        token_digest = hashlib.sha256(sync_token.strip().encode()).hexdigest()
        cache_path = root / 'bootstrap-package.json'
        binding = {'company_url': company_url, 'installation_id': instance['installation_id'],
                   'schema': schema, 'pairing_token_digest': token_digest}
        cached = None
        if cache_path.is_file():
            try:
                cached = json.loads(cache_path.read_text(encoding='utf-8'))
                if cached.get('enrollment') != binding or not isinstance(cached.get('package'), dict):
                    raise ValueError('Cached enrollment binding differs')
            except (ValueError, TypeError, AttributeError):
                raise EnrollmentError("Le téléchargement enregistré exige une reprise contrôlée. Ne remplacez pas cette installation et ne supprimez pas ses données.") from None
        saved_path = root / 'credential.json'
        saved = json.loads(saved_path.read_text(encoding='utf-8')) if saved_path.is_file() else None
        if saved and (saved.get('company_url') != company_url or saved.get('installation_id') != instance['installation_id']):
            raise EnrollmentError("Les identifiants enregistrés appartiennent à une autre entreprise ou installation. Utilisez une reprise contrôlée.")
        if not saved or saved.get('pairing_token_digest') != token_digest:
            release_file = Path(sys.executable).parent / 'release.json'
            release = json.loads(release_file.read_text(encoding='utf-8')) if release_file.is_file() else {}
            result = request_json(company_url+'api/v1/agency/pair/', payload={
                'company_url': company_url, 'code': code, 'licence_code': licence_code,
                'node_identity': {'node_id': instance['installation_id'], 'label': socket.gethostname()[:100],
                                  'version': release.get('version', '0.1.0'), 'schema': schema}})
            if result.get('installation_id') != instance['installation_id'] or result.get('schema') != schema:
                raise EnrollmentError("L’entreprise a renvoyé une autre installation ou un autre schéma. La configuration reste indisponible.")
            credential = result.get('credential')
            if not isinstance(credential, str) or not re.fullmatch(r'[A-Za-z0-9_-]{32,512}', credential):
                raise EnrollmentError("L’entreprise n’a pas renvoyé d’identifiant valide pour ce poste.")
            saved = {'credential': credential, 'installation_id': instance['installation_id'],
                     'company_url': company_url, 'pairing_token_digest': token_digest}
            # Durable scoped credential before any bootstrap transfer: retries can resume.
            save_credential(root, saved)
        instance['state'] = 'BOOTSTRAPPING'
        write_instance(root, instance)
        if cached is None:
            package = request_json(company_url+'api/v1/agency/bootstrap/', credential=saved['credential'], schema=schema)
            cached = {'enrollment': binding, 'package': package}
            # Preserve the exact authenticated snapshot even if installation fails.
            # A subsequent fresh snapshot could differ after the DB committed.
            descriptor, temporary = tempfile.mkstemp(dir=root, prefix='.bootstrap-package-', suffix='.tmp')
            try:
                with os.fdopen(descriptor, 'w', encoding='utf-8') as output:
                    json.dump(cached, output)
                    output.flush()
                    os.fsync(output.fileno())
                os.chmod(temporary, 0o600)
                os.replace(temporary, cache_path)
            finally:
                if Path(temporary).exists(): Path(temporary).unlink()
        package = cached['package']
        if (package.get('installation_id') != instance['installation_id'] or
                package.get('company_url') != company_url or package.get('schema') != schema):
            raise EnrollmentError("L’identité ou le schéma du téléchargement enregistré diffère. Une reprise contrôlée est nécessaire.")

        def fetch_file(descriptor):
            return request_bytes(scoped_file_url(company_url, descriptor), credential=saved['credential'],
                                 schema=schema, limit=256*1024*1024)
        report = install_bootstrap(package, root, fetch_file=fetch_file)
        if not isinstance(report, dict) or report.get('ready') is not True:
            raise EnrollmentError("La configuration n’a pas réussi toutes les vérifications requises. Réessayez pour reprendre.")
        if load_instance(root)['state'] != 'READY':
            raise EnrollmentError("Le téléchargement vérifié n’a pas activé cette installation.")
        return report
