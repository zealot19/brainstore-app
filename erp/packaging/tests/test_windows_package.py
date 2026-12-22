import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).parents[1] / 'windows' / 'validate_package.py'

class PackageTests(unittest.TestCase):
    def test_validator_exists(self):
        self.assertTrue(MODULE.is_file(), 'portable package validator is required')

    def validator(self):
        spec = importlib.util.spec_from_file_location('validator', MODULE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def package(self, root):
        for name in ('BrainStoreAgency.exe', '_internal/apps/core/migrations/0001_initial.py',
                     '_internal/apps/agency/templates/agency/setup.html', '_internal/staticfiles/app.css',
                     '_internal/apps/agency/runtime.py', 'postgresql/bin/postgres.exe',
                     'postgresql/bin/pg_ctl.exe', 'postgresql/bin/initdb.exe',
                     'postgresql/bin/pg_dump.exe', 'service.ps1'):
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('fixture')

    def test_accepts_clean_and_rejects_sensitive_payload(self):
        if not MODULE.exists(): self.skipTest('validator absent')
        module = self.validator()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.package(root)
            self.assertEqual(module.validate(root), [])
        for name in ('var/db.sqlite3', '.env', 'keys/device.pem', 'db.dump', 'test_credentials.json', 'apps/core/tests/fixture.json'):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                self.package(root)
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('private')
                self.assertTrue(module.validate(root), name)

    def test_rejects_missing_runtime_and_database_tools(self):
        if not MODULE.exists(): self.skipTest('validator absent')
        module = self.validator()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.assertTrue(module.validate(root))
            self.package(root)
            (root / 'postgresql/bin/pg_dump.exe').unlink()
            self.assertTrue(any('pg_dump' in error for error in module.validate(root)))

    def test_installer_safety_rejects_data_deletion_and_unquoted_commands(self):
        module = self.validator()
        source = (MODULE.parent / 'installer.nsi').read_text()
        self.assertEqual(module.validate_installer(source), [])
        self.assertTrue(module.validate_installer(source + '\nRMDir /r "$APPDATA\\BrainStore"'))
        self.assertTrue(module.validate_installer(source + '\nExecWait $INSTDIR\\BrainStoreAgency.exe'))


    def test_installer_and_services_request_background_processes(self):
        import ast
        installer = (MODULE.parent/'installer.nsi').read_text()
        self.assertNotIn('  ExecWait ', installer)
        self.assertEqual(installer.count('nsExec::ExecToStack'), 3)
        for command in installer.split('nsExec::ExecToStack')[1:]:
            self.assertEqual(command.splitlines()[1:3], ['  Pop $0', '  Pop $1'])
        tree = ast.parse((MODULE.parent/'service.py').read_text())
        children = [node for node in ast.walk(tree) if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute) and node.func.attr == 'Popen']
        self.assertTrue(children)
        for child in children:
            self.assertIn('creationflags', [keyword.arg for keyword in child.keywords])
