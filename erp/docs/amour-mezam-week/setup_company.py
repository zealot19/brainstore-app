"""Prepare fictional references and staff, not daily transactions. Isolated QA only."""
import os,json,importlib,hashlib
from pathlib import Path
from datetime import date,timedelta,datetime
from decimal import Decimal
os.environ.setdefault('DJANGO_SETTINGS_MODULE','amour_settings')
import django
django.setup()
from django.conf import settings
from django.db import transaction
from django.utils import timezone
from apps.core.models import Company,CompanySettings,Branch,Currency,ExchangeRate
from apps.core.context import acting_as
from apps.iam.models import User,Profile
from apps.iam.services.users import save_user
from apps.iam.services.passwords import set_password
from apps.iam.services.privileges import compute_effective,grant_full,save_profile_tree
from apps.iam.services.role_templates import create_from_templates,TEMPLATES
from apps.plateforme.models import InstalledModule
from apps.plateforme.services.catalogue import sync_catalog
ROOT=Path(settings.SIM_ROOT);assert ROOT.name=='amour-mezam-week'
PWD=os.environ.get('AMOUR_TEST_PASSWORD','AmourWeek2026!')
c=Company.objects.get(code='AMOUR');admin=User.objects.get(company=c,username='am.admin')
assert not (ROOT/'roster.json').exists(),'Do not overwrite completed provisioning'
with transaction.atomic(),acting_as(admin,c):
    c.settings.lock_after_minutes=120;c.settings.save()
    for code,path in [('ADMIN','apps.plateforme.manifests'),('BOOKING','apps.transport'),('BUSINESS','apps.business'),('HRPAYROLL','apps.hr'),('ACCOUNTING','apps.accounting')]:
        if code=='ADMIN':
            from apps.plateforme import manifests
            man=manifests.get('ADMIN')
        else:man=importlib.import_module(path+'.manifest').MANIFEST
        sync_catalog(man)
        InstalledModule.objects.update_or_create(company=c,code=code,defaults={'name':man['name'],'semver':man['version'],'manifest':man,'status':'ACTIVE','is_system':code=='ADMIN','quota_max_mb':1000,'quota_alert_mb':900})
        if code!='ADMIN':importlib.import_module(path+'.seeds').seed_company(c)
    p=Profile.objects.create(company=c,name='ADMINISTRATEUR')
    save_profile_tree(p,grant_full(p,['ADMIN','BOOKING','BUSINESS','HRPAYROLL','ACCOUNTING']),admin);admin.profiles.set([p])
    create_from_templates(c,[x[0] for x in TEMPLATES],admin)
    ordinary=Profile.objects.create(company=c,name='EMPLOYE',description='Espace personnel uniquement')
    # Personal workspace is login-protected; no broad administrative/payroll access.
    dla=Branch.objects.create(company=c,code='DLA',name='Douala',city='Douala')
    bda=Branch.objects.create(company=c,code='BDA',name='Bamenda',city='Bamenda')
    admin.default_branch=dla;admin.preferred_module='ADMIN';admin.save();admin.branches.set([dla,bda])
    specs=[
      ('direction','NFOR','Grace','Directrice générale','DIRECTION','BUSINESS','ALL',900000),
      ('manager.dla','FOTSO','Marc',"Chef d’agence Douala","CHEF D'AGENCE",'BOOKING','DLA',450000),
      ('manager.bda','FON','Alice',"Chef d’agence Bamenda","CHEF D'AGENCE",'BOOKING','BDA',450000),
      ('ticket.dla','MBOG','Jean','Agent billetterie Douala','GUICHETIER','BOOKING','DLA',180000),
      ('ticket.bda','NCHU','Rose','Agent billetterie Bamenda','GUICHETIER','BOOKING','BDA',180000),
      ('cashier','TAMBE','Paul','Caissier central','CAISSIER CENTRAL','BOOKING','ALL',250000),
      ('dispatch','NJOY','Eric','Responsable exploitation','EXPLOITATION','BOOKING','ALL',350000),
      ('parcel.dla','ESSOMBA','Anne','Agent colis Douala','AGENT COLIS','BOOKING','DLA',180000),
      ('parcel.bda','AKUM','Peter','Agent colis Bamenda','AGENT COLIS','BOOKING','BDA',180000),
      ('sales','KAMGA','Lise','Commerciale boutique','COMMERCIAL','BUSINESS','DLA',230000),
      ('buyer','FOMBA','Daniel','Acheteur','ACHETEUR','BUSINESS','DLA',280000),
      ('store','MUSA','Ibrahim','Magasinier','MAGASINIER','BUSINESS','DLA',200000),
      ('hr','NGONO','Estelle','Responsable RH','RESPONSABLE RH','HRPAYROLL','ALL',500000),
      ('accountant','TCHOU','Alain','Comptable','COMPTABLE','ACCOUNTING','ALL',450000),
      ('finance','FONCHA','Mary','Responsable financière','RESPONSABLE FINANCIER','HRPAYROLL','ALL',600000),
      ('employee','NANA','Claire','Employée administrative','EMPLOYE','ADMIN','DLA',150000),
      ('driver.dla','MBARGA','Simon','Chauffeur Douala','EMPLOYE','ADMIN','DLA',220000),
      ('driver.bda','NDI','Samuel','Chauffeur Bamenda','EMPLOYE','ADMIN','BDA',220000),
    ]
    from apps.hr.models import Person,Contract,ContractType,Department,Position,SalaryCategory,Grade
    from apps.treasury.models import Treasury
    bank=Treasury.objects.create(company=c,branch=dla,kind='BANK',nature='MAIN',code='BANK',label='Banque Amour Mezam QA',gl_account='521',opening_balance=50000000)
    main=Treasury.objects.create(company=c,branch=dla,kind='CASH',nature='MAIN',code='CENTRAL',label='Caisse centrale QA',gl_account='571',is_main=True,opening_balance=1000000)
    shop=Treasury.objects.create(company=c,branch=dla,kind='CASH',code='SHOP',label='Boutique',gl_account='571')
    dept=Department.objects.create(company=c,code='OPS',name='Opérations Amour Mezam')
    cat=SalaryCategory.objects.filter(company=c).first();grade=Grade.objects.filter(company=c).first();ct=ContractType.objects.get(company=c,code='CDI')
    roster=[];users={'am.admin':admin}
    for i,(suffix,last,first,job,role,module,scope,salary) in enumerate([('admin','ADMIN','Amour','Administrateur informatique','ADMINISTRATEUR','ADMIN','ALL',400000)]+specs,1):
        branch=bda if scope=='BDA' else dla
        u=admin if suffix=='admin' else User(company=c,username='am.'+suffix,last_name=last,first_name=first,job_title=job,work_email=suffix+'@amour-mezam.example.invalid',default_branch=branch,preferred_module=module)
        if suffix!='admin':save_user(u,actor=admin,password=PWD,profiles=[Profile.objects.get(company=c,name=role)],branches=[dla,bda] if scope=='ALL' else [branch],is_new=True)
        pos=Position.objects.create(company=c,code='AM%02d'%i,label=job,department=dept,category=cat)
        person=Person.objects.create(company=c,matricule='AM%03d'%i,last_name=last,first_name=first,birth_date=date(1990,1,1),sex='F' if first in ['Grace','Alice','Rose','Anne','Lise','Estelle','Mary','Claire'] else 'M',cnps_no='QA%07d'%i,email=u.work_email)
        Contract.objects.create(company=c,person=person,contract_type=ct,grade=grade,hired_on=date(2025,1,1),start_date=date(2025,1,1),branch=branch,department=dept,position=pos,category=cat,base_salary=salary,pay_mode='TRANSFER',bank=bank)
        u.person_id=person.pk;u.save();users[u.username]=u
        roster.append({'username':u.username,'name':person.full_name,'job':job,'profile':role,'branch':branch.code,'branches':list(u.branches.values_list('code',flat=True)),'module':module,'person':str(person.pk),'superuser':u.is_superuser,'privileges':sorted(compute_effective(u))})
    bank.managers.set([users['am.finance'],users['am.accountant']]);main.managers.set([users['am.cashier'],users['am.finance']]);shop.managers.set([users['am.sales'],users['am.finance']])
    for code,user,branch in [('T-DLA','am.ticket.dla',dla),('T-BDA','am.ticket.bda',bda),('P-DLA','am.parcel.dla',dla),('P-BDA','am.parcel.bda',bda)]:
        t=Treasury.objects.create(company=c,branch=branch,code=code,label=code,nature='COUNTER');t.managers.set([users[user]])
    from apps.transport.models import Station,SeatMap,FareClass,Route,Fare,ParcelType
    from apps.transport.services import default_layout
    from apps.fleet.models import Partner as FleetPartner,Vehicle,CrewMember,VehicleDocument
    from apps.fleet.catalog_models import DocumentType
    st_d=Station.objects.create(company=c,branch=dla,code='DLA',label='Douala');st_b=Station.objects.create(company=c,branch=bda,code='BDA',label='Bamenda')
    sm=SeatMap(company=c,code='AM20',label='Bus 20 places',layout=default_layout(20));sm.normalize();sm.save();fc=FareClass.objects.get(company=c,code='CLASS')
    partner=FleetPartner.objects.create(company=c,branch=dla,code='AMOUR',label='Amour Mezam flotte propre',is_own_fleet=True)
    for n,(origin,destination,branch) in enumerate([(st_d,st_b,dla),(st_b,st_d,bda)],1):
        route=Route.objects.create(company=c,code=origin.code+'-'+destination.code,label=origin.label+' → '+destination.label,from_station=origin,to_station=destination,distance_km=360)
        Fare.objects.create(company=c,route=route,from_station=origin,to_station=destination,fare_class=fc,price=7000)
        bus=Vehicle.objects.create(company=c,plate='QA AM %03d'%n,name='Amour Mezam '+str(n),partner=partner,seat_map=sm)
        driver=CrewMember.objects.create(company=c,branch=branch,name='Simon MBARGA' if n==1 else 'Samuel NDI',role='DRIVER',licence_number='QA-AM-'+str(n))
        from apps.trips.models import Trip
        from apps.trips.services import save_trip
        for day in range(7):
            dep=datetime.fromisoformat('2026-12-14T08:00:00+00:00')+timedelta(days=day)
            t=Trip(company=c,route=route,fare_class=fc,seat_map=sm,vehicle=bus,departs_at=dep,arrives_at=dep+timedelta(hours=7),reservations_allowed=3,code='AM-D%d-%s'%(day+1,origin.code))
            save_trip(t,True,admin,crew=[driver],branch=branch)
        # Regulatory validity is a reference fixture, not a claim about real documents.
        for kind in ('REGISTRATION','INSURANCE','INSPECTION'):
            VehicleDocument.objects.create(company=c,vehicle=bus,kind=kind,number='QA-'+kind+'-'+str(n),issued_on=date(2026,1,1),expires_on=date(2027,12,31))
    ParcelType.objects.get_or_create(company=c,code='STD',defaults={'label':'Colis standard','applies_to':'ALL','min_price':500,'max_price':50000,'is_default':True})
    from apps.business.models import Partner,Article,Unit,Family,Warehouse
    from apps.business.stock import entry
    wh=Warehouse.objects.get(company=c,code='MAG1');wh.branch=dla;wh.save();unit=Unit.objects.get(company=c,code='p');fam=Family.objects.get(company=c,code='PIECES')
    customer=Partner.objects.create(company=c,branch=dla,role='CUSTOMER',code='AM-CLIENT',name='Client de démonstration Amour',registered=True,credit_limit=5000000,payment_days=30);customer.managers.set([users['am.sales'],users['am.finance']])
    supplier=Partner.objects.create(company=c,branch=dla,role='SUPPLIER',code='AM-FOURN',name='Fournisseur de démonstration Amour');supplier.managers.set([users['am.buyer'],users['am.finance']])
    article=Article.objects.create(company=c,ref='AM-FILTRE',name='Filtre à huile',unit=unit,family=fam,purchase_price=9000,sale_price=14500,min_price=12000)
    entry(c,article,wh,100,Decimal('9000'),'OPENING',user=admin)
    from apps.messagerie.models import MailAccount
    MailAccount.objects.filter(company=c).update(is_active=False)
    (ROOT/'roster.json').write_text(json.dumps(roster,ensure_ascii=False,indent=2))
    (ROOT/'references.json').write_text(json.dumps({'company':str(c.pk),'bank':str(bank.pk),'main':str(main.pk),'shop':str(shop.pk),'warehouse':str(wh.pk),'article':str(article.pk),'customer':str(customer.pk),'supplier':str(supplier.pk)},indent=2))
    hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ('apps','config') for p in Path(folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    (ROOT/'source-before.json').write_text(json.dumps(hashes))
print('Amour Mezam: 19 staff accounts and HR contracts, five modules, two branches, 14 planned trips, opening stock/funds prepared.')
