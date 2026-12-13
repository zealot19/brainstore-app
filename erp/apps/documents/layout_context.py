"""The public HTML-template contract: plain values, never querysets or model objects."""
from datetime import date, datetime
from decimal import Decimal
from django.db.models import Model
from django.utils import timezone
from markupsafe import Markup

TICKET = 'number passenger_name phone id_type id_number seat_number from_station to_station route fare_class trip_type amount paid_amount refunded_amount payment_mode payment_ref status expires_at sold_at'
BAGGAGE = 'number owner_name phone type count weight_kg volume_m3 declared_value description price payment_mode status'
PARCEL = 'number sender_name sender_phone sender_id_type sender_id_number recipient_name recipient_phone recipient_id_number type nature count weight weight_unit volume_m3 declared_value description content price payment_mode status received_count delivered_count home_delivery_address home_delivery_fee'
TRIP = 'number code route fare_class vehicle departs_at arrives_at seats_count seats_on_sale status retention_rate'
OPERATION = 'number kind type label amount treasury counter_treasury status created_at date reference group source'
SESSION = 'number title treasury cashier opened_at closed_at opening_float theoretical_balance counted_balance gap status scheduled_start scheduled_end total_tickets total_baggage total_parcels total_expenses total_receipts total_non_cash'
INVOICE = 'number external_number direction kind date partner status currency net_ht vat_rate vat_amount transport_fee total_ttc paid_amount rest due_date comment delivery_name delivery_address delivery_phone'
LINE = 'position label article packaging qty unit_price line_discount_rate line_total'
PERSON = 'full_name matricule cnps_no phone1 phone2 email birth_date birth_place sex address'
PAYSLIP = 'period person position category seniority_years paid_days gross employee_deductions employer_charges cnps_base taxable_base employer_cost net pay_mode status'
PAYLINE = 'code label base rate_label employee_amount employer_amount'
PAYMENT = 'reference payment_date amount comments period status pay_mode beneficiary_label person partner treasury_account'
ENTRY = 'number journal_number date journal label detail source_ref total_debit total_credit status'
ENTRYLINE = 'account label debit credit reference'
MISSION = 'order_no start_date end_date fees transport_mode place reason comments status pay_mode'
CERTIFICATE = 'full_name school field start_date end_date status'
CONTRACT = 'number person position branch start_date end_date base_salary status'
PARTNER = 'code label phone email address tax_id trade_register retention_rate'

# root: (Django context key, exact read-only attribute names)
CONTRACTS = {
 'ticket': {'ticket':('t',TICKET)},
 'baggage_label':{'baggage':('b',BAGGAGE)}, 'baggage_ticket':{'baggage':('b',BAGGAGE)},
 'parcel_receipt':{'parcel':('p',PARCEL)}, 'parcel_label':{'parcel':('p',PARCEL)},
 'trip_manifest':{'trip':('t',TRIP)}, 'trip_ledger':{'trip':('t',TRIP)}, 'parcel_manifest':{'trip':('t',TRIP)},
 'cash_journal':{'session':('s',SESSION)}, 'expense':{'operation':('op',OPERATION)}, 'receipt':{'operation':('op',OPERATION)},
 'business_document':{'invoice':('d',INVOICE)}, 'business_ticket':{'invoice':('d',INVOICE)},
 'accounting_entry':{'entry':('e',ENTRY)},
 'payslip':{'payslip':('ps',PAYSLIP)}, 'payroll_payment':{'payment':('p',PAYMENT)},
 'hr_mission':{'mission':('m',MISSION)}, 'hr_certificate':{'certificate':('o',CERTIFICATE)},
 'hr_settlement':{'contract':('c',CONTRACT)}, 'partner_statement':{'partner':('p',PARTNER)},
 'ticket_history':{'customer':('c','name phone id_type id_number points')},
 'report':{}, 'annual_report':{}, 'business_report':{}, 'accounting_report':{}, 'payroll_report':{},
}
COLLECTIONS = {
 'trip_manifest':{'passengers':('pax',TICKET)}, 'parcel_manifest':{'parcels':('parcels',PARCEL)},
 'cash_journal':{'payments':('payments','amount mode source at reference'), 'operations':('ops',OPERATION)},
 'business_document':{'lines':('lines',LINE)}, 'business_ticket':{'lines':('lines',LINE)},
 'accounting_entry':{'lines':('lines',ENTRYLINE)},
 'payslip':{'gains':('gains',PAYLINE),'deductions':('deds',PAYLINE)},
 'payroll_payment':{'slips':('slips',PAYSLIP)},
 'partner_statement':{'trips':('rows',TRIP)}, 'ticket_history':{'tickets':('rows',TICKET)},
}


def scalar(value):
    if value is None: return ''
    if isinstance(value,datetime):
        return timezone.localtime(value).strftime('%d/%m/%Y %H:%M') if timezone.is_aware(value) else value.strftime('%d/%m/%Y %H:%M')
    if isinstance(value,date): return value.strftime('%d/%m/%Y')
    if isinstance(value,(str,int,float,bool,Decimal)): return value
    # Model __str__ is called here under the caller's already-authorized scope, not by Jinja.
    if isinstance(value,Model): return str(value)
    return ''


def fields(obj,names):
    result={}
    for name in names.split():
        value=obj.get(name) if isinstance(obj,dict) else getattr(obj,name,None) if obj is not None else None
        result[name]=scalar(value)
        display=getattr(obj,'get_'+name+'_display',None) if isinstance(obj,Model) else None
        if display: result[name+'_label']=scalar(display())
    return result


def sample_fields(names):
    values={name:'Exemple '+name.replace('_',' ') for name in names.split()}
    values.update({k:v for k,v in {'number':'DOC-EXEMPLE-001','passenger_name':'CLIENT EXEMPLE','seat_number':1,
        'amount':6000,'price':1000,'total_ttc':12000,'paid_amount':6000,'count':2,'qty':2,'unit_price':6000,
        'line_total':12000,'net':150000,'status':'PAID','gross':180000,'debit':10000,'credit':0}.items() if k in values})
    return values


def public_tree(value,depth=0):
    if depth>12:return ''
    if isinstance(value,dict):return {str(k):public_tree(v,depth+1) for k,v in value.items() if not str(k).startswith('_')}
    if isinstance(value,(list,tuple)):return [public_tree(v,depth+1) for v in value]
    return scalar(value)


def report_data(context,sample=False):
    if sample:
        return {'title':'Rapport exemple','columns':[{'key':'label','label':'Libellé','kind':'text'},{'key':'amount','label':'Montant','kind':'money'}],
                'rows':[{'label':'Ligne exemple','amount':6000}], 'total':6000, 'tables':[], 'groups':[], 'meta':[]}
    data=context.get('data') or {}
    if not isinstance(data,dict): data={}
    cols=context.get('cols') or data.get('cols') or data.get('columns') or []
    rows=context.get('rows') or data.get('rows') or []
    # Annual summaries and reports without declared columns retain explicit scalar dictionary keys.
    if not cols and isinstance(rows,(list,tuple)) and rows and isinstance(rows[0],dict):
        cols=[(k,k.replace('_',' ').capitalize(),'text') for k,v in rows[0].items() if not isinstance(v,Model)]
    columns=[]
    for i,c in enumerate(cols):
        if isinstance(c,dict): columns.append({'key':str(c.get('key',i)),'label':str(c.get('label','')),'kind':str(c.get('kind','text'))})
        elif isinstance(c,(list,tuple)): columns.append({'key':str(c[0]),'label':str(c[1]) if len(c)>1 else str(c[0]),'kind':str(c[2]) if len(c)>2 else 'text'})
        else: columns.append({'key':str(i),'label':str(c),'kind':'text'})
    clean=[]
    for row in rows:
        clean.append({c['key']:scalar(row.get(c['key'])) if isinstance(row,dict) else scalar(row[i]) if isinstance(row,(list,tuple)) and i<len(row) else '' for i,c in enumerate(columns)})
    return {'title':scalar(context.get('title') or data.get('title') or 'Rapport'), 'columns':columns,'rows':clean,
            'subtitle':scalar(data.get('subtitle') or ''), 'year':scalar(context.get('year')),
            'tables':public_tree(data.get('tables',[])), 'groups':public_tree(data.get('groups',[])),
            'meta':public_tree(data.get('meta',[])), 'total':public_tree(context.get('total') if context.get('total') is not None else data.get('total',[]))}


def context_for(code,context,sample=False):
    result={}
    for root,(key,names) in CONTRACTS[code].items():
        result[root]=sample_fields(names) if sample else fields(context.get(key),names)
    for root,(key,names) in COLLECTIONS.get(code,{}).items():
        values=context.get(key) or []
        result[root]=[sample_fields(names)] if sample else [fields(v[0] if isinstance(v,tuple) else v,names) for v in values]
    if code in ('ticket','baggage_label','baggage_ticket','parcel_receipt','parcel_label'):
        from apps.ui.templatetags.ui import qr
        root=next(iter(CONTRACTS[code]))
        result[root]['qr']=Markup(str(qr(result[root].get('number') or 'EXEMPLE')))
        obj=context.get(CONTRACTS[code][root][0])
        result['trip']=sample_fields(TRIP) if sample else fields(getattr(obj,'trip',None),TRIP)
    if code in ('report','annual_report','business_report','accounting_report','payroll_report'):
        result['report']=report_data(context,sample)
    if code in ('payslip','hr_mission','hr_settlement'):
        obj=context.get('ps') or context.get('c') or getattr(context.get('m'),'contract',None)
        result['employee']=sample_fields(PERSON) if sample else fields(getattr(obj,'person',None),PERSON)
    if code=='trip_ledger':
        ledger=context.get('L') or {}
        result['ledger']={k:scalar(ledger.get(k)) for k in ('gross','tickets','baggage','parcels','other','commission','fees','partner_net','rate','result','own_fleet')}
    if code=='business_receipt':
        obj=context.get('s')
        result['allocations']=[fields(v,'document amount') for v in obj.allocations.all()] if obj is not None and hasattr(obj,'allocations') else []
    if code=='article_sheet' and not sample and not context.get('show_cost'):
        result['article'].pop('purchase_price',None)
        for row in result.get('lots',[]):row.pop('unit_cost',None)
    if code=='user_rights':result['rights']=[{'module':scalar(v[0]),'function':scalar(v[1]),'privileges':[scalar(x) for x in v[2]]} for v in context.get('rows',[])]
    if code=='hr_settlement':result['settlement']=public_tree(context.get('fs') or {})
    if code=='cash_journal':
        current=context.get('t') or {}
        if isinstance(current,dict):
            for source,target in [('tickets','total_tickets'),('baggage','total_baggage'),('parcels','total_parcels'),('expenses','total_expenses'),('receipts','total_receipts'),('non_cash','total_non_cash'),('theoretical','theoretical_balance')]:
                if source in current:result['session'][target]=scalar(current[source])
        result['count_lines']=[{'label':scalar(v[0]),'quantity':scalar(v[1]),'amount':scalar(v[2])} for v in context.get('lines',[]) if len(v)>=3]
    if code=='partner_statement':
        result['statement']={'balance':scalar(context.get('balance')),'vehicles':scalar(context.get('n_vehicles')),'totals':public_tree(context.get('tot') or {})}
        if not sample:
            result['trips']=[dict(fields(v[0],TRIP),ledger=public_tree({k:x for k,x in v[1].items() if k!='ops'})) for v in context.get('rows',[])]
    return result


def property_groups(code):
    groups=[]
    for root,(_,names) in CONTRACTS[code].items():
        props=[{'name':root+'.'+n,'label':n.replace('_',' '),'expression':'{{ '+root+'.'+n+' }}'} for n in names.split()]
        if code in ('ticket','baggage_label','baggage_ticket','parcel_receipt','parcel_label'):props.append({'name':root+'.qr','label':'QR code (SVG)','expression':'{{ '+root+'.qr }}'})
        groups.append({'title':root,'properties':props})
    for root,(_,names) in COLLECTIONS.get(code,{}).items():
        groups.append({'title':root+' (liste)','properties':[{'name':root,'label':'Boucle sur '+root,'expression':'{% for item in '+root+' %}\n'+''.join('{{ item.'+n+' }} ' for n in names.split())+'\n{% endfor %}'}]})
    if code in ('report','annual_report','business_report','accounting_report','payroll_report'):
        groups.append({'title':'report','properties':[{'name':'report.title','label':'Titre','expression':'{{ report.title }}'},
            {'name':'report.rows','label':'Tableau du rapport','expression':REPORT_TABLE},
            {'name':'report.tables','label':'Tableaux et sous-totaux','expression':'{% for table in report.tables %}{{ table.title }}{% endfor %}'},
            {'name':'report.groups','label':'Groupes de lignes','expression':'{% for group in report.groups %}{{ group.label }}{% endfor %}'},
            {'name':'report.total','label':'Totaux','expression':'{{ report.total }}'}]})
    # Related trip/employee/ledger values are documented from the same contract used by the renderer.
    extras={}
    if code in ('ticket','baggage_label','baggage_ticket','parcel_receipt','parcel_label'):extras['trip']=TRIP
    if code in ('payslip','hr_mission','hr_settlement'):extras['employee']=PERSON
    if code=='trip_ledger':extras['ledger']='gross tickets baggage parcels other commission fees partner_net rate result own_fleet'
    for root,names in extras.items():groups.append({'title':root,'properties':[{'name':root+'.'+n,'label':n.replace('_',' '),'expression':'{{ '+root+'.'+n+' }}'} for n in names.split()]})
    snippets={
        'cash_journal':[('count_lines','Comptage','{% for line in count_lines %}{{ line.label }} : {{ line.quantity }} / {{ line.amount|money }}{% endfor %}')],
        'business_receipt':[('allocations','Affectations','{% for allocation in allocations %}{{ allocation.document }} : {{ allocation.amount|money }}{% endfor %}')],
        'hr_settlement':[('settlement.lines','Éléments du solde','{% for label, detail, amount in settlement.lines %}{{ label }} {{ detail }} {{ amount|money }}{% endfor %}'),('settlement.total','Total du solde','{{ settlement.total|money }}'),('settlement.seniority','Ancienneté','{{ settlement.seniority }}')],
        'partner_statement':[('statement.balance','Solde','{{ statement.balance|money }}'),('statement.vehicles','Nombre de véhicules','{{ statement.vehicles }}'),('statement.totals','Totaux','{% for key, value in statement.totals.items() %}{{ key }} : {{ value|money }}{% endfor %}'),('trips.ledger','Voyages et recettes','{% for trip in trips %}{{ trip.number }} {{ trip.ledger.gross|money }} {{ trip.ledger.partner_net|money }}{% endfor %}')],
        'user_rights':[('rights','Droits par fonction','{% for right in rights %}{{ right.module }} / {{ right.function }} : {% for privilege in right.privileges %}{{ privilege }} {% endfor %}{% endfor %}')],
    }
    if code in snippets:groups.append({'title':'Détails du document','properties':[{'name':name,'label':label,'expression':expression} for name,label,expression in snippets[code]]})
    return groups


REPORT_TABLE='''{% if report.tables %}
{% for table in report.tables %}<h3>{{ table.title }}</h3><table><thead><tr>{% for col in table.columns %}<th>{{ col }}</th>{% endfor %}</tr></thead><tbody>
{% for row in table.rows %}<tr>{% if row.gh is defined %}<th colspan="{{ table.columns|length }}">{{ row.gh }}</th>{% elif row.st is defined %}{% for cell in row.st %}<td><b>{{ cell }}</b></td>{% endfor %}{% else %}{% for cell in row %}<td>{{ cell }}</td>{% endfor %}{% endif %}</tr>{% endfor %}</tbody></table>{% endfor %}
{% else %}<table><thead><tr>{% for col in report.columns %}<th>{{ col.label }}</th>{% endfor %}</tr></thead><tbody>
{% if report.groups %}{% for group in report.groups %}<tr><th colspan="{{ report.columns|length }}">{{ group.label }}</th></tr>{% for row in group.rows %}<tr>{% for cell in row.cells %}<td>{{ cell }}</td>{% endfor %}</tr>{% endfor %}{% if group.subtotal %}<tr>{% for cell in group.subtotal %}<td><b>{{ cell }}</b></td>{% endfor %}</tr>{% endif %}{% endfor %}
{% else %}{% for row in report.rows %}<tr>{% for col in report.columns %}<td>{% if col.kind == 'money' %}{{ row[col.key]|money }}{% else %}{{ row[col.key] }}{% endif %}</td>{% endfor %}</tr>{% endfor %}{% endif %}
</tbody>{% if report.total %}<tfoot><tr>{% if report.total is mapping %}{% for col in report.columns %}<td>{{ report.total.get(col.key, '') }}</td>{% endfor %}{% elif report.total is iterable %}{% for cell in report.total %}<td>{{ cell }}</td>{% endfor %}{% else %}<td>{{ report.total|money }}</td>{% endif %}</tr></tfoot>{% endif %}</table>{% endif %}'''

# Separate commercial document types share a property contract, not an enforced layout.
for _kind in ('request','quote','order','delivery','return','invoice','credit_note','contract','temp_invoice'):
    CONTRACTS['business_'+_kind]=CONTRACTS['business_document']
    COLLECTIONS['business_'+_kind]=COLLECTIONS['business_document']

CONTRACTS['business_receipt']={'settlement':('s','number date partner amount mode treasury status direction kind reference cancel_reason')}
CONTRACTS['article_sheet']={'article':('a','ref name kind family unit sale_price purchase_price min_price max_price alert_qty promotion')}
COLLECTIONS['article_sheet']={'lots':('lots','warehouse location deposit_date expiry_date qty_on_hand unit_cost'),'ranges':('ranges','min_qty max_qty kind price rate')}
CONTRACTS['user_rights']={'user':('u','username full_name job_title is_superuser')}
