import importlib.util
from pathlib import Path
import unittest

class PairedQualificationTests(unittest.TestCase):
    def test_csrf_requires_actual_form_token(self):
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        self.assertTrue(source.is_file())
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        self.assertEqual(module.csrf_token('<input name="csrfmiddlewaretoken" value="test-token">'),'test-token')
        with self.assertRaises(RuntimeError):module.csrf_token('<form></form>')


    def test_followed_login_redirect_is_not_employee_read_success(self):
        from unittest.mock import MagicMock
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        opener=MagicMock()
        response=opener.open.return_value.__enter__.return_value
        response.status=200
        response.geturl.return_value=module.LOCAL+'/connexion/'
        response.read.return_value=b'login page'
        self.assertEqual(module.http(opener,'/transport/')[0],302)


    def test_generated_fixture_certificates_pass_default_strict_tls_handshake(self):
        import ssl
        import tempfile
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            module.certificates(root)
            client_context=ssl.create_default_context()
            self.assertTrue(client_context.verify_flags & ssl.VERIFY_X509_STRICT)
            client_context.load_verify_locations(cadata=ssl.DER_cert_to_PEM_cert((root/'test-ca.cer').read_bytes()))
            server_context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            server_context.load_cert_chain(root/'leaf.pem',root/'leaf-key.pem')
            client_in,client_out=ssl.MemoryBIO(),ssl.MemoryBIO()
            server_in,server_out=ssl.MemoryBIO(),ssl.MemoryBIO()
            client=client_context.wrap_bio(client_in,client_out,server_hostname='localhost')
            server=server_context.wrap_bio(server_in,server_out,server_side=True)
            completed=set()
            for _ in range(100):
                for label,side in [('client',client),('server',server)]:
                    if label in completed:continue
                    try:side.do_handshake();completed.add(label)
                    except ssl.SSLWantReadError:pass
                if client_out.pending:server_in.write(client_out.read())
                if server_out.pending:client_in.write(server_out.read())
                if len(completed)==2:break
            self.assertEqual(completed,{'client','server'})
            self.assertEqual(client_context.verify_mode,ssl.CERT_REQUIRED)
            self.assertTrue(client_context.check_hostname)


    def test_real_cookie_enabled_http_client_can_be_constructed(self):
        from http.cookiejar import CookieJar
        from urllib.request import HTTPCookieProcessor
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        client=module.http_client()
        handlers=[handler for handler in client.handlers if isinstance(handler,HTTPCookieProcessor)]
        self.assertEqual(len(handlers),1)
        self.assertIsInstance(handlers[0].cookiejar,CookieJar)


    def test_failure_metadata_excludes_exception_messages_and_locals(self):
        import json
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        try:raise RuntimeError('private-license-and-token-marker')
        except RuntimeError as error:metadata=module.failure_metadata(error)
        self.assertNotIn('private-license-and-token-marker',json.dumps(metadata))
        self.assertEqual(set(metadata),{'qualification','phase','error_type','function','line'})
        self.assertEqual(metadata['error_type'],'RuntimeError')
        self.assertGreater(metadata['line'],0)


    def test_windows_account_identity_has_one_domain_separator(self):
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        identity=module.windows_account('RUNNER','runneradmin')
        self.assertEqual(identity.split(chr(92)),['RUNNER','runneradmin'])
        self.assertEqual(identity.count(chr(92)),1)


    def test_task_sync_requires_same_cloud_uuid_local_ack_and_fresh_zero_pending(self):
        import copy
        from datetime import datetime,timezone
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        task='87a7214c-f7b1-4f18-a218-065b186d35e9'
        local={'task_id':task,'captured_count':1,'unacked_count':0}
        receipt={'task_id':task,'count':1}
        status={'state':'CONNECTED','pending_count':0,'last_contact_at':'2026-12-22T10:00:01+00:00'}
        started=datetime(2026,12,22,10,0,tzinfo=timezone.utc)
        self.assertTrue(module.task_sync_verified(local,receipt,status,started))
        for changed in ({'task_id':'6cf2a3b0-660e-457f-a97e-d1f4cbcf0255'},{'count':2}):
            self.assertFalse(module.task_sync_verified(local,dict(receipt,**changed),status,started))
        self.assertFalse(module.task_sync_verified(dict(local,unacked_count=1),receipt,status,started))
        self.assertFalse(module.task_sync_verified(dict(local,captured_count=0),receipt,status,started))
        self.assertFalse(module.task_sync_verified(local,receipt,dict(status,pending_count=1),started))
        self.assertFalse(module.task_sync_verified(local,receipt,dict(status,last_contact_at='2026-12-22T09:59:59+00:00'),started))


    def test_http_evidence_excludes_query_and_hostname(self):
        import json
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        result=module.http_evidence('employee-login-post',403,'http://localhost:8790/connexion/?token=private-marker')
        self.assertEqual(result['status'],403)
        self.assertEqual(result['final_path'],'/connexion/')
        self.assertNotIn('private-marker',json.dumps(result))
        self.assertNotIn('localhost',json.dumps(result))

    def test_booking_fixture_tree_has_read_only_privileges(self):
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        original={'modules':['BOOKING'],'functions':{'BOOKING':['voyages','ventes']},
                  'privileges':{'BOOKING/voyages':['read','validate'],'BOOKING/ventes':['read','refund','close']}}
        result=module.booking_read_tree(original)
        self.assertEqual(result['privileges'],{'BOOKING/voyages':['read'],'BOOKING/ventes':['read']})
        self.assertIn('validate',original['privileges']['BOOKING/voyages'])


    def test_private_http_error_is_bounded_and_allowlisted_before_printing(self):
        import json,tempfile
        source=Path(__file__).parents[1]/'windows'/'qualify_paired_tls.py'
        spec=importlib.util.spec_from_file_location('qualification',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/'state').mkdir()
            private=root/'state'/'last-http-error.json'
            private.write_text(json.dumps({'format':'brainstore-agency-http-error/1','timestamp':'2026-12-22T12:00:00+00:00',
                'request':'SECRET-token','message':'SECRET-password','exceptions':[{'class':'ValueError','message':'SECRET-hash',
                    'frames':[{'file':'hashers.py','function':'_load_library','line':100,'locals':'SECRET-licence'}]}]}))
            value=module.safe_private_http_error(root)
            self.assertNotIn('SECRET',json.dumps(value))
            self.assertEqual(value['exceptions'][0]['frames'][0],{'file':'hashers.py','function':'_load_library','line':100})
            private.write_text('x'*32769)
            self.assertEqual(module.safe_private_http_error(root),{'unavailable':True})
            private.unlink();outside=root/'other.json';outside.write_text('{"message":"SECRET"}')
            private.symlink_to(outside)
            self.assertEqual(module.safe_private_http_error(root),{'unavailable':True})
