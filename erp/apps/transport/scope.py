"""Portée par agence : un utilisateur ne voit que les opérations de ses agences,
sauf super administrateur ou privilège « Toutes les agences »."""


def all_branches(user):
    # Support authority exists only inside a freshly validated, audited visit.
    from apps.tenancy.support import support_for
    return bool(support_for(user)) or user.is_superuser or user.has_priv("BOOKING.portee.all_branches")


def scope(qs, request, field="branch"):
    user = request.user
    if all_branches(user):
        return qs
    ids = list(user.branches.values_list("pk", flat=True))
    from django.db.models import Q
    return qs.filter(Q(**{f"{field}__in": ids}) | Q(**{f"{field}__isnull": True}))


def arrival_scope(qs, request):
    """Colis à l'arrivée : visibles de l'agence d'origine et de celle de la gare de destination."""
    user = request.user
    if all_branches(user):
        return qs
    ids = list(user.branches.values_list("pk", flat=True))
    from django.db.models import Q
    return qs.filter(Q(branch__in=ids) | Q(branch__isnull=True) | Q(to_station__branch__in=ids))
