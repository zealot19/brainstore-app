"""Canonical printable HTML and appearance configuration, independent of physical printers."""
import base64
from html.parser import HTMLParser
from pathlib import Path
from django.conf import settings
from django.core.exceptions import PermissionDenied
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from django.utils import timezone
from django.utils.html import escape
from apps.documents.models import PrintSettings

PRINT_DOCUMENTS = {
    'ticket': 'Billet voyageur', 'parcel_receipt': 'Reçu de colis',
    'parcel_label': 'Étiquette de colis', 'parcel_manifest': 'Bordereau / Manifeste colis',
    'baggage_ticket': 'Ticket de bagage', 'baggage_label': 'Étiquette de bagage',
    'trip_manifest': 'Bordereau voyages', 'trip_ledger': 'Bilan voyage',
    'cash_journal': 'Journal de caisse', 'report': 'Rapport',
    'expense': 'Bon de dépense', 'receipt': 'Reçu de recette',
}
DEFAULT_PAPER = {
    'ticket': {'width': 203, 'height': 82.55},
    'parcel_label': {'width': 80, 'height': 0},
    'baggage_label': {'width': 80, 'height': 0},
    'baggage_ticket': {'width': 80, 'height': 0},
}


def print_settings(company):
    return PrintSettings.objects.get_or_create(company=company)[0]


def image_data(field):
    if not field:
        return ''
    try:
        with field.open('rb') as stream:
            raw = stream.read(2 * 1024 * 1024 + 1)
        if len(raw) > 2 * 1024 * 1024:
            return ''
        mime = 'image/png' if raw.startswith(b'\x89PNG') else 'image/jpeg' if raw.startswith(b'\xff\xd8') else ''
        return f'data:{mime};base64,' + base64.b64encode(raw).decode() if mime else ''
    except OSError:
        return ''


class PaperParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.depth = 0
        self.parts = []
        self.found = False

    def handle_starttag(self, tag, attrs):
        if self.depth:
            self.parts.append(self.get_starttag_text())
            if tag not in ('img', 'br', 'hr', 'input', 'meta', 'link', 'col', 'source', 'wbr'):
                self.depth += 1
        elif not self.found and 'paper' in dict(attrs).get('class', '').split():
            self.depth, self.found = 1, True

    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1
            if self.depth:
                self.parts.append(f'</{tag}>')

    def handle_startendtag(self, tag, attrs):
        if self.depth:
            self.parts.append(self.get_starttag_text())

    def handle_data(self, data):
        if self.depth:
            self.parts.append(data)

    def handle_entityref(self, name):
        if self.depth:
            self.parts.append(f'&{name};')

    def handle_charref(self, name):
        if self.depth:
            self.parts.append(f'&#{name};')


def paper_content(html):
    parser = PaperParser()
    parser.feed(html)
    if not parser.found:
        raise ValueError('Document sans zone imprimable')
    return ''.join(parser.parts)


def print_config(company):
    obj = print_settings(company)
    paper = {code: dict(DEFAULT_PAPER.get(code, {'width': 210, 'height': 297})) for code in PRINT_DOCUMENTS}
    # Older form submissions stored numeric strings; normalize before template truth tests.
    paper.update({code: {axis: float(value) for axis, value in dimensions.items()}
                  for code, dimensions in obj.paper_sizes.items()})
    paper['ticket'] = {'width': float(obj.ticket_width_mm), 'height': float(obj.ticket_height_mm)}
    return {'paper': paper, 'name': obj.display_name or company.settings.legal_name or company.settings.name,
            'slogan': obj.slogan, 'address': obj.address or company.settings.address, 'phone': obj.phone or company.settings.phone,
            'email':obj.email or company.settings.email,'niu':obj.niu or company.settings.niu,'rccm':obj.rccm or company.settings.rccm,
            'footer': obj.footer_text, 'generated': obj.show_generated_at,
            'page_numbers': obj.show_page_numbers, 'logo': image_data(obj.logo or company.settings.logo),
            'watermark': image_data(obj.watermark) if obj.show_watermark else '',
            'ink': obj.ink_color, 'accent': obj.accent_color, 'band': obj.band_color,
            'trip_signatures': obj.trip_signatures, 'courier_signatures': obj.courier_signatures}


def wrap_document(company, code, content):
    config = print_config(company)
    paper = config['paper'].get(code, {'width':210,'height':297})
    css = (Path(settings.BASE_DIR)/'apps/ui/static/ui/app.css').read_text(encoding='utf-8')
    return render_to_string('documents/print_document.html', {
        'content': content, 'config': config, 'paper': paper, 'code': code,
        'css': css, 'generated_at': timezone.localtime(),
        'signatures': config['trip_signatures'] if code in ('trip_manifest','trip_ledger') else
                      config['courier_signatures'] if code.startswith(('parcel_', 'baggage_')) else [],
    })


def printable_document(request, code, pk):
    """Return only authorized document HTML. Never accept an arbitrary server URL or file path."""
    from apps.transport.scope import scope, arrival_scope, trip_scope
    from apps.transport.services import settings_for
    from apps.ticketing.models import Ticket
    from apps.courier.models import Baggage, Parcel
    if code == 'ticket':
        if not (request.user.has_priv('BOOKING.billets.reprint') or request.user.has_priv('BOOKING.vente.sell')):
            raise PermissionDenied
        obj = get_object_or_404(scope(Ticket.objects.filter(company=request.company), request), pk=pk)
        payment = obj.payments.select_related('session').order_by('at').first()
        html = render_to_string('ticketing/ticket_print.html', {'t':obj,'settings':request.company.settings,
                'bk':settings_for(request.company), 'session':payment.session if payment else None,
                'appearance':print_settings(request.company)}, request=request)
    elif code in ('baggage_label','baggage_ticket'):
        if not request.user.has_priv('BOOKING.bagages.read'):
            raise PermissionDenied
        obj = get_object_or_404(scope(Baggage.objects.filter(company=request.company), request), pk=pk)
        html = render_to_string('courier/bag_label.html', {'b':obj,'settings':request.company.settings,'courier_layout':code}, request=request)
    elif code in ('parcel_receipt','parcel_label'):
        if not request.user.has_priv('BOOKING.colis.read'):
            raise PermissionDenied
        obj = get_object_or_404(arrival_scope(Parcel.objects.filter(company=request.company), request), pk=pk)
        template = 'documents/parcel_label.html' if code == 'parcel_label' else 'courier/parcel_receipt.html'
        html = render_to_string(template, {'p':obj,'settings':request.company.settings}, request=request)
    elif code in ('trip_manifest','trip_ledger','parcel_manifest'):
        from apps.trips.models import Trip
        from apps.trips import services as trips
        privilege={'trip_manifest':'BOOKING.voyages.manifest','trip_ledger':'BOOKING.voyages.ledger',
                   'parcel_manifest':'BOOKING.colis.read'}[code]
        if not request.user.has_priv(privilege):
            raise PermissionDenied
        obj=get_object_or_404(trip_scope(Trip.objects.filter(company=request.company),request),pk=pk)
        if code=='trip_manifest':
            template='trips/manifest.html'
            ctx={'t':obj,'pax':trips.live_tickets(obj).order_by('seat_number').select_related('to_station')}
        elif code=='trip_ledger':
            template='trips/ledger.html';ctx={'t':obj,'L':trips.ledger(obj),'sold':trips.sold_count(obj)}
        else:
            template='documents/parcel_manifest.html'
            ctx={'t':obj,'parcels':Parcel.objects.filter(company=request.company,trip=obj).exclude(status='CANCELLED').select_related('to_station')}
        html=render_to_string(template,ctx,request=request)
    elif code=='cash_journal':
        from apps.treasury.models import CashSession,Payment,Operation,DENOMINATIONS,OTHER_VALUES
        from apps.treasury.services import totals
        if not request.user.has_priv('BOOKING.sessions.read'):
            raise PermissionDenied
        obj=get_object_or_404(scope(CashSession.objects.filter(company=request.company),request,'treasury__branch'),pk=pk)
        snapshot=obj.count_snapshot or ({k:[label,value] for k,label,value in DENOMINATIONS}|{k:[label,1] for k,label in OTHER_VALUES})
        lines=[(snapshot.get(k,[k,1])[0],q,q*snapshot.get(k,[k,1])[1]) for k,q in (obj.count_lines or {}).items()]
        html=render_to_string('treasury/journal.html',{'s':obj,'t':totals(obj) if obj.status=='OPEN' else None,
            'lines':lines,'payments':Payment.objects.filter(session=obj).select_related('ticket','baggage','parcel'),
            'ops':Operation.objects.filter(company=request.company,session=obj).select_related('type')},request=request)
    elif code in ('expense','receipt'):
        from apps.treasury.models import Operation
        if not request.user.has_priv('BOOKING.operations.read'):
            raise PermissionDenied
        obj=get_object_or_404(scope(Operation.objects.filter(company=request.company,
            kind='EXPENSE' if code=='expense' else 'RECEIPT'),request,'treasury__branch'),pk=pk)
        html=render_to_string('documents/operation_voucher.html',{'op':obj,'operation_layout':code},request=request)
    else:
        raise Http404
    from apps.documents.layouts import extract_custom_html,render_layout
    content=paper_content(html)
    custom=extract_custom_html(content)
    if custom is not None:return custom
    # Shared baggage/voucher previews use their default code; the canonical action can select another layout.
    if code in ('baggage_ticket','receipt'):
        custom=render_layout(request,code,{'b':obj,'op':obj},content)
        if custom is not None:return custom
    return wrap_document(request.company, code, content)
