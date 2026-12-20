#!/usr/bin/env python3
"""Compare preserved evidence in source/target portability pages; never import records."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import zipfile

MAX_BYTES=64*1024*1024
MAX_ROWS=100000


def load(folder):
    pages=sorted(folder.glob('*.zip'))
    if not pages or len(pages)>200:raise ValueError('Expected1..200 ZIP pages')
    company=None;records={};files={}
    for page in pages:
        if page.stat().st_size>MAX_BYTES:raise ValueError('Page too large')
        with zipfile.ZipFile(page) as archive:
            entries=archive.infolist();names=[entry.filename for entry in entries]
            if len(entries)>2000 or len(set(names))!=len(names) or sum(entry.file_size for entry in entries)>MAX_BYTES:raise ValueError('Invalid bounded page')
            manifest=json.loads(archive.read('manifest.json'))
            if manifest.get('format')!='brainstore-portability/1':raise ValueError('Unsupported format')
            if company is None:company=manifest['company_id']
            if company!=manifest['company_id']:raise ValueError('Mixed source companies')
            if set(names)!={'manifest.json',*manifest['checksums']}:raise ValueError('Unexpected page members')
            for name,digest in manifest['checksums'].items():
                if hashlib.sha256(archive.read(name)).hexdigest()!=digest:raise ValueError('Checksum mismatch')
            for line in archive.read('records.ndjson').splitlines():
                if not line:continue
                row=json.loads(line);key=(row['model'],str(row['pk']))
                if key in records and records[key]!=row:raise ValueError('Conflicting duplicate record across pages')
                records[key]=row
                if len(records)>MAX_ROWS:raise ValueError('Too many records; split approved trial')
            for link in manifest['file_links']:
                key=(link['record_type'],str(link['record_id']),link['field'],link['path'])
                digest=manifest['checksums'][link['member']]
                if key in files and files[key]!=digest:raise ValueError('Conflicting attachment across pages')
                files[key]=digest
            linked={link['member'] for link in manifest['file_links']}
            if linked!={name for name in names if name.startswith('files/')} or len(linked)!=manifest['file_count']:raise ValueError('Incomplete attachment links')
    return company,records,files,len(pages)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,required=True,help='Directory containing all source ZIP pages')
    p.add_argument('--target',type=Path,required=True,help='Directory containing target ZIP pages')
    p.add_argument('--min-sales',type=int,default=50)
    p.add_argument('--sale-model',choices=['business.document','ticketing.ticket'],default='business.document')
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    if args.min_sales<1:p.error('min-sales must be positive')
    try:
        company,source,source_files,source_pages=load(args.source)
        target_company,target,target_files,target_pages=load(args.target)
        if company!=target_company:raise ValueError('Source and target company differ')
        missing=[list(key) for key in source if key not in target]
        changed=[list(key) for key,row in source.items() if key in target and target[key]!=row]
        missing_files=[list(key) for key,digest in source_files.items() if target_files.get(key)!=digest]
        sales=sum(key[0]==args.sale_model and not row['fields'].get('is_deleted') and (args.sale_model!='business.document' or (row['fields'].get('direction')=='SALE' and row['fields'].get('kind')=='INVOICE')) for key,row in source.items())
        passed=not missing and not changed and not missing_files and sales>=args.min_sales
        report={'kind':'branch-evidence-comparison/1','company_id':company,'source_pages':source_pages,'target_pages':target_pages,
            'source_records':len(source),'sale_model':args.sale_model,'source_sales':sales,'minimum_sales':args.min_sales,'missing_records':missing,
            'changed_records':changed,'missing_or_changed_files':missing_files,'evidence_matches':passed,
            'acceptance_claim':False,'note':'Only supplied pages compared. Operator must establish complete page chain, trial interval, role usage, timing, outbox state and physical stock/cash reconciliation. Audit is instance-local and compared separately.'}
        args.output.write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({key:report[key] for key in ['source_records','source_sales','evidence_matches','acceptance_claim']}))
        return 0 if passed else 1
    except (OSError,ValueError,KeyError,TypeError,zipfile.BadZipFile,RuntimeError) as error:
        print('Comparison rejected: '+str(error),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
