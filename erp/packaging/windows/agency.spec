# Build from erp after collectstatic. Never collect the repository wholesale.
from pathlib import Path
from PyInstaller.utils.hooks import collect_submodules
root = Path(SPECPATH).parents[1]
datas = []
for base in ('apps', 'config', 'locale', 'staticfiles'):
    for source in (root / base).rglob('*'):
        if (source.is_file() and not {'__pycache__', 'tests', 'fixtures'}.intersection(source.parts)
                and not source.name.startswith('test_') and source.name not in {'conftest.py', 'test.py', 'dev.py'}
                and source.suffix != '.pyc'):
            datas.append((str(source), str(source.parent.relative_to(root))))
a = Analysis([str(Path(SPECPATH) / 'service.py')], pathex=[str(root)], datas=datas,
             hiddenimports=[name for name in collect_submodules('apps') + collect_submodules('config')
                            if not any(part in {'tests', 'test', 'dev'} or part.startswith('test_') for part in name.split('.'))] +
             ['win32timezone', 'waitress', 'psycopg', 'argon2', '_argon2_cffi_bindings._ffi', '_cffi_backend'], excludes=['pytest'])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='BrainStoreAgency', console=True)
coll = COLLECT(exe, a.binaries, a.datas, name='BrainStoreAgency')
