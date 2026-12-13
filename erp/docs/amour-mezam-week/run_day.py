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
(ROOT/'clock.txt').write_text(str(today)+'T06:30:00+00:00')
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
# Each role starts work, reviews its permitted screen, and creates/completes its own task.
from apps.espace.models import Task
homes={'ADMIN':'/administration/','BOOKING':'/transport/voyages/voyages/','BUSINESS':'/commerce/','HRPAYROLL':'/rh/','ACCOUNTING':'/comptabilite/'}
rolepages={'am.employee':'/moi/conges/','am.driver.dla':'/moi/calendrier/','am.driver.bda':'/moi/calendrier/','am.cashier':'/transport/tresorerie/sessions/','am.parcel.dla':'/transport/colisage/colis/','am.parcel.bda':'/transport/colisage/reception/','am.store':reverse('biz-inventaire-list'),'am.buyer':'/commerce/achats/commande/','am.sales':'/commerce/point-de-vente/','am.finance':'/paie/paiements/','am.accountant':'/comptabilite/'}
for person in roster:
    a=actor(person['username'][3:]);a.request('daily personal profile','/moi/profil/')
    a.request('daily role workspace',rolepages.get(a.name,homes[person['module']]))
    title=f'AMOUR J{day} — {person["job"]}'
    task=Task.objects.filter(user=a.u,title=title).first()
    if not task:
        a.request('create daily work task','/moi/calendrier/nouvelle/',{'title':title,'priority':3,'due_date':str(today),'due_time':'17:00','description':'Point de travail quotidien — simulation QA'})
        task=Task.objects.filter(user=a.u,title=title).first()
    if task and task.status!='DONE':a.request('complete daily task',reverse('espace:task_state',args=[task.pk,'done']),{})
# Establish missing fourth vehicle document through the manager's ordinary form.
from apps.fleet.models import Vehicle,VehicleDocument
from apps.trips.models import Trip
from apps.trips import services as TS
from apps.ticketing.models import Ticket
from apps.courier.models import Baggage,Parcel
from apps.transport.models import ParcelType
from apps.treasury.models import Treasury,CashSession
from apps.treasury.services import totals
from apps.business.models import Document,PosSession,StockMove
# Both receiving counters must open before either bus arrives.
for suffix in ('dla','bda'):
    for kind,code in [('ticket','T-'),('parcel','P-')]:
        clerk=actor(kind+'.'+suffix);desk=Treasury.objects.get(company=c,code=code+suffix.upper())
        if not CashSession.objects.filter(cashier=clerk.u,status='OPEN').exists():clerk.request('open counter before branch arrivals',reverse('treasury:till'),{'op':'open','desk':str(desk.pk),'float':0,'title':f'Amour J{day} {desk.code}'})

for origin,destination in [('DLA','BDA'),('BDA','DLA')]:
    suffix=origin.lower();trip=Trip.objects.get(company=c,code=f'AM-D{day}-{origin}')
    mgr=actor('manager.'+suffix);seller=actor('ticket.'+suffix);sender=actor('parcel.'+suffix);receiver=actor('parcel.'+destination.lower());dispatch=actor('dispatch')
    if day==1 and not VehicleDocument.objects.filter(vehicle=trip.vehicle,kind='BLUE_CARD').exists():
        dispatch.request('missing document blocks departure',reverse('trips:control')+f'?trip={trip.pk}',{'action':'start'},expected=(200,))
        mgr.request('register valid blue card',reverse('bk-documents-new'),{'vehicle':str(trip.vehicle_id),'kind':'BLUE_CARD','number':'QA-BLUE-'+origin,'issued_on':'2026-01-01','expires_on':'2027-12-31'})
    for a,deskcode in [(seller,'T-'+origin),(sender,'P-'+origin)]:
        desk=Treasury.objects.get(company=c,code=deskcode)
        if not CashSession.objects.filter(cashier=a.u,status='OPEN').exists():a.request('open daily counter',reverse('treasury:till'),{'op':'open','desk':str(desk.pk),'float':0,'title':f'Amour J{day} {deskcode}'})
    desk=Treasury.objects.get(company=c,code='T-'+origin)
    for seat in (1,2,3,4):
        name=f'CLIENT AM J{day} {origin} {seat}'
        if not Ticket.objects.filter(company=c,trip=trip,passenger_name=name).exists():
            seller.request('sell paid ticket' if seat<4 else 'reserve seat',reverse('ticketing:sell'),{'trip':str(trip.pk),'dest':str(trip.route.to_station_id),'desk':str(desk.pk),'seat':seat,'name':name,'phone':'+237690000100','id_type':'CNI','id_number':'QA-ID-'+str(day)+origin+str(seat),'received':'7000','mode':'CASH','reserve':'1' if seat==4 else '0'})
    first=Ticket.objects.filter(trip=trip,seat_number=1).first()
    if first:
        seller.request('print ticket HTML',reverse('ticketing:print',args=[first.pk]))
        if not Baggage.objects.filter(trip=trip,ticket=first).exists():seller.request('register linked baggage',reverse('bk-bagages-new'),{'trip':str(trip.pk),'ticket':str(first.pk),'owner_name':first.passenger_name,'phone':first.phone,'type':str(ParcelType.objects.get(company=c,code='STD').pk),'count':1,'weight_kg':'10','declared_value':10000,'price':1000,'payment_mode':'CASH','treasury':str(desk.pk),'description':'Sac QA'})
    parcel=Parcel.objects.filter(company=c,sender_name=f'EXPEDITEUR J{day} {origin}').first()
    if not parcel:
        sender.request('register pay-on-arrival parcel',reverse('bk-colis-new'),{'route':str(trip.route_id),'to_station':str(trip.route.to_station_id),'type':str(ParcelType.objects.get(company=c,code='STD').pk),'sender_name':f'EXPEDITEUR J{day} {origin}','sender_phone':'+237690000101','sender_id_type':'CNI','sender_id_number':'QA-SENDER','recipient_name':f'DESTINATAIRE J{day} {destination}','recipient_phone':'+237690000102','count':2,'weight':4,'weight_unit':'kg','declared_value':20000,'price':2000,'payment_mode':'ON_ARRIVAL','description':'Pièces QA','content':'Deux boîtes'})
        parcel=Parcel.objects.filter(company=c,sender_name=f'EXPEDITEUR J{day} {origin}').first()
    if parcel and parcel.status=='REGISTERED':sender.request('ship parcel',reverse('courier:ship')+f'?trip={trip.pk}',{'parcels':[str(parcel.pk)]})
    for bag in Baggage.objects.filter(trip=trip,status='REGISTERED'):seller.trans('load baggage','bk-bagages-transition',bag,'load')
    # Tickets are boarded by the ticket agent before departure.
    for ticket in Ticket.objects.filter(trip=trip,status='PAID'):seller.trans('board passenger','bk-billets-transition',ticket,'board')
    if trip.status=='SCHEDULED':
        dispatch.request('predeparture check and depart',reverse('trips:control')+f'?trip={trip.pk}',dict({'action':'start'},**{'item_'+k:v for k,v in TS.default_items(trip).items()}))
    trip.refresh_from_db()
    if trip.status=='STARTED':dispatch.trans('record arrival','bk-voyages-transition',trip,'arrive')
    if trip.status=='DEPARTED':dispatch.trans('record arrival','bk-voyages-transition',trip,'arrive')
    trip.refresh_from_db();check('trip arrived '+trip.code,trip.status=='ARRIVED',trip.status)
    if day==4:
        for bag in Baggage.objects.filter(trip=trip,status='ARRIVED'):
            receiver.request('destination clerk withdraws arriving baggage',reverse('courier:bag_withdraw',args=[bag.pk]),{'id_number':'QA-BAG-RECIPIENT'})
    if parcel:
        parcel.refresh_from_db()
        receiver.request('destination reception list',reverse('courier:receive'))
        if parcel.status=='SHIPPED' and trip.status=='ARRIVED':receiver.request('receive incoming parcel',reverse('courier:receive'),{'parcel':str(parcel.pk),'received':2,'lost':0,'damaged':0})
        parcel.refresh_from_db()
        if parcel.status=='RECEIVED':
            receiver.request('partial parcel handover',reverse('courier:deliver'),{'parcel':str(parcel.pk),'desk':str(Treasury.objects.get(company=c,code='P-'+destination).pk),'id_number':'QA-RECIPIENT','quantity':1,'name':parcel.recipient_name})
            receiver.request('complete parcel handover',reverse('courier:deliver'),{'parcel':str(parcel.pk),'desk':str(Treasury.objects.get(company=c,code='P-'+destination).pk),'id_number':'QA-RECIPIENT','quantity':1,'name':parcel.recipient_name})
        parcel.refresh_from_db();check('parcel delivered '+parcel.number,parcel.status=='DELIVERED',parcel.status)
if day>=3:
    for old in Parcel.objects.filter(company=c,status='RECEIVED'):
        receiver=actor('parcel.'+old.to_station.code.lower())
        desk=Treasury.objects.get(company=c,code='P-'+old.to_station.code)
        receiver.request('retry prior-day partial handover after configuration',reverse('courier:deliver'),{'parcel':str(old.pk),'desk':str(desk.pk),'id_number':'QA-RECIPIENT','quantity':1,'name':old.recipient_name})
        receiver.request('finish prior-day parcel handover',reverse('courier:deliver'),{'parcel':str(old.pk),'desk':str(desk.pk),'id_number':'QA-RECIPIENT','quantity':1,'name':old.recipient_name})

# Shop purchase invoice, daily POS sale and store movement, all through ordinary request handlers.
sales=actor('sales');buyer=actor('buyer');store=actor('store');finance=actor('finance');acc=actor('accountant')
if not Document.objects.filter(company=c,external_number=f'AM-SUP-J{day}').exists():
    buyer.request('create supplier invoice',reverse('biz-achat-facture-new'),{'partner':R['supplier'],'branch':str(Branch.objects.get(company=c,code='DLA').pk),'date':str(today),'external_number':f'AM-SUP-J{day}','warehouse':R['warehouse'],'vat_rate':'19.25','payment_mode':'TRANSFER','payment_days':30,'ref':['AM-FILTRE'],'lbl':['Filtre à huile'],'qty':['3'],'pu':['9000'],'rate':['0'],'src':['']})
if not PosSession.objects.filter(company=c,date=today).exists():
    sales.request('cash POS sale',reverse('business:pos_sale'),{'desk':R['shop'],'customer':R['customer'],'ref':['AM-FILTRE'],'qty':['2'],'mode':'CASH','received':40000})
    sales.request('close shop day',reverse('business:pos_close'),{'desk':R['shop']})
if day==3 and not StockMove.objects.filter(company=c,reason='AM-J3-DAMAGE').exists():store.request('withdraw damaged stock',reverse('business:stock_out'),{'item':'a:'+R['article'],'warehouse':R['warehouse'],'qty':'1','reason':'AM-J3-DAMAGE'})
# Employee requests leave; HR reviews and approves without giving the employee HR administration.
from apps.hr.models import LeaveRequest
if day in (2,6):
    employee=actor('employee')
    if not LeaveRequest.objects.filter(company=c,contract__person_id=employee.u.person_id).exists():employee.request('request personal leave',reverse('espace:my_leaves'),{'start_date':'2026-12-18','end_date':'2026-12-18','leave_type':'ANNUAL','comments':'Demande QA semaine Amour'})
    for leave in LeaveRequest.objects.filter(company=c,status='PENDING'):actor('hr').trans('approve employee leave','hr-conges-transition',leave,'approve')
# All counter cash is counted, handed over and independently settled after both branch journeys.
for session in CashSession.objects.filter(company=c,status='OPEN'):
    user=actors.get(session.cashier.username) or actor(session.cashier.username[3:]);amount=totals(session)['theoretical']
    values={};rest=int(amount)
    for code,value in [('B10000',10000),('B5000',5000),('B2000',2000),('B1000',1000),('B500',500),('P100',100),('P50',50),('P25',25)]:
        values['q_'+code]=rest//value;rest%=value
    user.request('count and hand over counter',reverse('treasury:till'),dict(values,op='close',transfer_to=R['main'],observation=f'Clôture J{day}'))
for session in CashSession.objects.filter(company=c,status='CLOSED'):actor('cashier').trans('independently settle cash session','bk-sessions-transition',session,'settle')
# December payroll is a monthly process prepared on Friday, approved/paid on Saturday.
from apps.payroll.models import Payslip,Payment
if day==5:
    actor('hr').request('simulate monthly payroll',reverse('payroll:salaries')+'?period=2026-12',{'op':'simulate','period':'2026-12'})
if day==6:
    actor('hr').request('recompute payroll after approved leave',reverse('payroll:salaries')+'?period=2026-12',{'op':'simulate','period':'2026-12'})
    actor('direction').request('approve monthly payroll',reverse('payroll:salaries')+'?period=2026-12',{'op':'validate','period':'2026-12'})
    if not Payment.objects.filter(company=c,source_type='payroll').exists():acc.request('generate payroll payment drafts',reverse('hr-paiements-generate'),{'period':'2026-12'})
    for pay in Payment.objects.filter(company=c,status='DRAFT'):finance.trans('pay approved payroll draft','hr-paiements-transition',pay,'validate')
if day>=6:
    for person in roster:
        a=actor(person['username'][3:]);a.request('view own payslip list',reverse('espace:my_payslips'))
        slip=Payslip.objects.filter(company=c,person_id=a.u.person_id,status__in=['VALIDATED','CLOSED']).first()
        if slip:a.request('open own payslip',reverse('espace:my_payslip',args=[slip.pk]))
# Least-privilege checks are deliberate requests that must be refused.
employee=actor('employee')
employee.request('employee cannot read payroll administration',reverse('payroll:salaries'),expected=(403,))
employee.request('employee cannot read user administration','/securite/utilisateurs/',expected=(403,))
buyer.request('buyer cannot release payroll funds',reverse('hr-paiements-list'),expected=(403,))
# A known other-company object must be invisible to a valid Amour user.
foreign=Ticket.objects.exclude(company=c).first()
if foreign:actor('ticket.dla').request('other company ticket is isolated',reverse('ticketing:print',args=[foreign.pk]),expected=(404,))
summary={'day':day,'date':str(today),'events':len(events),'passed':sum(x['status']=='PASS' for x in events),'failed':[x for x in events if x['status']!='PASS']}
(ROOT/f'day-{day}.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)
