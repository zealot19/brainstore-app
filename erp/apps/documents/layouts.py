"""Document HTML layouts shared by editor previews and actual printing."""
import base64
import hashlib
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from html import escape
from django.http import HttpResponse
from markupsafe import Markup
from apps.documents import services
from apps.documents.layout_context import CONTRACTS, COLLECTIONS, context_for, property_groups, REPORT_TABLE


@dataclass(frozen=True)
class Layout:
    key: str
    label: str
    module: str
    width: float = 210
    height: float = 297

    @property
    def doc_type(self): return 'HTML_'+self.key.upper()


_DEFINITIONS=[
 ('ticket','Billet voyageur','BOOKING',203,82.55),
 ('baggage_label','Étiquette de bagage','BOOKING',80,0),('baggage_ticket','Ticket de bagage','BOOKING',80,0),
 ('parcel_receipt','Reçu de colis','BOOKING',210,297),('parcel_label','Étiquette de colis','BOOKING',80,0),
 ('trip_manifest','Manifeste voyageurs','BOOKING',210,297),('trip_ledger','Bilan voyage','BOOKING',210,297),
 ('parcel_manifest','Manifeste colis','BOOKING',210,297),('cash_journal','Journal de caisse','BOOKING',210,297),
 ('expense','Bon de dépense','BOOKING',210,297),('receipt','Reçu de recette','BOOKING',210,297),
 ('report','Rapports transport','BOOKING',210,297),('annual_report','Activité annuelle','BOOKING',210,297),
 ('partner_statement','Relevé partenaire transport','BOOKING',210,297),('ticket_history','Historique voyageur','BOOKING',210,297),
 ('business_document','Documents commerciaux','BUSINESS',210,297),('business_ticket','Ticket de vente','BUSINESS',80,0),
 ('business_report','Rapports commerciaux','BUSINESS',210,297),
 ('accounting_entry','Écriture comptable','ACCOUNTING',210,297),('accounting_report','États comptables','ACCOUNTING',210,297),
 ('payslip','Bulletin de paie','HRPAYROLL',210,297),('payroll_payment','Pièce de paiement RH','HRPAYROLL',210,297),
 ('payroll_report','Rapports RH et paie','HRPAYROLL',210,297),('hr_mission','Ordre de mission','HRPAYROLL',210,297),
 ('hr_certificate','Attestation de stage','HRPAYROLL',210,297),('hr_settlement','Solde de tout compte','HRPAYROLL',210,297),
]
for _kind,_label in [('request','Demande de prix'),('quote','Devis'),('order','Commande'),('delivery','Bon de livraison'),('return','Bon de retour'),('invoice','Facture'),('credit_note','Avoir'),('contract','Contrat commercial'),('temp_invoice','Facture temporaire')]:
    _DEFINITIONS.append(('business_'+_kind,_label,'BUSINESS',210,297))
_DEFINITIONS.extend([('business_receipt','Reçu de règlement commercial','BUSINESS',210,297),('article_sheet','Fiche article','BUSINESS',210,297),('user_rights','Droits effectifs utilisateur','ADMIN',210,297)])
LAYOUTS={row[0]:Layout(*row) for row in _DEFINITIONS}
BY_TYPE={s.doc_type:s for s in LAYOUTS.values()}

# Fixed, hash-authorized browser behavior. Source HTML never gets script permission.
PRINT_SCRIPT="""(function(){const b=document.querySelector('[data-layout-width]'),p=document.querySelector('.html-document');if(b&&p&&b.dataset.layoutAuto==='1'){const w=Number(b.dataset.layoutWidth),m=Number(b.dataset.layoutMargin)||0,s=document.createElement('style');document.head.appendChild(s);function size(){s.textContent='@page{size:'+w+'mm '+Math.min(1000,Math.max(20,Math.ceil(p.getBoundingClientRect().height*25.4/96+2*m)))+'mm;margin:'+m+'mm}';}window.addEventListener('beforeprint',size);Promise.all([document.fonts?document.fonts.ready:Promise.resolve(),...Array.from(document.images).map(i=>i.complete?Promise.resolve():new Promise(r=>{i.onload=r;i.onerror=r;}))]).then(size);}const button=document.getElementById('html-document-print');if(button)button.addEventListener('click',()=>window.print());})();"""


def dimensions(tpl,spec):
    params=tpl.params_dict
    def number(key,default,minimum):
        try: value=Decimal(str(params.get(key,default)))
        except (InvalidOperation,TypeError,ValueError): return float(default)
        return float(value) if value.is_finite() and minimum<=value<=1000 else float(default)
    width=number('largeur_mm',spec.width,1);height=number('hauteur_mm',spec.height,0);margin=number('marges',4,0)
    if params.get('orientation') in ('paysage','landscape') and height and height>width:width,height=height,width
    return width,height,min(margin,min(width,height or 1000)/4)


def page_html(content,tpl,spec,toolbar=False):
    width,height,margin=dimensions(tpl,spec)
    digest=base64.b64encode(hashlib.sha256(PRINT_SCRIPT.encode()).digest()).decode()
    policy="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; script-src 'sha256-"+digest+"'; base-uri 'none'; form-action 'none'; object-src 'none'; frame-src 'none'"
    # All application layout rules precede user CSS, so the user controls their document.
    css=f'@page{{size:{width}mm {height or 297}mm;margin:{margin}mm}}html,body{{margin:0;background:#fff;color:#111}}body{{font:12px Arial,sans-serif}}.html-document{{width:{max(1,width-2*margin)}mm;box-sizing:border-box}}img,svg{{max-width:100%}}@media screen{{.html-document{{margin:{margin}mm}}}}@media print{{.document-toolbar{{display:none!important}}}}'
    button='<div class="document-toolbar"><button type="button" id="html-document-print">Imprimer / PDF</button></div>' if toolbar else ''
    return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="'+escape(policy,quote=True)+'"><title>'+escape(tpl.label)+'</title><style>'+css+'</style></head><body data-layout-width="'+str(width)+'" data-layout-margin="'+str(margin)+'" data-layout-auto="'+('0' if height else '1')+'">'+button+'<main class="html-document">'+content+'</main><script>'+PRINT_SCRIPT+'</script></body></html>'


def template_for(request,code,fallback=True):
    spec=LAYOUTS[code]
    tpl=services.resolve(request.company,spec.doc_type,getattr(request,'branch',None),request.user,module_code=spec.module)
    commercial=code.startswith('business_') and code not in ('business_document','business_ticket','business_report','business_receipt')
    if tpl is None and fallback and commercial:return template_for(request,'business_document',fallback=False)
    return tpl


def render_layout(request,code,context,default_content='',*,template=None,source=None,sample=False,toolbar=False):
    spec=LAYOUTS[code]
    tpl=template if template is not None else template_for(request,code)
    if tpl is None:return None
    generic=code.startswith('business_') and tpl.doc_type==LAYOUTS['business_document'].doc_type
    if tpl.company_id!=request.company.pk or tpl.module_code!=spec.module or (tpl.doc_type!=spec.doc_type and not generic):
        from django.core.exceptions import PermissionDenied
        raise PermissionDenied
    ctx=services.company_context(request.company,getattr(request,'branch',None),request.user)
    ctx.update(context_for(code,context,sample))
    ctx['contenu']=Markup(default_content)
    ctx['document']={'type':code,'label':spec.label}
    content=services.compose(tpl,ctx,preview=sample,source=source)
    return page_html(content,tpl,spec,toolbar)


def configured_response(request,code,context):
    html=render_layout(request,code,context,toolbar=True)
    return HttpResponse(html) if html is not None else None


def preview_fragment(html,label):
    encoded=base64.b64encode(html.encode()).decode()
    return '<div class="html-layout-preview" data-html-source="'+encoded+'"><iframe sandbox="allow-scripts" referrerpolicy="no-referrer" title="'+escape(label,quote=True)+'" srcdoc="'+escape(html,quote=True)+'"></iframe></div>'


def extract_custom_html(fragment):
    from html.parser import HTMLParser
    class Marker(HTMLParser):
        html=None
        def handle_starttag(self,tag,attrs):
            data=dict(attrs).get('data-html-source')
            if data and self.html is None:
                try:self.html=base64.b64decode(data,validate=True).decode('utf-8')
                except (ValueError,UnicodeError):pass
    marker=Marker();marker.feed(fragment)
    return marker.html


def starter_html(code):
    spec=LAYOUTS[code]
    out=['<style>\nbody { font-family: Arial, sans-serif; font-size: 12px; }\nh1 { font-size: 22px; }\n.fields { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }\n.field strong { display: block; font-size: 10px; color: #555; }\ntable { width: 100%; border-collapse: collapse; margin-top: 16px; }\nth, td { padding: 6px; border-bottom: 1px solid #ddd; text-align: left; }\n</style>',
         '<!-- HTML/CSS libre. Supprimez, déplacez ou formatez les propriétés ci-dessous. -->',
         '<h1>{{ entreprise.nom }}</h1>', '<h2>'+escape(spec.label)+'</h2>', '<div class="fields">']
    for root,(_,names) in CONTRACTS[code].items():
        for name in names.split():out.append('<div class="field"><strong>'+escape(name.replace('_',' ').capitalize())+'</strong>{{ '+root+'.'+name+' }}</div>')
    out.append('</div>')
    if code in ('ticket','baggage_label','baggage_ticket','parcel_receipt','parcel_label'):
        root=next(iter(CONTRACTS[code]));out.append('<div>{{ '+root+'.qr }}</div>')
    for root,(_,names) in COLLECTIONS.get(code,{}).items():
        out.append('<h3>'+root+'</h3><table><thead><tr>'+''.join('<th>'+n.replace('_',' ')+'</th>' for n in names.split())+'</tr></thead><tbody>')
        out.append('{% for item in '+root+' %}<tr>'+''.join('<td>{{ item.'+n+' }}</td>' for n in names.split())+'</tr>{% endfor %}</tbody></table>')
    if 'report' in code:out.extend(['<h3>{{ report.title }}</h3>',REPORT_TABLE])
    out.append('<p>{{ date }} {{ heure }}</p>')
    return '\n'.join(out)


def layout_for_type(doc_type):return BY_TYPE.get(doc_type)


def business_layout(document):
    code='business_'+str(getattr(document,'kind','')).lower()
    return code if code in LAYOUTS else 'business_document'


def extract_body(html):
    # Generated shell has exactly one body; source HTML is sanitized before insertion.
    import re
    match=re.search(r'<body[^>]*>(.*)</body>',html,re.S)
    body=match.group(1) if match else html
    body=re.sub(r'<script>.*?</script>','',body,flags=re.S)
    styles=''.join(re.findall(r'<style>.*?</style>',html.split('</head>',1)[0],re.S))
    return styles+'<style>.paper{padding:0!important;box-shadow:none!important}</style>'+body
