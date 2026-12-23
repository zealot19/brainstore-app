"""Configuration › Devises, Agences."""
from django.db.models import Count, Q

from apps.core.errors import BusinessError
from apps.core.forms import BranchForm, CurrencyForm
from apps.core.models import Branch, Currency
from apps.core.services import references
from apps.ui.crud import Col, CrudScreen, Transition


class CurrencyScreen(CrudScreen):
    id, menu, title, base, function = "conf-devises", "conf", "Devises", "configuration/devises", "devises"
    model, form_class = Currency, CurrencyForm
    status_field = None
    columns = [Col("name", "Nom", sort="name"), Col("code", "Symbole", "code", sort="code"),
               Col("rate", "Taux (XAF)", "rate", value=lambda o: o.rate), Col("is_local", "Devise locale", "bool")]
    search_fields = ["name", "code", "symbol"]

    def label(self, o):
        return o.name

    def can_delete(self, o):
        return (False, "Devise locale") if o.is_local else (True, "")

    def perform_save(self, request, form, is_new):
        cur = form.save(commit=False)
        if is_new:
            cur.company = request.company
        rate = 1 if form.cleaned_data.get("is_local") else form.cleaned_data.get("rate")
        references.save_currency(cur, rate, request.user, is_new, valid_from=form.cleaned_data.get("valid_from"))
        from apps.audit.services import emit
        emit("ADMIN", "devises", "create" if is_new else "edit", obj=cur, label=f"Devise {cur.code}",
             params={"taux": str(rate)})
        return cur

    def perform_delete(self, request, o):
        from apps.audit.services import emit
        references.delete_currency(o)
        emit("ADMIN", "devises", "delete", obj=o, label=f"Devise supprimée · {o.code}")

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        return render_to_string("core/_rates.html", {"rates": o.rates.all()[:12]})


def _close(o, note, request):
    orphans = references.close_branch(o, note)
    from apps.audit.services import emit
    emit("ADMIN", "agences", "close", obj=o, label=f"Agence fermée · {o.code}")
    if orphans:
        from django.contrib import messages
        messages.warning(request, "Seule agence de : " + ", ".join(u.username for u in orphans[:8]) +
                         (" …" if len(orphans) > 8 else ""), extra_tags="x")


def _open(o, note, request):
    references.open_branch(o, note)
    from apps.audit.services import emit
    emit("ADMIN", "agences", "open", obj=o, label=f"Agence rouverte · {o.code}")


class BranchScreen(CrudScreen):
    id, menu, title, base, function = "conf-agences", "conf", "Agences", "configuration/agences", "agences"
    model, form_class = Branch, BranchForm
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    columns = [Col("code", "Sigle", "code", sort="code"), Col("name", "Nom", sort="name"), Col("city", "Ville", sort="city"),
               Col("phone", "Téléphone"), Col("n_users", "Utilisateurs", "num", sort="n_users"),
               Col("status", "Statut", "status")]
    search_fields = ["code", "name", "city", "phone", "email"]
    transitions = [
        Transition("close", "Fermer l'agence", "x", ["ACTIVE"], _close, ".delete",
                   confirm="Les utilisateurs rattachés ne pourront plus y travailler."),
        Transition("open", "Rouvrir", "check", ["INACTIVE"], _open, ".delete"),
    ]

    def get_queryset(self, request):
        return Branch.objects.filter(company=request.company).annotate(
            n_users=Count("users", filter=Q(users__is_deleted=False), distinct=True)).order_by("code")

    def label(self, o):
        return o.name

    def can_delete(self, o):
        return False, "Non supprimable : fermez l'agence"

    def perform_save(self, request, form, is_new):
        b = form.save(commit=False)
        if is_new:
            b.company = request.company
        references.save_branch(b, is_new)
        from apps.audit.services import emit
        emit("ADMIN", "agences", "create" if is_new else "edit", obj=b, label=f"Agence {b.code}")
        return b


SCREENS = [CurrencyScreen(), BranchScreen()]
