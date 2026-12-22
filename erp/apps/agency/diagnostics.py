"""Private, bounded HTTP exception metadata. Never inspect request data or messages."""
from datetime import datetime,timezone
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile

_ROOT=None
_UID='brainstore.agency.private-http-errors'


def identifier(value,limit=80):
    return re.sub(r'[^A-Za-z0-9_.<>-]','_',value)[:limit]


def snapshot(error):
    chain=[];seen=set()
    while isinstance(error,BaseException) and id(error) not in seen and len(chain)<4:
        seen.add(id(error));frames=[];trace=error.__traceback__;depth=0
        while trace is not None and depth<128:
            code=trace.tb_frame.f_code
            frames.append({'file':identifier(Path(code.co_filename).name,120),
                           'function':identifier(code.co_name),'line':max(0,min(trace.tb_lineno,10000000))})
            frames=frames[-12:];trace=trace.tb_next;depth+=1
        chain.append({'class':identifier(type(error).__name__),'frames':frames})
        error=error.__cause__ if error.__cause__ is not None else error.__context__
    return {'format':'brainstore-agency-http-error/1','timestamp':datetime.now(timezone.utc).isoformat(),
            'exceptions':chain}


def linked(path):
    return path.is_symlink() or getattr(path,'is_junction',lambda:False)()


def private_directory(path):
    if linked(path) or not path.is_dir():raise ValueError('Private directory required')
    if os.name!='nt' and stat.S_IMODE(path.stat().st_mode)&0o077:raise ValueError('Private directory required')


def write_snapshot(root,value):
    root=Path(root)
    if not root.is_absolute():raise ValueError('Absolute instance root required')
    private_directory(root)
    state=root/'state'
    if linked(state):raise ValueError('Linked state refused')
    state.mkdir(mode=0o700,exist_ok=True)
    private_directory(state)
    destination=state/'last-http-error.json'
    if linked(destination):raise ValueError('Linked diagnostic refused')
    descriptor,temporary=tempfile.mkstemp(dir=state,prefix='.http-error-',suffix='.tmp')
    try:
        with os.fdopen(descriptor,'w',encoding='utf-8') as output:
            json.dump(value,output,separators=(',',':'),allow_nan=False)
            output.flush();os.fsync(output.fileno())
        os.chmod(temporary,0o600)
        if linked(state) or linked(destination):raise ValueError('Linked diagnostic refused')
        os.replace(temporary,destination)
    finally:
        if Path(temporary).exists():Path(temporary).unlink()


def record(sender,**ignored):
    # got_request_exception is emitted while Python's original exception is active.
    # Ignoring kwargs prevents accidental inspection of request/body/header values.
    try:
        error=sys.exc_info()[1]
        if _ROOT is not None and error is not None:write_snapshot(_ROOT,snapshot(error))
    except Exception:
        pass  # Diagnostic I/O must never mask or replace the original HTTP failure.


def install(root):
    global _ROOT
    _ROOT=Path(root)
    from django.core.signals import got_request_exception
    got_request_exception.connect(record,weak=False,dispatch_uid=_UID)
