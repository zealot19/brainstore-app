"""Resolve retained source references without granting access to their targets."""
from django.db.models import Q
from django.urls import reverse

from apps.accounting.models import Entry
from apps.business.models import Settlement
from apps.transport.scope import scope
from apps.treasury.models import Operation


def document_links(request, document):
    links = []
    settlements = Settlement.objects.filter(company=request.company).filter(
        Q(allocations__document=document) | Q(credit_note=document)).distinct()
    references = Q(source_ref__startswith=f'BIZ:document:{document.pk.hex[:12]}:') | Q(source_ref=f'BIZ:advance:{document.pk.hex[:12]}')
    op_ids = []
    if document.advance_operation_id:
        op_ids.append(document.advance_operation_id)
    for settlement in settlements:
        references |= Q(source_ref=f'BIZ:settlement:{settlement.pk.hex[:12]}')
        op_ids.extend(settlement.treasury_operations.values_list('pk', flat=True))
    if request.user.has_priv('BUSINESS.reglements.read'):
        for settlement in scope(settlements, request):
            links.append({'label': settlement.number or 'Règlement', 'url': reverse(
                f"biz-regl-{'vente' if settlement.direction == 'SALE' else 'achat'}-detail", args=[settlement.pk])})
    if request.user.has_priv('BOOKING.operations.read'):
        operations = scope(Operation.objects.filter(company=request.company, pk__in=op_ids), request, 'treasury__branch')
        for operation in operations:
            links.append({'label': operation.number or 'Trésorerie', 'url': reverse('bk-operations-detail', args=[operation.pk])})
    if request.user.has_priv('ACCOUNTING.ecritures.read'):
        for entry in scope(Entry.objects.filter(references, company=request.company), request):
            links.append({'label': entry.number or 'Écriture comptable', 'url': reverse('acc-operations-detail', args=[entry.pk])})
    return links
