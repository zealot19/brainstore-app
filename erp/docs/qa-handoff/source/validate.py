"""Structural validation of the unexecuted QA handoff; no application test claims."""
import csv
import json
from pathlib import Path
import re
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parent.parent

def read(name):
 with (ROOT/name).open(encoding='utf-8-sig',newline='') as file:return list(csv.DictReader(file))


def main():
 counts=json.loads((ROOT/'coverage-manifest.json').read_text())
 cases=read('test-cases.csv');ids={row['CaseID'] for row in cases}
 assert len(ids)==len(cases)==counts['case_count']==181
 for row in cases:
  assert all(row[key].strip() for key in ['CaseID','Task','Role','DataPack','Prerequisites','Steps','ExpectedResults'])
  assert row['Priority'] in {'P0','P1','P2'}
 week=read('company-week-log.csv')
 assert len(week)==counts['company_week_role_executions']==154
 assert len({row['WeekExecutionID'] for row in week})==154
 assert all(row['LoginResult']==row['TaskResult']=='NOT_RUN' for row in week)
 result=read('execution-results.csv')
 assert len(result)==181 and {row['CaseID'] for row in result}==ids
 assert len({row['ExecutionID'] for row in result})==181
 for row in result:
  assert row['Status']=='NOT_RUN'
  assert all(not row[key] for key in ['Tester','ObservedResult','Evidence','DefectIDs'])
 registers={'permission-matrix.csv':('privileges',['Allow','NoGrant','OtherBranch','OtherCompany','RevokedSession']),
  'screen-inventory.csv':('registered_navigation_entries',['Status']),
  'function-coverage.csv':('functions',['Status']),
  'configuration-results.csv':('configuration_functions',['CreatePersistence','FieldValidation','EditCancelConflict','DeleteRestoreReferences','ScopeAudit']),
  'document-inventory.csv':('document_catalogue_entries',['FR','EN','PropertiesCopy','LayoutVersion','Scope','PDF','PhysicalPrinter']),
  'requirements-traceability.csv':('requirements',['Status']),
  'acceptance-results.csv':('acceptance_tests',['Status'])}
 for name,(count_key,status_keys) in registers.items():
  rows=read(name);assert len(rows)==counts[count_key],name
  for row in rows:
   assert all(row[key]=='NOT_RUN' for key in status_keys),name
   for key in ['BusinessCases','CaseIDs']:
    if row.get(key):assert set(part.strip() for part in row[key].split(';'))<=ids,(name,row)
 for row in read('function-coverage.csv'):assert row['BusinessCases'] or row['ConfigurationProtocol'],row['Function']
 assert {row['RequirementID'] for row in read('requirements-traceability.csv')}=={f'NFR-{i:02d}' for i in range(1,21)}
 acceptance={row['AcceptanceID']:row for row in read('acceptance-results.csv')}
 assert set(acceptance)=={f'T{i:02d}' for i in range(1,19)}
 assert acceptance['T15']['Title']=='Data portability' and acceptance['T17']['Title']=='Peak workload'
 text=(ROOT/'TEST-CASES.md').read_text()
 assert all('### '+id+' — ' in text for id in ids)
 class Page(HTMLParser):
  def __init__(self):super().__init__();self.ids=[];self.links=[]
  def handle_starttag(self,tag,attrs):
   values=dict(attrs)
   if 'id' in values:self.ids.append(values['id'])
   if tag=='a' and 'href' in values:self.links.append(values['href'])
 page=Page();page.feed((ROOT/'QA-HANDOFF.html').read_text())
 assert len(page.ids)==len(set(page.ids))
 assert ids<=set(page.ids)
 for href in page.links:
  if href.startswith('#'):assert href[1:] in page.ids,href
  elif not href.startswith(('http:','https:','mailto:')):assert (ROOT/href.split('#')[0]).is_file(),href
 for name in ['TEST-PLAN.md','ROLES-AND-DATA.md','DEFECT-TEMPLATE.md','FINAL-REPORT-TEMPLATE.md','FIELD-CHECKLIST.csv','fixture-register.csv','RECONCILIATION.csv','summarize_results.py','references/cameroon-requirements.md','references/implementation-baseline.md']:
  assert (ROOT/name).is_file(),name
 report={'validation':'PASS','meaning':'Packet structure/coverage links only; no platform QA tests executed',**counts,'all_blank_results':'NOT_RUN','unique_case_ids':len(ids),'original_acceptance_identifiers':'T01–T18 verified; portability T15; peak T17','html_local_links':'Resolved','credentials_or_company_records_read':False}
 (ROOT/'PACKET-CHECKS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(f'QA packet valid: {len(ids)} scenarios, {counts["privileges"]} privileges, {counts["registered_navigation_entries"]} navigation entries; all results NOT_RUN.')

if __name__=='__main__':main()
