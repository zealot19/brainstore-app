"""Controlled Windows service child restarts, without untracked exec descendants."""
import os

RESTART_EXIT_CODE=75


def request_service_restart():
    if os.name=="nt" and os.environ.get("BRAINSTORE_SERVICE_CHILD")=="1":
        # Called only after durable configuration commit and enrollment locking.
        # The SCM host, rather than Windows exec emulation, launches the successor.
        os._exit(RESTART_EXIT_CODE)
