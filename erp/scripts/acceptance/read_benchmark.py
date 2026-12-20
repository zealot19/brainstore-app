#!/usr/bin/env python3
"""Bounded read-only HTTP timings. Use isolated acceptance data, never a live write URL."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import time
from urllib.parse import urljoin,urlsplit
from urllib.request import Request,build_opener,HTTPRedirectHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base-url',required=True)
    p.add_argument('--path',required=True,help='Read-only relative route, e.g. product search')
    p.add_argument('--expected-text',required=True,help='Visible authenticated-page marker, not a login page marker')
    p.add_argument('--requests',type=int,default=100)
    p.add_argument('--workers',type=int,default=1)
    p.add_argument('--latency-ms',type=int,default=0,help='Client delay approximation; use OS/router shaping for acceptance')
    p.add_argument('--kbps',type=int,default=0,help='Client read pacing approximation in kilobits/sec')
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args();base=urlsplit(a.base_url)
    target=urljoin(a.base_url,a.path);url=urlsplit(target)
    if (base.scheme not in {'http','https'} or base.netloc!=url.netloc or base.username or base.password
        or not 1<=a.requests<=1000 or not 1<=a.workers<=32 or a.latency_ms<0 or a.kbps<0):p.error('Invalid bounded same-origin benchmark configuration')
    cookie=os.environ.get('ERP_ACCEPTANCE_COOKIE','')
    def probe(_):
        start=time.monotonic();size=0;status=None;matched=False
        try:
            if a.latency_ms:time.sleep(a.latency_ms/1000)
            request=Request(target,headers={'Cookie':cookie,'User-Agent':'Brainstore-read-acceptance/1'})
            with build_opener(NoRedirect).open(request,timeout=30) as response:
                status=response.status;chunks=[]
                while True:
                    chunk=response.read(16384)
                    if not chunk:break
                    size+=len(chunk)
                    if size>8*1024*1024:raise ValueError('Response too large')
                    chunks.append(chunk)
                    if a.kbps:time.sleep(len(chunk)*8/(a.kbps*1000))
                matched=a.expected_text.encode() in b''.join(chunks)
        except Exception as error:return {'ok':False,'seconds':round(time.monotonic()-start,4),'bytes':size,'status':status,'error_type':type(error).__name__}
        return {'ok':status==200 and matched,'seconds':round(time.monotonic()-start,4),'bytes':size,'status':status}
    start=time.monotonic()
    with ThreadPoolExecutor(max_workers=a.workers) as pool:rows=list(pool.map(probe,range(a.requests)))
    successful=sorted(row['seconds'] for row in rows if row['ok'])
    report={'kind':'http-read-probe/1','path':url.path,'requests':a.requests,'workers':a.workers,
        'elapsed_seconds':round(time.monotonic()-start,3),'successes':len(successful),
        'under_3_seconds':sum(row['ok'] and row['seconds']<3 for row in rows),
        'p95_seconds':successful[max(0,math.ceil(.95*len(successful))-1)] if successful else None,
        'total_response_bytes':sum(row['bytes'] for row in rows),
        'client_approximation':{'latency_ms':a.latency_ms,'kbps_per_worker':a.kbps},
        'acceptance_claim':False,'note':'HTTP response timings only. Does not measure browser render/input, real radio loss, production peak or hardware recovery.',
        'results':rows}
    a.output.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({key:report[key] for key in ['successes','requests','p95_seconds','under_3_seconds','acceptance_claim']}))
    return 0 if len(successful)==a.requests else 1

if __name__=='__main__':raise SystemExit(main())
