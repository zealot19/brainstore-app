import importlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from django.core.signals import got_request_exception


class PrivateDiagnosticsTests(unittest.TestCase):
    def module(self):
        self.assertIsNotNone(importlib.util.find_spec('apps.agency.diagnostics'), 'private recorder required')
        return importlib.import_module('apps.agency.diagnostics')

    def tearDown(self):
        got_request_exception.disconnect(dispatch_uid='brainstore.agency.private-http-errors')

    def test_signal_records_only_bounded_classes_frames_and_cause(self):
        module=self.module()
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            module.install(root)
            try:
                try:raise ModuleNotFoundError('SECRET-password-hash-token-query')
                except ModuleNotFoundError as cause:raise ValueError('SECRET-private-license') from cause
            except ValueError:
                got_request_exception.send(sender=object(),request={'body':'SECRET-request-password','headers':{'token':'SECRET'}})
            text=(root/'state'/'last-http-error.json').read_text()
            value=json.loads(text)
            self.assertNotIn('SECRET',text)
            self.assertEqual(set(value),{'format','timestamp','exceptions'})
            self.assertEqual([entry['class'] for entry in value['exceptions']],['ValueError','ModuleNotFoundError'])
            for entry in value['exceptions']:
                self.assertEqual(set(entry),{'class','frames'})
                for frame in entry['frames']:
                    self.assertEqual(set(frame),{'file','function','line'})
                    self.assertEqual(frame['file'],'test_diagnostics.py')
            self.assertLess(len(text),32768)
            if sys.platform!='win32':self.assertEqual((root/'state'/'last-http-error.json').stat().st_mode & 0o077,0)

    def test_failed_write_does_not_replace_original_exception(self):
        module=self.module()
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);module.install(root)
            error=ValueError('SECRET')
            try:raise error
            except ValueError:
                with patch.object(module.os,'replace',side_effect=PermissionError('SECRET')):
                    got_request_exception.send(sender=None,request=None)
                self.assertIs(sys.exception(),error)
            self.assertFalse((root/'state'/'last-http-error.json').exists())
            self.assertEqual(list((root/'state').iterdir()),[])

    def test_symlinked_state_or_destination_is_rejected(self):
        module=self.module()
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);root=base/'instance';outside=base/'outside'
            root.mkdir(mode=0o700);outside.mkdir(mode=0o700)
            module.install(root)
            (root/'state').symlink_to(outside,target_is_directory=True)
            try:raise RuntimeError('SECRET')
            except RuntimeError:got_request_exception.send(sender=None,request=None)
            self.assertEqual(list(outside.iterdir()),[])
            (root/'state').unlink();(root/'state').mkdir(mode=0o700)
            target=outside/'private.json';target.write_text('preserve')
            (root/'state'/'last-http-error.json').symlink_to(target)
            try:raise RuntimeError('SECRET')
            except RuntimeError:got_request_exception.send(sender=None,request=None)
            self.assertEqual(target.read_text(),'preserve')

    def test_runtime_configure_installs_the_actual_signal_hook(self):
        module=self.module()
        from apps.agency import runtime
        root=Path('/private/tmp/agency-diagnostic-test')
        with patch.object(runtime,'load_instance',return_value={'setup_complete':True}), patch('django.setup'), patch.object(module,'install') as install, patch.dict(runtime.os.environ):
            runtime.configure(root)
            install.assert_called_once_with(root)


    def test_implicit_context_is_included_and_cycles_and_chain_size_are_bounded(self):
        module=self.module()
        outer=ValueError('SECRET-message');inner=ModuleNotFoundError('SECRET-import')
        outer.__context__=inner;inner.__context__=outer
        value=module.snapshot(outer)
        self.assertEqual([item['class'] for item in value['exceptions']],['ValueError','ModuleNotFoundError'])
        self.assertNotIn('SECRET',json.dumps(value))
        errors=[RuntimeError('SECRET') for _ in range(8)]
        for first,second in zip(errors,errors[1:]):first.__cause__=second
        self.assertEqual(len(module.snapshot(errors[0])['exceptions']),4)
