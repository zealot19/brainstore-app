"""Compressed seven-day QA through authenticated Django HTTP requests, with CSRF checks.
Browser journeys are recorded separately. Never run against normal/production settings.
"""
import os,json,sys,traceback
from pathlib import Path
from datetime import date,timedelta,datetime
os.environ.setdefault('DJANGO_SETTINGS_MODULE','amour_settings')
import django
django.setup()
from django.conf import settings
from django.test import Client
from django.test.utils import setup_test_environment
from django.urls import reverse
from django.utils import timezone
from apps.core.models import Company,Branch
from apps.iam.models import User
ROOT=Path(settings.SIM_ROOT);assert ROOT.name=='amour-mezam-week';setup_test_environment()
c=Company.objects.get(code='AMOUR');day=int(sys.argv[1]);today=date(2026,12,14)+timedelta(days=day-1)
(ROOT/'clock.txt').write_text(str(today)+'T12:00:00+00:00')
R=json.loads((ROOT/'references.json').read_text());roster=json.loads((ROOT/'roster.json').read_text());events=[]
PWD=os.environ.get('AMOUR_TEST_PASSWORD','AmourWeek2026!')
def log(who,label,status,detail='',url=''):
    item={'day':day,'date':str(today),'actor':who,'action':label,'status':status,'detail':str(detail)[:2000],'url':url,'method':'authenticated HTTP client'};events.append(item)
    with (ROOT/'http-events.jsonl').open('a') as f:f.write(json.dumps(item,ensure_ascii=False)+'\n')
    print(who,label,status,str(detail)[:150],flush=True)
class Actor:
    def __init__(self,name):
        self.name=name;self.u=User.objects.get(company=c,username=name);self.client=Client(enforce_csrf_checks=True,raise_request_exception=False)
        self.client.get('/connexion/')
        r=self.client.post('/connexion/',{'username':name,'password':PWD,'branch':self.u.default_branch.code},HTTP_X_CSRFTOKEN=self.token)
        ok=r.status_code==302 and '/mot-de-passe' not in r.get('Location','')
        log(name,'login','PASS' if ok else 'FAIL',r.status_code)
    @property
    def token(self):return self.client.cookies.get(settings.CSRF_COOKIE_NAME).value
    def request(self,label,url,data=None,expected=(200,302)):
        try:
            kwargs={'HTTP_X_REQUESTED_WITH':'fetch','HTTP_X_CSRFTOKEN':self.token}
            r=self.client.get(url,**kwargs) if data is None else self.client.post(url,data,**kwargs)
            detail=r.json() if r.get('Content-Type','').startswith('application/json') else ''
            if r.status_code not in expected:
                if r.context:
                    detail={k:str(r.context.get(k).errors if hasattr(r.context.get(k),'errors') else r.context.get(k))[:1200] for k in ('form','errors','err','notice') if r.context.get(k)}
                if not detail:detail=r.content.decode(errors='replace')[-1500:]
            log(self.name,label,'PASS' if r.status_code in expected else 'FAIL',str(r.status_code)+' '+str(detail),url)
            return r
        except Exception as e:log(self.name,label,'ERROR',e,url)
    def trans(self,label,name,obj,tid,data=None,expected=(200,302)):
        return self.request(label,reverse(name,args=[obj.pk,tid]),data or {'note':'Simulation semaine Amour'},expected)
actors={}
def actor(suffix):
    name='am.'+suffix
    if name not in actors:actors[name]=Actor(name)
    return actors[name]
def check(label,yes,detail=''):log('AUDIT',label,'PASS' if yes else 'FAIL',detail)

# Week-end supplier payment, reporting, module imports and durable backup jobs.
from apps.business.models import Document,Settlement
from apps.accounting.models import ImportBatch,Journal,Entry
from apps.payroll.models import Payslip,Payment
from apps.hr.models import LeaveRequest
finance=actor('finance');accountant=actor('accountant');director=actor('direction');admin=actor('admin');employee=actor('employee')
dla=Branch.objects.get(company=c,code='DLA')
from apps.business.models import Operation as BusinessOperation
from apps.treasury.models import Treasury
from apps.treasury.services import balance
# Fund the approved tax/CNPS account by a visible bank-to-cash transfer, not by editing a balance.
if Payment.objects.filter(company=c,status='DRAFT').exists():
    transfer=BusinessOperation.objects.filter(company=c,kind='TRANSFER',label='AMOUR — provision cotisations').first()
    if not transfer:
        finance.request('create bank-to-cash payroll funding transfer',reverse('biz-od-transferts-new'),{'branch':str(dla.pk),'date':str(today),'treasury':R['bank'],'counter_treasury':R['main'],'label':'AMOUR — provision cotisations','amount':3000000,'vat_rate':'0','currency':'XAF','detail':'Provision explicite des paiements sociaux de la simulation'})
        transfer=BusinessOperation.objects.filter(company=c,kind='TRANSFER',label='AMOUR — provision cotisations').first()
    if transfer and transfer.status=='DRAFT':finance.trans('validate bank-to-cash funding transfer','biz-od-transferts-transition',transfer,'validate')
    for pay in Payment.objects.filter(company=c,status='DRAFT'):finance.trans('release payroll draft after funding','hr-paiements-transition',pay,'validate')

for doc in Document.objects.filter(company=c,direction='PURCHASE',kind='INVOICE').exclude(status='CANCELLED'):
    doc.refresh_from_db()
    if doc.rest>0:finance.request('pay supplier invoice through finance',reverse('biz-regl-achat-new'),{'partner':R['supplier'],'kind':'INVOICES','mode':'TRANSFER','date':str(today),'treasury':R['bank'],'amount':doc.rest,'branch':str(dla.pk),'doc':[str(doc.pk)],'alloc':[str(doc.rest)],'_request_key':'amour-week-'+doc.number.replace('/','-')})
# Financial separation and insufficient funds are tested as refusals, without reducing real balances.
for pay in Payment.objects.filter(company=c,status='VALIDATED')[:1]:
    employee.request('employee cannot validate payroll payment',reverse('hr-paiements-transition',args=[pay.pk,'validate']),{'note':'QA boundary'},expected=(403,))
other=Payslip.objects.filter(company=c).exclude(person_id=employee.u.person_id).first()
if other:employee.request('employee cannot open colleague payslip',reverse('espace:my_payslip',args=[other.pk]),expected=(404,))
# A normal leave request must have reached the HR workflow.
check('employee leave reviewed by HR',LeaveRequest.objects.filter(company=c,status__in=['APPROVED','PAID']).exists())
for module,kind,journal_code in [('G_BOOKING','TICKETS','BKG'),('G_BOOKING','PARCELS','BKG'),('G_BUSINESS','PURCHASES','ACH'),('G_BUSINESS','SALES','VTE'),('G_BUSINESS','CUSTOMERS','OD'),('G_BUSINESS','SUPPLIERS','OD'),('G_BUSINESS','STOCK','OD'),('G_BUSINESS','MISC','OD'),('G_HR','PAYROLL','PAIE'),('G_HR','PAYMENTS','PAIE')]:
    if not ImportBatch.objects.filter(company=c,module=module,kind=kind).exists():accountant.request('import '+module+' '+kind,reverse('acc-transactions-import'),{'op':'run','module':module,'kind':kind,'mode':'MONTH','month':12,'year':2026,'journal':str(Journal.objects.get(company=c,code=journal_code).pk)})
for batch in ImportBatch.objects.filter(company=c,status__in=['PENDING','PARTIAL']):accountant.trans('validate balanced accounting batch','acc-transactions-transition',batch,'validate')
accountant.request('duplicate source import must be refused',reverse('acc-transactions-import'),{'op':'run','module':'G_HR','kind':'PAYROLL','mode':'MONTH','month':12,'year':2026,'journal':str(Journal.objects.get(company=c,code='PAIE').pk)},expected=(422,))
for key in ('ventes','achats','stock','reglements','tresorerie'):director.request('commercial management report '+key,reverse('business:report',args=[key])+'?go=1&du=2026-12-14&au=2026-12-20')
for key in ('voyages','billets','colis','sessions'):director.request('transport management report '+key,reverse('stats:report',args=[key])+'?du=2026-12-14&au=2026-12-20')
for key in ('paie','personnel','presence'):director.request('HR management report '+key,reverse('payroll:report',args=[key])+'?go=1&period=2026-12')
for key in ('balance','journal','grandlivre','bilan','resultat'):accountant.request('accounting report '+key,reverse('accounting:report',args=[key])+'?go=1&du=2026-12-14&au=2026-12-20')
r=accountant.request('export trial balance CSV',reverse('accounting:report',args=['balance'])+'?fmt=csv&du=2026-12-01&au=2026-12-31')
if r is not None and r.status_code==200 and 'text/csv' in r.get('Content-Type',''):(ROOT/'trial-balance.csv').write_bytes(r.content)
# Existing HTML editor is configured for Amour, and its canonical output is checked.
from apps.documents.layouts import LAYOUTS
from apps.documents.models import DocumentTemplate
from apps.ticketing.models import Ticket
if not DocumentTemplate.objects.filter(company=c,doc_type=LAYOUTS['ticket'].doc_type).exists():admin.request('create company-specific ticket HTML',reverse('documents:html_layouts'),{'code':'ticket'})
tpl=DocumentTemplate.objects.get(company=c,doc_type=LAYOUTS['ticket'].doc_type)
admin.request('save Amour ticket layout',reverse('conf-modeles-source',args=[tpl.pk]),{'source':'<style>.cols{display:grid;grid-template-columns:2fr 1fr;gap:12px}h1{color:#8b1d40}</style><h1>{{ entreprise.nom }}</h1><div class="cols"><section><b>{{ ticket.passenger_name }}</b><p>{{ ticket.from_station }} → {{ ticket.to_station }}</p><strong>{{ ticket.amount|money }} FCFA</strong></section><section>Place {{ ticket.seat_number }}{{ ticket.qr }}</section></div>'})
ticket=Ticket.objects.filter(company=c,status='BOARDED').first()
if ticket:
    r=actor('ticket.dla' if ticket.branch.code=='DLA' else 'ticket.bda').request('canonical company-specific ticket',reverse('documents:document',args=['ticket',ticket.pk]))
    if r is not None:check('company-specific HTML uses actual passenger',ticket.passenger_name in r.content.decode() and 'Amour Mezam' in r.content.decode())
# Simulated internal collaboration only: no external provider is configured.
employee.request('send internal HR follow-up',reverse('espace:mail_send'),{'internal':'on','to':'hr@amour-mezam.example.invalid','subject':'AMOUR QA — bilan de semaine','body':'Merci pour le suivi de mon congé et de mon bulletin.'})
actor('hr').request('read internal HR mailbox',reverse('espace:mailbox')+'?folder=INTERNAL')
for code in ('ADMIN','BOOKING','BUSINESS','HRPAYROLL','ACCOUNTING'):admin.request('queue '+code+' data backup',reverse('sec-sauvegardes-new'),{'module_code':code,'kind':'DATA'})
# Leave the already approved/paid December period open: this simulated week ends before month-end.
(ROOT/'week-close-events.json').write_text(json.dumps(events,ensure_ascii=False,indent=2))
print('WEEK CLOSE',len(events),'events',sum(x['status']!='PASS' for x in events),'non-passing',flush=True)
