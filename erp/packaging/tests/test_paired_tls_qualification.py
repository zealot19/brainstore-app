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
