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


def _ids(user):
    return list(user.branches.values_list("pk", flat=True))


def destination_scope(qs, request, station="to_station", origin="branch"):
    """Arrival work (receive, hand over, withdraw) belongs to the destination branch.

    A destination station without a branch falls back to the origin rules so
    unassigned networks keep working.
    """
    user = request.user
    if all_branches(user):
        return qs
    ids = _ids(user)
    from django.db.models import Q
    unassigned = Q(**{f"{station}__branch__isnull": True}) & (Q(**{f"{origin}__in": ids}) | Q(**{f"{origin}__isnull": True}))
    return qs.filter(Q(**{f"{station}__branch__in": ids}) | unassigned)


def baggage_scope(qs, request):
    """Baggage is visible from its origin branch and from its destination branch."""
    user = request.user
    if all_branches(user):
        return qs
    ids = _ids(user)
    from django.db.models import Q
    return qs.filter(Q(branch__in=ids) | Q(branch__isnull=True) | Q(ticket__to_station__branch__in=ids)
                     | Q(ticket__isnull=True, trip__route__to_station__branch__in=ids))


def baggage_withdrawal_scope(qs, request):
    user = request.user
    if all_branches(user):
        return qs
    ids = _ids(user)
    from django.db.models import Q
    destination = Q(ticket__to_station__branch__in=ids) | Q(ticket__isnull=True, trip__route__to_station__branch__in=ids)
    unassigned = (Q(ticket__to_station__branch__isnull=True, ticket__isnull=False)
                  | Q(ticket__isnull=True, trip__route__to_station__branch__isnull=True))
    return qs.filter(destination | (unassigned & (Q(branch__in=ids) | Q(branch__isnull=True))))


def ticket_scope(qs, request):
    """Tickets of the user's branches, plus open-return legs leaving from them."""
    user = request.user
    if all_branches(user):
        return qs
    ids = _ids(user)
    from django.db.models import Q
    return qs.filter(Q(branch__in=ids) | Q(branch__isnull=True) | Q(is_return_leg=True, from_station__branch__in=ids))


def trip_scope(qs, request):
    """Trips of the user's branches, plus trips leaving from one of their stations (planned by another
    branch's dispatcher, e.g. head office)."""
    user = request.user
    if all_branches(user):
        return qs
    ids = _ids(user)
    from django.db.models import Q
    return qs.filter(Q(branch__in=ids) | Q(branch__isnull=True) | Q(route__from_station__branch__in=ids))
