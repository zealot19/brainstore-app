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
