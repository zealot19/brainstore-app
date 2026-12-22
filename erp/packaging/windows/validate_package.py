"""Portable, fail-closed payload checks; never substitutes for a Windows install test."""
from pathlib import Path
import argparse

REQUIRED = ('BrainStoreAgency.exe', '_internal/apps/agency/runtime.py',
            'postgresql/bin/postgres.exe', 'postgresql/bin/pg_ctl.exe',
            'postgresql/bin/initdb.exe', 'postgresql/bin/pg_dump.exe', 'service.ps1')
ASSETS = ('_internal/apps/*/migrations/*.py', '_internal/apps/*/templates/**/*.html',
          '_internal/staticfiles/*')

def validate(root):
    root = Path(root)
    errors = [f'missing {name}' for name in REQUIRED if not (root / name).is_file()]
    errors += [f'missing asset group {pattern}' for pattern in ASSETS if not any(root.glob(pattern))]
    for path in root.rglob('*'):
        relative = path.relative_to(root)
        lower = [part.lower() for part in relative.parts]
        name = path.name.lower()
        if path.is_symlink():
            errors.append(f'symlink forbidden: {relative}')
        if (any(part in {'var', '.git', '.aws', 'media', 'backups', 'keys', 'node_modules', 'tests', 'fixtures'} for part in lower)
                or name.startswith('.env') or name in {'db.sqlite3', 'test_credentials.json'}
                or path.suffix.lower() in {'.sqlite', '.sqlite3', '.db', '.dump', '.pem', '.key', '.pfx', '.p12'}):
            errors.append(f'private/development payload forbidden: {relative}')
    return errors

def validate_installer(source):
    errors = []
    for line in source.splitlines():
        line = line.strip()
        if line.lower().startswith(('rmdir ', 'delete ')):
            if '$INSTDIR' not in line and '$SMPROGRAMS' not in line and line != 'Delete "$DESKTOP\\Brainstore.url"':
                errors.append('deletion outside application directories forbidden')
        if line.startswith('ExecWait '):
            errors.append('installer commands must use hidden execution')
        if line.startswith('nsExec::ExecToStack ') and not line.startswith("nsExec::ExecToStack '\""):
            errors.append('executable path must be quoted')
    return errors

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    errors = validate(args.root)
    for error in errors:
        print(error)
    raise SystemExit(bool(errors))
