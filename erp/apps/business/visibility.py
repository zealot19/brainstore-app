"""Permission guarded aged balances and bank evidence screens."""
import csv
from datetime import date

from django.core.exceptions import PermissionDenied
from django.http import Http404, HttpResponse
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.business import reconciliation as R
from apps.business.models import BankStatement, BankStatementLine, Document
from apps.business.reports import aged_balances
from apps.iam.decorators import require_priv
from apps.transport.scope import scope
from apps.ui.crud import uid


def visible_documents(request, direction):
    docs = scope(Document.objects.filter(company=request.company, partner__company=request.company), request)
    docs = scope(docs, request, 'partner__branch')
    function = 'clients' if direction == 'SALE' else 'fournisseurs'
    if not request.user.has_priv(f'BUSINESS.{function}.all_partners'):
        docs = docs.filter(Q(partner__managers__isnull=True) | Q(partner__managers=request.user)).distinct()
    return docs


@require_priv('BUSINESS.statistiques.read', 'BUSINESS.statistiques.partenaires')
def aged(request):
    error, rows = '', []
    selected = request.GET.get('au', timezone.localdate().isoformat())
    direction = 'PURCHASE' if request.GET.get('sens') == 'achat' else 'SALE'
    partner_priv = 'BUSINESS.fournisseurs.read' if direction == 'PURCHASE' else 'BUSINESS.clients.read'
    if not request.user.has_priv(partner_priv):
        raise PermissionDenied
    try:
        as_of = date.fromisoformat(selected)
        docs = visible_documents(request, direction)
        rows = aged_balances(request.company, direction, as_of, documents=docs)
    except ValueError:
        error = 'Date invalide'
    totals = [sum(row['buckets'][i] for row in rows) for i in range(5)]
    if request.GET.get('fmt') == 'csv':
        if not request.user.has_priv('BUSINESS.statistiques.export'):
            raise PermissionDenied
        response = HttpResponse(content_type='text/csv; charset=utf-8')
        response['Content-Disposition'] = 'attachment; filename="balance-agee.csv"'
        writer = csv.writer(response)
        writer.writerow(['Facture', 'Tiers', 'Échéance', 'Non échu', '1–30', '31–60', '61–90', '90+'])
        from apps.dataio.services import _csv_safe
        writer.writerows([[_csv_safe(r['document'].number), _csv_safe(r['document'].partner.name),
                           r['document'].due_date, *r['buckets']] for r in rows])
        return response
    return render(request, 'business/aged.html', {'rows': rows, 'totals': totals, 'selected': selected,
                  'direction': direction, 'error': error})


@require_priv('BUSINESS.banques.read', 'BUSINESS.banques.statement')
def reconciliation(request):
    available = R.banks(request.company, request.user)
    statements = BankStatement.objects.filter(company=request.company, treasury__in=available).select_related('treasury').order_by('-created_at')
    error, preview = '', None
    statement = None
    selected = request.GET.get('statement') or request.POST.get('statement')
    if selected:
        statement = get_object_or_404(statements, pk=uid(selected))
    if request.method == 'POST':
        if not request.user.has_priv('BUSINESS.banques.edit'):
            raise PermissionDenied
        try:
            action = request.POST.get('action')
            if action == 'preview':
                upload = request.FILES.get('file')
                if upload is None or upload.size > 1000000:
                    raise ValueError('Choisissez un fichier CSV de moins de 1 Mo')
                rows = R.parse_statement(upload.read().decode('utf-8-sig'))
                bank = get_object_or_404(available, pk=uid(request.POST.get('bank')))
                day = date.fromisoformat(request.POST.get('date', ''))
                opening = int(request.POST.get('opening', ''))
                if any(row['date'] > day for row in rows):
                    raise ValueError('Une ligne dépasse la date du relevé')
                preview = {'bank': str(bank.pk), 'date': day.isoformat(), 'opening': opening,
                           'rows': [dict(row, date=row['date'].isoformat()) for row in rows]}
                request.session['bank_preview'] = preview
            elif action == 'import':
                preview = request.session.get('bank_preview')
                if not preview:
                    raise ValueError('Prévisualisez le relevé avant de confirmer')
                bank = get_object_or_404(available, pk=uid(preview['bank']))
                statement = R.import_statement(request.company, request.user, bank, date.fromisoformat(preview['date']),
                                               preview['opening'], preview['rows'])
                del request.session['bank_preview']
                return redirect(reverse('business:reconciliation') + '?statement=' + str(statement.pk))
            elif action in ('match', 'unmatch') and statement:
                line = get_object_or_404(BankStatementLine, statement=statement, pk=uid(request.POST.get('line')))
                if action == 'unmatch':
                    R.unmatch_line(request.company, request.user, line)
                else:
                    movement = next((m for m in R.movements(statement) if m['key'] == request.POST.get('movement')), None)
                    if movement is None:
                        raise ValueError('Choisissez un mouvement libre')
                    R.match_line(request.company, request.user, line, **{movement['key'].split(':')[0]: movement['object']})
                return redirect(reverse('business:reconciliation') + '?statement=' + str(statement.pk))
            else:
                raise ValueError('Action invalide')
        except (ValueError, UnicodeDecodeError) as exc:
            error = str(exc)
    candidates = R.movements(statement) if statement else []
    lines = []
    if statement:
        for line in statement.lines.select_related('operation', 'payment', 'matched_by'):
            lines.append({'line': line, 'candidates': [m for m in candidates if m['amount'] == line.amount]})
    return render(request, 'business/reconciliation.html', {'banks': available, 'statements': statements,
                  'statement': statement, 'lines': lines, 'summary': R.summary(statement) if statement else {},
                  'preview': preview, 'error': error, 'today': timezone.localdate(),
                  'can_edit': request.user.has_priv('BUSINESS.banques.edit')})
