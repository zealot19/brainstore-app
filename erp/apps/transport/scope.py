"""Portée par agence : un utilisateur ne voit que les opérations de ses agences,
sauf super administrateur ou privilège « Toutes les agences »."""


def all_branches(user):
    return user.is_superuser or user.has_priv("BOOKING.portee.all_branches")


def scope(qs, request, field="branch"):
    user = request.user
    if all_branches(user):
        return qs
    ids = list(user.branches.values_list("pk", flat=True))
    from django.db.models import Q
    return qs.filter(Q(**{f"{field}__in": ids}) | Q(**{f"{field}__isnull": True}))
