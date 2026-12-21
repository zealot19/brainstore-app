#!/usr/bin/env python3
"""Summarize business execution rows; never infer release acceptance from pass rate."""
import argparse
import csv
from collections import Counter,defaultdict
from pathlib import Path

STATUSES=('PASS','FAIL','BLOCKED','NOT_RUN','N/A')


def rate(numerator,denominator):return f'{100*numerator/denominator:.1f}%' if denominator else 'not measured'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--results',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    with args.results.open(encoding='utf-8-sig',newline='') as file:
        reader=csv.DictReader(file)
        required={'RunID','ExecutionID','CaseID','Area','Status','Tester','Timestamp','Build','Environment','Database','BrowserDevice','Language','CompanyBranch','ActualRoleUser','ObservedResult','Evidence','DefectIDs','BlockedReason','NAReason','ApprovedBy'}
        if not required<=set(reader.fieldnames or []):parser.error('Missing result columns: '+', '.join(sorted(required-set(reader.fieldnames or []))))
        rows=list(reader)
    seen=set();warnings=[];groups=defaultdict(Counter)
    for line,row in enumerate(rows,2):
        identity=row['ExecutionID'].strip();status=row['Status'].strip()
        if not identity or identity in seen:parser.error(f'Line{line}: blank/duplicate ExecutionID')
        seen.add(identity)
        if not row['CaseID'].strip() or status not in STATUSES:parser.error(f'Line{line}: invalid case/status')
        if status in {'PASS','FAIL'}:
            missing=[key for key in ['RunID','Tester','Timestamp','Build','Environment','Database','BrowserDevice','Language','CompanyBranch','ActualRoleUser','ObservedResult','Evidence'] if not row[key].strip()]
            if missing:warnings.append(identity+': incomplete execution evidence ('+', '.join(missing)+')')
        if status=='FAIL' and not row['DefectIDs'].strip():warnings.append(identity+': FAIL without defect link')
        if status=='BLOCKED' and not row['BlockedReason'].strip():warnings.append(identity+': BLOCKED without dependency/owner/next action')
        if status=='N/A' and (not row['NAReason'].strip() or not row['ApprovedBy'].strip()):warnings.append(identity+': N/A without reason and approval')
        groups[row['Area']][status]+=1
    total=Counter(row['Status'].strip() for row in rows)
    def values(counter):
        applicable=sum(counter[status] for status in STATUSES if status!='N/A');done=counter['PASS']+counter['FAIL']
        return [applicable,*[counter[s] for s in STATUSES],rate(done,applicable),rate(counter['PASS'],done)]
    output=['# Business execution summary','','This summary is not a release decision. Original failures and retests remain separate executions; complete all other inventories, requirement gates and reconciliation before sign-off.','',
        f'Execution rows: {len(rows)}; distinct CaseIDs: {len({row["CaseID"] for row in rows})}.','',
        '| Area | Applicable planned | PASS | FAIL | BLOCKED | NOT_RUN | N/A | Execution rate | Pass rate |','|---|---:|---:|---:|---:|---:|---:|---|---|']
    for area,counter in sorted(groups.items()):output.append('| '+area.replace('|','/')+' | '+' | '.join(map(str,values(counter)))+' |')
    output+=['| TOTAL | '+' | '.join(map(str,values(total)))+' |','','## Evidence completeness warnings','']
    output+=['- '+warning for warning in warnings] if warnings else ['None detected in these fields. This does not validate evidence content.']
    if total['NOT_RUN'] or total['BLOCKED']:output+=['','Unexecuted/blocked work remains; do not describe the campaign as fully passed.']
    args.output.write_text('\n'.join(output)+'\n')
    print(f'Wrote {args.output}; {len(rows)} executions; {len(warnings)} evidence warnings; no release decision inferred.')
    return 1 if warnings else 0

if __name__=='__main__':raise SystemExit(main())
