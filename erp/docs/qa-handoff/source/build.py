"""Build the QA packet from authored cases and live code metadata, without DB access."""
import csv
import html
import json
import os
from pathlib import Path
import re
import sys
from collections import Counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
ERP=ROOT.parents[1]
sys.path.insert(0,str(ERP))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings.test')
from django.db.backends.base.base import BaseDatabaseWrapper

def deny_database(*args,**kwargs):raise RuntimeError('QA document generation must not access company records')
BaseDatabaseWrapper.ensure_connection=deny_database
import django
django.setup()
from apps.plateforme.manifests import ADMIN
from apps.transport.manifest import MANIFEST as BOOKING
from apps.hr.manifest import MANIFEST as HRPAYROLL
from apps.business.manifest import MANIFEST as BUSINESS
from apps.accounting.manifest import MANIFEST as ACCOUNTING
from apps.ui.registry import ENTRIES,MENU_LABEL
from apps.documents.layouts import LAYOUTS

MANIFESTS=[ADMIN,BOOKING,BUSINESS,HRPAYROLL,ACCOUNTING]
CASES=json.loads((HERE/'cases.json').read_text())
BY_ID={case['id']:case for case in CASES}
ALL_FUNCTIONS={m['code']+'.'+f['code'] for m in MANIFESTS for f in m['functions']}

def write_csv(name,fields,rows):
 with (ROOT/name).open('w',newline='',encoding='utf-8-sig') as file:
  writer=csv.DictWriter(file,fieldnames=fields,extrasaction='raise',lineterminator='\n');writer.writeheader();writer.writerows(rows)


def write_json(name,data):(ROOT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')


def linked_cases(function):return '; '.join(c['id'] for c in CASES if function in c['functions'])


def inline(text):
 text=html.escape(text)
 text=re.sub(r'`([^`]+)`',r'<code>\1</code>',text)
 text=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',text)
 return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',text)


def markdown(text):
 out=[];code=False;table=False
 for line in text.splitlines():
  if line.startswith('```'):
   out.append('</code></pre>' if code else '<pre><code>');code=not code;continue
  if code:out.append(html.escape(line)+'\n');continue
  if line.startswith('|'):
   if re.match(r'^\|[\s:|-]+\|$',line):continue
   cells=[item.strip() for item in line.strip('|').split('|')]
   tag='td' if table else 'th'
   if not table:out.append('<table>');table=True
   out.append('<tr>'+''.join('<'+tag+'>'+inline(cell)+'</'+tag+'>' for cell in cells)+'</tr>');continue
  if table:out.append('</table>');table=False
  if not line.strip():continue
  match=re.match(r'^(#{1,6}) (.*)',line)
  if match:out.append(f'<h{len(match[1])}>'+inline(match[2])+f'</h{len(match[1])}>')
  elif re.match(r'^(?:\d+\.|-) ',line):out.append('<p class="list-item">'+inline(line)+'</p>')
  else:out.append('<p>'+inline(line)+'</p>')
 if table:out.append('</table>')
 return '\n'.join(out)


def main():
 assert len(BY_ID)==len(CASES),'Duplicate case IDs'
 for case in CASES:
  assert case['steps'] and all(s.strip() for s in case['steps'])
  assert case['priority'] in {'P0','P1','P2'}
  assert set(case['functions'])<=ALL_FUNCTIONS,(case['id'],set(case['functions'])-ALL_FUNCTIONS)
 fields=['CaseID','Area','Priority','Role','DataPack','Task','Prerequisites','Steps','ExpectedResults','Functions','Requirements']
 definitions=[];executions=[]
 for case in CASES:
  definitions.append(dict(zip(fields,[case['id'],case['area'],case['priority'],case['role'],case['data_pack'],case['title'],case['prerequisites'], '\n'.join(f'{i}. {step}' for i,step in enumerate(case['steps'],1)),case['expected'],'; '.join(case['functions']),'; '.join(case['requirements'])])))
  executions.append(dict(ExecutionID=case['id']+'-01',RunID='',CaseID=case['id'],Area=case['area'],Priority=case['priority'],Variant='',Tester='',Timestamp='',Build='',Environment='',Database='',BrowserDevice='',Language='',CompanyBranch='',ActualRoleUser='',FixtureIDs='',Status='NOT_RUN',ObservedResult='',Evidence='',DefectIDs='',BlockedReason='',NAReason='',ApprovedBy='',RetestOf=''))
 write_csv('test-cases.csv',fields,definitions)
 write_csv('execution-results.csv',list(executions[0]),executions)
 week=[]
 guidance={
 'IT':'Check authorised user/configuration changes, audit and backup status; do not release money.',
 'DIRECTOR':'Review the five-module management picture and unresolved exceptions with supporting reports.',
 'MANAGER-DLA':'Approve/review Douala operations, counter settlement and unresolved trip/cargo issues.',
 'MANAGER-BDA':'Approve/review Bamenda operations, counter settlement and unresolved trip/cargo issues.',
 'SELLER-DLA':'Operate own Douala counter; sell/reserve, verify receipts and close/count own shift.',
 'SELLER-BDA':'Operate own Bamenda counter; sell/reserve, verify receipts and close/count own shift.',
 'RECEIVER-DLA':'Receive and hand over eligible incoming cargo at Douala without origin grants.',
 'RECEIVER-BDA':'Receive and hand over eligible incoming cargo at Bamenda without origin grants.',
 'DISPATCH':'Plan/check/start/arrive eligible trip and reconcile manifest/cargo states.',
 'FLEET':'Review vehicle compliance and record approved maintenance/breakdown follow-up.',
 'BUYER':'Prepare approved purchase/receipt/invoice and verify supplier obligation; do not release payment.',
 'SALES':'Prepare quote/order/delivery/invoice or approved return; verify partner exposure.',
 'STORE':'Receive/issue/count assigned stock and reconcile lot/warehouse history.',
 'SHOP':'Use own POS cart/checkout/recovery; verify source receipt/stock and close day.',
 'HR':'Process employee/contract/leave/career task for the day under approved effective dates.',
 'PAY-PREP':'Review payroll inputs; simulate only in designated period; do not approve/pay own work.',
 'PAY-APPROVE':'Review payroll exceptions/snapshot and approve only designated eligible work.',
 'FINANCE':'Release approved receipts/payments/refunds and independently reconcile treasury/provider/bank.',
 'ACCOUNTANT':'Review/import source evidence, validate allowed entries and reconcile reports without editing originals.',
 'AUDITOR':'Read approved scoped history/reports and review evidence; perform no write.',
 'EMPLOYEE-A':'Use own task/calendar/message/leave/payslip workflow; no access to employee B.',
 'EMPLOYEE-B':'Use own task/calendar/message/leave/payslip workflow; no access to employee A.'}
 for day in range(1,8):
  for alias,task in guidance.items():
   week.append(dict(WeekExecutionID=f'WEEK-D{day}-{alias}',Day=day,BusinessDate='',RoleAlias=alias,ActualUser='',CompanyBranch='',Build='',LoginResult='NOT_RUN',TaskGuidance=task,TaskPerformed='',LinkedCaseIDs='INT-004',SourceUUIDs='',ExpectedResult='',ObservedResult='',DailyReconciliationRef='',TaskResult='NOT_RUN',Evidence='',DefectIDs='',BlockerOrException=''))
 write_csv('company-week-log.csv',list(week[0]),week)

 configs=[];permissions=[];coverage=[]
 for manifest in MANIFESTS:
  module=manifest['code']
  for function in manifest['functions']:
   key=module+'.'+function['code'];menu=function.get('menu','')
   config=(('onfig' in menu or menu in {'Articles','Paramétrage','Partenaires'}) or (module=='BUSINESS' and function['code'] in {'magasins','banques','caisses'}))
   if config:
    configs.append(dict(ConfigID='CFG-'+str(len(configs)+1).zfill(3),Module=module,Function=key,Label=function['label'],Menu=menu,Protocol='UP-02',BusinessCases=linked_cases(key),Tester='',Build='',FixtureIDs='',CreatePersistence='NOT_RUN',FieldValidation='NOT_RUN',EditCancelConflict='NOT_RUN',DeleteRestoreReferences='NOT_RUN',ScopeAudit='NOT_RUN',NAReason='',Evidence='',DefectIDs=''))
   coverage.append(dict(Module=module,Function=key,Label=function['label'],BusinessCases=linked_cases(key),ConfigurationProtocol='UP-02' if config else '',ScreenProtocol='UP-01',PermissionProtocol='UP-03',Status='NOT_RUN',Evidence='',DefectIDs='',ApprovedException=''))
   for privilege in function['privileges']:
    code=key+'.'+privilege['code']
    permissions.append(dict(ACLID='ACL-'+str(len(permissions)+1).zfill(4),Module=module,Privilege=code,Action=privilege['label'],Protocol='UP-03',BusinessCases=linked_cases(key),AllowedActor='',DeniedActor='',FixtureOperation='',Allow='NOT_RUN',NoGrant='NOT_RUN',OtherBranch='NOT_RUN',OtherCompany='NOT_RUN',RevokedSession='NOT_RUN',Expected='Approved grant + scope required; direct requests protected; legacy prohibited actions remain disabled',NAReason='',Tester='',Build='',Evidence='',DefectIDs=''))
 write_csv('configuration-results.csv',list(configs[0]),configs)
 write_csv('permission-matrix.csv',list(permissions[0]),permissions)
 write_csv('function-coverage.csv',list(coverage[0]),coverage)
 screens=[]
 for entry in ENTRIES:
  try:url=entry.url
  except Exception as error:raise RuntimeError('Cannot resolve registered route '+entry.url_name) from error
  screens.append(dict(ScreenID=entry.id,Module=entry.module,Menu=MENU_LABEL.get(entry.menu,entry.menu),Title=entry.title,URL=url,RouteName=entry.url_name,Privilege=entry.priv,AnyPrivilegePrefix=entry.any_prefix,AnyPrivileges='; '.join(entry.any_privs),NeedsModule=entry.needs_module,PlatformOnly=entry.platform_only,Protocol='UP-01',AuthorizedRole='',Status='NOT_RUN',LanguageDeviceVariant='',Evidence='',DefectIDs='',ApprovedException=''))
 write_csv('screen-inventory.csv',list(screens[0]),screens)
 documents={}
 for manifest in MANIFESTS:
  for typ in manifest.get('document_types',[]):documents[(manifest['code'],typ)]={'label':typ,'origin':'Manifest declaration / may be legacy alias','layout':''}
 for layout in LAYOUTS.values():documents[(layout.module,layout.doc_type)]={'label':layout.label,'origin':'HTML layout registry','layout':layout.key}
 docs=[dict(DocumentID='DOCINV-'+str(i).zfill(3),Module=module,Type=typ,Label=data['label'],Origin=data['origin'],LayoutKey=data['layout'],Protocol='UP-04',BusinessCases='DOC-001; DOC-002; DOC-003; DOC-004; DOC-005; DOC-006',ResolvedActualRoute='',TemplateFixture='',FR='NOT_RUN',EN='NOT_RUN',PropertiesCopy='NOT_RUN',LayoutVersion='NOT_RUN',Scope='NOT_RUN',PDF='NOT_RUN',PhysicalPrinter='NOT_RUN',Evidence='',DefectIDs='',AliasOrApprovedException='') for i,((module,typ),data) in enumerate(sorted(documents.items()),1)]
 write_csv('document-inventory.csv',list(docs[0]),docs)
 requirements=json.loads((HERE/'requirements.json').read_text())
 write_csv('requirements-traceability.csv',list(requirements[0]),requirements)
 acceptance=json.loads((HERE/'acceptance.json').read_text())
 write_csv('acceptance-results.csv',list(acceptance[0]),acceptance)
 inventory=dict(date='2026-12-21',baseline_application_commit='79cd20b',case_count=len(CASES),company_week_role_executions=len(week),cases_by_area=dict(Counter(c['area'] for c in CASES)),cases_by_priority=dict(Counter(c['priority'] for c in CASES)),functions=len(coverage),privileges=len(permissions),registered_navigation_entries=len(screens),configuration_functions=len(configs),document_catalogue_entries=len(docs),html_layouts=len(LAYOUTS),requirements=len(requirements),acceptance_tests=len(acceptance),database_access='Blocked: no company data or credentials read',initial_execution_status='NOT_RUN')
 write_json('coverage-manifest.json',inventory)
 casebook=['# Detailed business test cases','','Version 1.0 · All results initially NOT_RUN. Use TEST-PLAN.md universal protocols and ROLES-AND-DATA.md fixtures.','']
 sections=[]
 for area in dict.fromkeys(c['area'] for c in CASES):
  casebook+=['## '+area,''];cards=[]
  for c in [r for r in CASES if r['area']==area]:
   casebook+=['### '+c['id']+' — '+c['title'],'',f"Priority: {c['priority']} · Actor: {c['role']} · Fixture: {c['data_pack']}",'','Before: '+c['prerequisites'],'']+[f'{i}. {step}' for i,step in enumerate(c['steps'],1)]+['','Expected: '+c['expected'],'','Record: actual result, source IDs, before/after effects, evidence, status and defect links.','']
   cards.append('<article class="case" id="'+c['id']+'"><h3>'+inline(c['id']+' — '+c['title'])+'</h3><p class="meta">'+inline(c['priority']+' | '+c['role']+' | '+c['data_pack'])+'</p><p><strong>Before:</strong> '+inline(c['prerequisites'])+'</p><ol>'+''.join('<li>'+inline(step)+'</li>' for step in c['steps'])+'</ol><p><strong>Expected:</strong> '+inline(c['expected'])+'</p></article>')
  sections.append('<section><h2>'+html.escape(area)+'</h2>'+''.join(cards)+'</section>')
 (ROOT/'TEST-CASES.md').write_text('\n'.join(casebook))
 style='''body{font:14px/1.55 Arial,sans-serif;color:#182c3b;max-width:1100px;margin:30px auto;padding:0 24px}h1{font-size:28px}h2{font-size:21px;border-bottom:1px solid #ccd6dc;padding-top:18px}h3{font-size:16px}table{border-collapse:collapse;width:100%;margin:14px 0}td,th{border:1px solid #d5dde2;text-align:left;vertical-align:top;padding:7px}th{background:#edf3f6}code,pre{font-size:12px;background:#f2f5f7;white-space:pre-wrap;overflow-wrap:anywhere}a{color:#075c8a}.case{border:1px solid #d6e0e7;border-left:4px solid #16758a;padding:12px 18px;margin:16px 0;break-inside:avoid}.meta{font-size:12px;color:#4c6170}.list-item{margin-left:16px}.banner{padding:14px;background:#edf5f8}nav{padding:12px;background:#eef3f6;display:flex;flex-wrap:wrap;gap:14px}@media print{body{font-size:10pt;max-width:none;margin:0;padding:0}nav{display:none}h2{break-after:avoid}.case{break-inside:avoid}a{color:inherit}@page{size:A4;margin:16mm}'''
 doc='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>BrainStore ERP — QA handoff</title><style>'+style+'</style><nav><a href="#plan">Test plan</a><a href="#fixtures">Roles and fixtures</a><a href="#cases">181 test cases</a><a href="test-cases.csv">Case CSV</a><a href="execution-results.csv">Results CSV</a><a href="FINAL-REPORT-TEMPLATE.md">Report template</a></nav><p class="banner">Unexecuted QA handoff · '+str(len(CASES))+' authored scenarios · '+str(len(permissions))+' privilege checks · '+str(len(screens))+' navigation entries · NOT_RUN until engineers provide evidence.</p><main><section id="plan">'+markdown((ROOT/'TEST-PLAN.md').read_text())+'</section><section id="fixtures">'+markdown((ROOT/'ROLES-AND-DATA.md').read_text())+'</section><h1 id="cases">Detailed business scenarios</h1>'+''.join(sections)+'</main></html>'
 (ROOT/'QA-HANDOFF.html').write_text(doc)
 print(json.dumps(inventory,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
