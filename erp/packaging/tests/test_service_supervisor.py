"""A Windows controlled restart must remain a child of the same SCM host."""
import importlib.util
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock,patch
import unittest
import sys

ROOT=Path(__file__).parents[2]
sys.path.insert(0,str(ROOT))

def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    loaded=importlib.util.module_from_spec(spec);spec.loader.exec_module(loaded)
    return loaded

class ServiceSupervisorTests(unittest.TestCase):
    def protocol_exit(self):
        control=module(ROOT/'apps/agency/process_control.py','restart_control')
        class ExitRequested(Exception):
            def __init__(self,code):self.code=code
        control.os=SimpleNamespace(name='nt',environ={'BRAINSTORE_SERVICE_CHILD':'1'},_exit=lambda code:(_ for _ in ()).throw(ExitRequested(code)))
        with self.assertRaises(ExitRequested) as result:control.request_service_restart()
        return result.exception.code

    def test_requested_restart_relaunches_tracked_child_and_stop_does_not_restart(self):
        service=module(ROOT/'packaging/windows/service.py','service_host')
        requested=self.protocol_exit();stopping=[False];children=[]
        def stopped():stopping[0]=True;return 1
        first=SimpleNamespace(wait=Mock(return_value=requested))
        second=SimpleNamespace(wait=Mock(side_effect=stopped))
        with patch.object(service.subprocess,'Popen',side_effect=[first,second]) as launch:
            service.supervise_child('web',Path('/private/agency'),stop_requested=lambda:stopping[0],on_child=children.append)
        self.assertEqual(launch.call_count,2)
        self.assertEqual(children,[first,None,second,None])
        self.assertEqual(launch.call_args.kwargs['env']['BRAINSTORE_SERVICE_CHILD'],'1')

    def test_unexpected_exit_is_a_service_failure_not_an_orphaned_success(self):
        service=module(ROOT/'packaging/windows/service.py','service_host_failure')
        for code in (0,17):
            with self.subTest(code=code),patch.object(service.subprocess,'Popen',return_value=SimpleNamespace(wait=lambda:code)):
                with self.assertRaises(RuntimeError):
                    service.supervise_child('sync',Path('/private/agency'),stop_requested=lambda:False,on_child=lambda child:None)

    def test_stop_during_launch_terminates_new_child_instead_of_waiting_forever(self):
        service=module(ROOT/'packaging/windows/service.py','service_host_stop_race')
        stopping=[False]
        child=SimpleNamespace(wait=Mock(return_value=1),terminate=Mock())
        def launch(*args,**kwargs):stopping[0]=True;return child
        with patch.object(service.subprocess,'Popen',side_effect=launch):
            service.supervise_child('web',Path('/private/agency'),stop_requested=lambda:stopping[0],on_child=lambda child:None)
        child.terminate.assert_called_once()
        child.wait.assert_called_once()
