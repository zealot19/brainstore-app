import importlib.util
from pathlib import Path
import unittest

SOURCE = Path(__file__).parents[1] / 'enrollment.py'

class EnrollmentProtocolTests(unittest.TestCase):
    def module(self):
        self.assertTrue(SOURCE.is_file(), 'enrollment client is required')
        spec = importlib.util.spec_from_file_location('enrollment', SOURCE)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_token_routes_only_to_configured_https_origin(self):
        module = self.module()
        url, code = module.route_token('https://brainstore.example', 'BS1.amour-mezam.' + 'ABCD'*8)
        self.assertEqual(url, 'https://brainstore.example/amour-mezam/')
        self.assertEqual(code, 'ABCD'*8)
        for origin, token in [('http://example.com', 'BS1.amour.'+'ABCD'*8),
                              ('https://user:pass@example.com', 'BS1.amour.'+'ABCD'*8),
                              ('https://example.com:99999', 'BS1.amour.'+'ABCD'*8),
                              ('https://example.com?foo', 'BS1.amour.'+'ABCD'*8),
                              ('https://example.com/other/', 'BS1.amour.'+'ABCD'*8),
                              ('https://example.com', 'BS1.../evil.'+'ABCD'*8)]:
            with self.assertRaises(module.EnrollmentError): module.route_token(origin, token)

    def test_file_url_stays_within_company_scope(self):
        module = self.module()
        company = 'https://brainstore.example/amour/'
        self.assertEqual(module.scoped_file_url(company, {'url': 'api/v1/agency/files/a/'}),
                         company+'api/v1/agency/files/a/')
        for url in ('https://evil.example/amour/file', 'https://brainstore.example/moghamo/file',
                    '../moghamo/file', '//evil.example/file', '/amour/%2e%2e/moghamo/file'):
            with self.assertRaises(module.EnrollmentError): module.scoped_file_url(company, {'url': url})

class EnrollmentRecoveryTests(unittest.TestCase):
    def test_credential_is_durable_before_bootstrap_and_retry_does_not_repair(self):
        import json
        import sys
        import tempfile
        import types
        from unittest.mock import patch
        from apps.agency import enrollment as client
        from apps.agency.runtime_setup import new_instance, write_instance, load_instance
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            instance = new_instance()
            instance['uplink_base_url'] = 'https://brainstore.example'
            write_instance(root, instance)
            token = 'BS1.amour.'+'ABCD'*8
            paired = {'installation_id': instance['installation_id'], 'schema': 'testschema', 'credential': 'a'*48}
            bootstrap = types.ModuleType('apps.agency.bootstrap')
            calls = []
            def install(package, data_dir, fetch_file):
                self.assertEqual(json.loads((root/'credential.json').read_text())['credential'], 'a'*48)
                self.assertEqual(package['package'], 1)
                self.assertTrue((root/'bootstrap-package.json').is_file())
                self.assertEqual(load_instance(root)['state'], 'BOOTSTRAPPING')
                calls.append('install')
                if len(calls) == 1: raise client.EnrollmentError('interrupted')
                current = load_instance(root)
                current['state'] = 'READY'
                write_instance(root, current)
                return {'ready': True}
            bootstrap.install_bootstrap = install
            package = {'package': 1, 'installation_id': instance['installation_id'], 'company_url': 'https://brainstore.example/amour/', 'schema': 'testschema'}
            responses = [paired, package, {'unexpected': 'new-snapshot-must-not-be-downloaded'}]
            with patch.dict(sys.modules, {'apps.agency.bootstrap': bootstrap}), \
                 patch('apps.sync.schema.schema_fingerprint', return_value='testschema'), \
                 patch.object(client, 'request_json', side_effect=responses) as network:
                with self.assertRaises(client.EnrollmentError): client.enroll(root, token, 'licence')
                self.assertNotEqual(load_instance(root)['state'], 'READY')
                self.assertTrue(client.enroll(root, token, 'licence')['ready'])
                self.assertEqual(network.call_count, 2)
                self.assertEqual(network.call_args_list[0].kwargs['payload']['licence_code'], 'licence')
