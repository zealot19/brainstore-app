"""Read-only reconciliation of the isolated simulation and its evidence."""
import os,json,hashlib
from pathlib import Path
from collections import Counter
os.environ.setdefault('DJANGO_SETTINGS_MODULE','amour_settings')
import django;django.setup()
from django.conf import settings
from django.db.models import Sum
from django.utils import timezone
from apps.core.models import Company
from apps.iam.models import User,UserSession,LoginAttempt
from apps.espace.models import Task
from apps.ticketing.models import Ticket
from apps.courier.models import Baggage,Parcel,ParcelHandover
from apps.trips.models import Trip
from apps.treasury.models import CashSession,Treasury,Payment as Collection,Operation
from apps.treasury.services import balance
from apps.business.models import Document,Settlement,Article,PosSession
from apps.business.stock import on_hand
from apps.hr.models import Contract,LeaveRequest
from apps.payroll.models import Payslip,Payment as PayrollPayment
from apps.accounting.models import Entry,EntryLine,ImportBatch
from apps.plateforme.models import BackgroundJob,Backup
from apps.messagerie.models import InternalMessage,InternalRecipient
ROOT=Path(settings.SIM_ROOT);assert ROOT.name=='amour-mezam-week'
c=Company.objects.get(code='AMOUR')
def counts(q,field='status'):return dict(Counter(q.values_list(field,flat=True)))
def total(q,field):return q.aggregate(n=Sum(field))['n'] or 0
staff=[]
for u in User.objects.filter(company=c).order_by('username'):
    browser=UserSession.objects.filter(user=u,user_agent__contains='Chrome')
    dates=sorted({timezone.localtime(s.created_at).date().isoformat() for s in browser})
    staff.append({'username':u.username,'superuser':u.is_superuser,'person_link':str(u.person_id),'contracts':Contract.objects.filter(company=c,person_id=u.person_id).count(),'browser_days':dates,'browser_logins':browser.count(),'http_login_successes':LoginAttempt.objects.filter(username=u.username,success=True).count(),'done_tasks':Task.objects.filter(user=u,status='DONE').count(),'own_payslips':Payslip.objects.filter(company=c,person_id=u.person_id).count()})
collections=Collection.objects.filter(company=c);cash=CashSession.objects.filter(company=c);ps=Payslip.objects.filter(company=c);entries=Entry.objects.filter(company=c);lines=EntryLine.objects.filter(entry__company=c,entry__status='VALIDATED');docs=Document.objects.filter(company=c)
parcels=Parcel.objects.filter(company=c);treasuries={t.code:balance(t) for t in Treasury.objects.filter(company=c)}
source_before=json.loads((ROOT/'source-before.json').read_text());changed=[s for s,h in source_before.items() if not Path(s).exists() or hashlib.sha256(Path(s).read_bytes()).hexdigest()!=h]
days=[json.loads((ROOT/f'day-{d}.json').read_text()) for d in range(1,8)]
report={
 'company':c.settings.name,'code':c.code,'week':'2026-12-14 to 2026-12-20','compressed_time':True,'base_source_commit':'cd5a041','product_source_changes':changed,
 'staff':staff,'staff_count':len(staff),'browser_all_days_all_staff':all(len(s['browser_days'])==7 for s in staff),'contracts':Contract.objects.filter(company=c).count(),'tasks':counts(Task.objects.filter(company=c)),
 'trips':counts(Trip.objects.filter(company=c)), 'tickets':counts(Ticket.objects.filter(company=c)), 'ticket_count':Ticket.objects.filter(company=c).count(),
 'baggage':counts(Baggage.objects.filter(company=c)),'parcels':counts(parcels),'parcel_handovers':ParcelHandover.objects.filter(parcel__company=c).count(),'parcel_expected_charge':total(parcels,'price'),'parcel_collected':total(collections.filter(source='PARCEL'),'amount'),
 'collections':{source:total(collections.filter(source=source),'amount') for source in ('TICKET','BAGGAGE','PARCEL','DELIVERY')},'cash_sessions':counts(cash),'cash_gaps':total(cash,'gap'),'cash_sessions_nonzero_gap':cash.exclude(gap=0).count(),'cash_session_open':cash.filter(status='OPEN').count(),'treasury_balances':treasuries,'negative_treasuries':[k for k,v in treasuries.items() if v<0],
 'business_documents':[{'number':d.number,'direction':d.direction,'kind':d.kind,'status':d.status,'date':str(d.date),'total':d.total_ttc,'paid':d.paid_amount,'rest':d.rest} for d in docs.order_by('date','number')],
 'business_document_counts':dict(Counter((d.direction+' '+d.kind) for d in docs)),'pos_days':PosSession.objects.filter(company=c).count(),'supplier_settlements':Settlement.objects.filter(company=c,direction='PURCHASE').count(),'stock_on_hand':str(on_hand(c,Article.objects.get(company=c,ref='AM-FILTRE'))),
 'leave_requests':list(LeaveRequest.objects.filter(company=c).values('status','days','start_date','end_date')),
 'payslips':counts(ps),'payslip_settlement':counts(ps,'settlement_status'),'payroll_gross':total(ps,'gross'),'payroll_net':total(ps,'net'),'payroll_payments':counts(PayrollPayment.objects.filter(company=c)),'payroll_payments_total':total(PayrollPayment.objects.filter(company=c,status='VALIDATED'),'amount'),
 'accounting_partial_reports':list(ImportBatch.objects.filter(company=c,status='PARTIAL').values('number','module','kind','report')),'accounting_batches':counts(ImportBatch.objects.filter(company=c)),'accounting_entries':counts(entries),'accounting_debit':total(lines,'debit'),'accounting_credit':total(lines,'credit'),'unbalanced_entries':[e.number for e in entries.filter(status='VALIDATED') if e.total_debit!=e.total_credit],
 'backup_jobs':counts(BackgroundJob.objects.filter(company=c)),'backups':counts(Backup.objects.filter(company=c)),
 'internal_messages':InternalMessage.objects.filter(sender__company=c).count(),
 'daily_results':[{'day':d['day'],'requests_and_checks':d['events'],'passed':d['passed'],'nonpassing':len(d['failed'])} for d in days],
 'checks':{'all_19_real_browser_logins_each_day':all(len(s['browser_days'])==7 for s in staff),'all_19_have_contract':all(s['contracts']==1 for s in staff),'all_19_completed_7_tasks':all(s['done_tasks']==7 for s in staff),'all_19_payslips_paid':ps.count()==19 and not ps.exclude(settlement_status='PAID').exists(),'all_parcels_delivered':not parcels.exclude(status='DELIVERED').exists(),'parcels_charged_once':total(collections.filter(source='PARCEL'),'amount')==total(parcels,'price'),'all_counter_sessions_settled':not cash.exclude(status='SETTLED').exists(),'zero_cash_gaps':not cash.exclude(gap=0).exists(),'no_negative_treasury':not any(v<0 for v in treasuries.values()),'validated_entries_balance':total(lines,'debit')==total(lines,'credit') and not any(e.total_debit!=e.total_credit for e in entries.filter(status='VALIDATED')),'all_accounting_entries_validated':not entries.exclude(status='VALIDATED').exists(),'all_arriving_baggage_withdrawn':not Baggage.objects.filter(company=c).exclude(status='WITHDRAWN').exists(),'five_module_backups_done':Backup.objects.filter(company=c,status='DONE').count()==5,'product_code_unchanged':not changed}
}
import csv
exports={}
for label,path in [('week',Path('docs/amour-mezam-week/trial-balance-week.csv')),('december',ROOT/'trial-balance.csv')]:
    if path.exists():
        rows=list(csv.reader(path.open(encoding='utf-8-sig',newline=''),delimiter=';'))
        exports[label]={'movement_debit':sum(int(row[4]) for row in rows[1:]),'movement_credit':sum(int(row[5]) for row in rows[1:])}
report['trial_balance_exports']=exports
report['checks']['december_export_matches_validated_ledger']=exports.get('december',{}).get('movement_debit')==report['accounting_debit'] and exports.get('december',{}).get('movement_credit')==report['accounting_credit']
week_lines=lines.filter(entry__date__range=['2026-12-14','2026-12-20'])
report['checks']['week_export_matches_its_date_range']=exports.get('week',{}).get('movement_debit')==total(week_lines,'debit') and exports.get('week',{}).get('movement_credit')==total(week_lines,'credit')
(ROOT/'closing-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str))
print(json.dumps({k:v for k,v in report.items() if k not in ('staff','business_documents')},ensure_ascii=False,indent=2,default=str))
