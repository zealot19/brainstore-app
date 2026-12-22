"""Frozen runtime entry point and Windows SCM adapter.

SCM executable: \"...\\BrainStoreAgency.exe\" --service web (or sync).
Runtime commands pass directly through to apps.agency.runtime.
"""
import os
from pathlib import Path
import runpy
import subprocess
import sys


def main():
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
            self.stop_event = win32event.CreateEvent(None, 0, 0, None)
            self.child = None

        def SvcStop(self):
            self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
            win32event.SetEvent(self.stop_event)
            if self.child is not None:
                self.child.terminate()

        def SvcDoRun(self):
            data = Path(os.environ['ProgramData']) / 'BrainStore' / 'Agency'
            environment = dict(os.environ, BRAINSTORE_AGENCY_DATA_DIR=str(data))
            self.child = subprocess.Popen([sys.executable, mode, '--data-dir', str(data)], cwd=data, env=environment,
                                          creationflags=0x08000000 if os.name == 'nt' else 0)
            code = self.child.wait()
            if code:
                raise RuntimeError(f'{mode} exited with status {code}')

    servicemanager.Initialize()
    servicemanager.PrepareToHostSingle(AgencyService)
    servicemanager.StartServiceCtrlDispatcher()


if __name__ == '__main__':
    main()
