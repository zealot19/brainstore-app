import importlib.util
from pathlib import Path
import tempfile
import unittest

SOURCE = Path(__file__).parents[1] / 'runtime_setup.py'

class RuntimeTests(unittest.TestCase):
    def module(self):
        self.assertTrue(SOURCE.exists(), 'runtime setup implementation required')
        spec = importlib.util.spec_from_file_location('runtime_setup', SOURCE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_instance_identity_is_random_and_no_cloud_licence_secret(self):
        module = self.module()
        first, second = module.new_instance(), module.new_instance()
        self.assertNotEqual(first['installation_id'], second['installation_id'])
        self.assertEqual(first['state'], 'UNPAIRED')
        self.assertEqual(first['bind_host'], '127.0.0.1')
        self.assertNotIn('LICENCE_SECRET', str(first))

    def test_atomic_config_round_trip_and_reject_bad_format(self):
        module = self.module()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            expected = module.new_instance()
            module.write_instance(root, expected)
            self.assertEqual(module.load_instance(root), expected)
            (root / 'instance.json').write_text('{"format":"other"}')
            with self.assertRaises(ValueError): module.load_instance(root)

    def test_reject_relative_root_and_nonprivate_data_location(self):
        module = self.module()
        with self.assertRaises(ValueError): module.validate_root(Path('relative'))
        with self.assertRaises(ValueError): module.validate_root(Path('/'))

    def test_migrations_run_in_explicit_agency_scope_and_restore_context(self):
        from unittest.mock import patch
        from django.test import override_settings
        from apps.tenancy.context import current_scope
        module = self.module()
        def migrate(*args, **kwargs):
            self.assertEqual(args, ('migrate',))
            self.assertEqual(current_scope().mode, 'agency')
            self.assertEqual(current_scope().database, 'default')
        with override_settings(AGENCY_MODE=True, AGENCY_INSTALLATION_ID='e1879c30-2bed-4e26-9c25-51bdc6da462b'), \
             patch('django.core.management.call_command', side_effect=migrate) as command:
            self.assertIsNone(current_scope())
            module.migrate_schema()
            command.assert_called_once()
            self.assertIsNone(current_scope())

    def test_web_restart_ignores_bootstrapping_and_waits_for_enrollment_lock(self):
        from apps.agency import runtime
        from apps.agency.enrollment import enrollment_lock
        from unittest.mock import Mock
        module = self.module()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            initial = module.new_instance()
            current = dict(initial, state='BOOTSTRAPPING')
            module.write_instance(root, current)
            restart = Mock()
            self.assertFalse(runtime.maybe_restart_web(root, initial, restart=restart))
            current['state'] = 'READY'
            module.write_instance(root, current)
            with enrollment_lock(root):
                self.assertFalse(runtime.maybe_restart_web(root, initial, restart=restart))
            restart.assert_not_called()
            self.assertTrue(runtime.maybe_restart_web(root, initial, restart=restart))
            restart.assert_called_once_with(root)

    def test_external_provisioning_tools_hide_windows_consoles(self):
        from unittest.mock import patch, Mock
        module = self.module()
        with patch.object(module.os, 'name', 'nt'), patch.object(module.subprocess, 'run', return_value=Mock(returncode=0)) as run:
            module.checked(['initdb.exe', '--version'])
            self.assertEqual(run.call_args.kwargs['creationflags'], 0x08000000)
            self.assertTrue(run.call_args.kwargs['capture_output'])

    def test_windows_service_restart_exits_for_supervisor_before_exec(self):
        from apps.agency import runtime,sync_loop,process_control
        from types import SimpleNamespace
        from unittest.mock import patch
        class RestartRequested(Exception):pass
        for restart in (runtime.restart_web,sync_loop._restart):
            with self.subTest(restart=restart.__name__),patch.object(process_control,'os',
                    SimpleNamespace(name='nt',environ={'BRAINSTORE_SERVICE_CHILD':'1'},_exit=lambda code:(_ for _ in ()).throw(RestartRequested(code)))), \
                 patch.object(runtime.os,'execv',side_effect=AssertionError('Untracked Windows exec refused')):
                with self.assertRaises(RestartRequested) as result:restart(Path('/private/agency'))
                self.assertEqual(result.exception.args,(process_control.RESTART_EXIT_CODE,))
