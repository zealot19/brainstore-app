"""Frozen runtime entry point and Windows SCM adapter.

SCM executable: \"...\\BrainStoreAgency.exe\" --service web (or sync).
Runtime commands pass directly through to apps.agency.runtime.
"""
import os
from pathlib import Path
import runpy
import subprocess
import sys
from apps.agency.process_control import RESTART_EXIT_CODE


def supervise_child(mode,data,*,stop_requested,on_child):
    environment=dict(os.environ,BRAINSTORE_AGENCY_DATA_DIR=str(data),BRAINSTORE_SERVICE_CHILD="1")
    while not stop_requested():
        child=subprocess.Popen([sys.executable,mode,'--data-dir',str(data)],cwd=data,env=environment,
                               creationflags=0x08000000 if os.name=='nt' else 0)
        on_child(child)
        try:
            if stop_requested():
                child.terminate()
                child.wait()
                return
            code=child.wait()
        finally:
            on_child(None)
        if stop_requested():return
        if code==RESTART_EXIT_CODE:continue
        raise RuntimeError(f'{mode} exited unexpectedly with status {code}')


def main():
    if sys.argv[1:] == ['--check-password-backend']:
        from django.contrib.auth.hashers import Argon2PasswordHasher

        hasher = Argon2PasswordHasher()
        probe = "agency packaging check"
        encoded = hasher.encode(probe, hasher.salt())
        if not hasher.verify(probe, encoded) or hasher.must_update(encoded):
            raise SystemExit("Frozen Argon2 backend check failed")
        return
    if len(sys.argv) < 3 or sys.argv[1] != '--service':
        runpy.run_module('apps.agency.runtime', run_name='__main__')
        return
    mode = sys.argv[2]
    if mode not in {'web', 'sync'}:
        raise SystemExit('unsupported service mode')
    import servicemanager
    import win32event
    import win32service
    import win32serviceutil

    class AgencyService(win32serviceutil.ServiceFramework):
        _svc_name_ = 'BrainStoreAgency' + mode.title()
        _svc_display_name_ = 'BrainStore Agency ' + mode.title()

        def __init__(self, args):
            super().__init__(args)
            self.stop_event = win32event.CreateEvent(None, True, False, None)
            self.child = None

        def SvcStop(self):
            self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
            win32event.SetEvent(self.stop_event)
            child=self.child
            if child is not None and child.poll() is None:
                child.terminate()

        def SvcDoRun(self):
            data = Path(os.environ['ProgramData']) / 'BrainStore' / 'Agency'
            def current_child(child):self.child=child
            supervise_child(mode,data,on_child=current_child,
                stop_requested=lambda:win32event.WaitForSingleObject(self.stop_event,0)==win32event.WAIT_OBJECT_0)

    servicemanager.Initialize()
    servicemanager.PrepareToHostSingle(AgencyService)
    servicemanager.StartServiceCtrlDispatcher()


if __name__ == '__main__':
    main()
