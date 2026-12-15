"""Read-only inspection followed by an explicit, audited POST recovery."""
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render
from django.views.decorators.http import require_GET, require_POST
from apps.core.errors import BusinessError
from apps.core.services import recycle_bin as bin


@require_GET
def index(request):
    resources = bin.available(request)
    key = request.GET.get('type', '')
    selected = bin.resource(request, key) if key else None
    page = None
    if selected:
        qs = bin.deleted_queryset(request, key)
        query = request.GET.get('q', '').strip()[:120]
        if query and selected.search:
            search = Q()
            for field in selected.search:
                search |= Q(**{field+'__icontains': query})
            qs = qs.filter(search)
        page = Paginator(qs.order_by('-updated_at', 'pk'), 25).get_page(request.GET.get('page'))
    return render(request, 'core/recycle_bin.html', {'resources': resources, 'selected': selected, 'page': page})


def preview_context(request, key, pk):
    item = bin.resource(request, key)
    obj = bin.find(request, key, pk)
    return {'item': item, 'record': obj, 'blocked': bin.blocker(request, key, obj), 'revision': bin.revision(obj)}


@require_GET
def preview(request, key, pk):
    return render(request, 'core/recycle_preview.html', preview_context(request, key, pk))


@require_POST
def restore(request, key, pk):
    try:
        bin.restore(request, key, pk, reason=request.POST.get('reason', ''), expected_version=request.POST.get('_version', ''))
    except BusinessError as exc:
        data = preview_context(request, key, pk)
        data.update(error=exc.message, reason=request.POST.get('reason', '')[:500])
        return render(request, 'core/recycle_preview.html', data, status=400)
    messages.success(request, 'Fiche restaurée', extra_tags='check')
    from django.urls import reverse
    return redirect(reverse('core:recycle_bin')+'?type='+key)
