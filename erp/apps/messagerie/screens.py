"""Client de messagerie › Serveurs, Comptes e-mail."""
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.urls import path, reverse

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.messagerie.forms import AccountForm, ServerForm
from apps.messagerie.models import MailAccount, MailServer
from apps.messagerie.services import servers
from apps.ui.crud import Action, Col, CrudScreen, Transition, done, fail


class ServerScreen(CrudScreen):
    id, menu, title, base, function = "mail-serveurs", "mail", "Serveurs", "messagerie/serveurs", "messagerie"
    model, form_class = MailServer, ServerForm
    status_styles = {"OK": "solid", "UNTESTED": "out", "ERROR": "dash"}
    steps = [("Réception", ["name", "in_protocol", "in_host", "in_port", "in_certificate"]),
             ("Envoi", ["out_kind", "out_host", "out_port", "out_secure"])]
    search_fields = ["name", "in_host", "out_host"]
    columns = [Col("name", "Désignation", sort="name"),
               Col("in", "Réception", value=lambda o: f"{o.in_protocol} · {o.in_host}:{o.in_port}"),
               Col("out", "Envoi", value=lambda o: f"{o.get_out_kind_display()}" + (f" · {o.out_host}:{o.out_port}" if o.out_kind == "SMTP" else "")),
               Col("status", "Statut", "status")]
    row_actions = [Action("test", "Tester la connexion", "bolt", "post",
                          lambda s, o: reverse("mail-serveurs-test", args=[o.pk]), priv=".test")]

    def label(self, o):
        return o.name

    def can_delete(self, o):
        n = o.accounts.count()
        return (False, f"{n} compte(s) rattaché(s)") if n else (True, "")

    def initial(self, request, source=None):
        if source is not None:
            return super().initial(request, source)
        return {"in_protocol": "IMAP", "in_port": 993, "out_kind": "SMTP", "out_port": 465, "in_certificate": "VALID"}

    def perform_save(self, request, form, is_new):
        s = form.save(commit=False)
        if is_new:
            s.company = request.company
        if not is_new and form.changed_data:
            s.status = MailServer.UNTESTED
        s.save()
        emit("ADMIN", "messagerie", "create" if is_new else "edit", obj=s, label=f"Serveur {s.name}")
        return s

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/tester/", login_required(self.test_view), name=f"{self.id}-test")]

    def test_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".test")
        s = self.get_object(request, pk)
        ok, result = servers.test_server(s)
        if not ok:
            return fail(request, result, self.url("list"))
        return done(request, self.url("list", flash=s.pk), result, "check")


def _toggle(active):
    def run(o, note, request):
        o.is_active = active
        o.save(update_fields=["is_active"])
        emit("ADMIN", "messagerie", "edit", obj=o, label=f"Compte {o.email} {'activé' if active else 'désactivé'}")
    return run


class AccountScreen(CrudScreen):
    id, menu, title, base, function = "mail-comptes", "mail", "Comptes e-mail", "messagerie/comptes", "messagerie"
    model, form_class = MailAccount, AccountForm
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    filter_field = "is_active"
    filter_values = [("True", "Actif"), ("False", "Inactif")]
    search_fields = ["email", "login", "user__last_name", "user__username"]
    columns = [Col("user", "Utilisateur", value=lambda o: o.user.full_name if o.user else "Compte système"),
               Col("email", "Compte", sort="email"), Col("server", "Serveur", value=lambda o: o.server.name),
               Col("status", "Statut", "status", value=lambda o: "Actif" if o.is_active else "Inactif")]
    row_actions = [Action("test", "Tester le compte", "bolt", "post",
                          lambda s, o: reverse("mail-comptes-test", args=[o.pk]), priv=".test")]
    transitions = [Transition("off", "Désactiver", "x", ["ACTIVE"], _toggle(False), ".edit"),
                   Transition("on", "Activer", "check", ["INACTIVE"], _toggle(True), ".edit")]

    def get_queryset(self, request):
        return MailAccount.objects.filter(company=request.company).select_related("user", "server").order_by("email")

    def status_label(self, o):
        return "Actif" if o.is_active else "Inactif"

    def label(self, o):
        return o.email

    def perform_save(self, request, form, is_new):
        a = form.save(commit=False)
        if is_new:
            a.company = request.company
        if MailAccount.objects.filter(company=request.company, email__iexact=a.email).exclude(pk=a.pk).exists():
            raise BusinessError("EMAIL_EXISTS", field="email")
        if not a.login:
            a.login = a.email
        if form.cleaned_data.get("password"):
            a.set_password(form.cleaned_data["password"])
        a.save()
        emit("ADMIN", "messagerie", "create" if is_new else "edit", obj=a, label=f"Compte e-mail {a.email}")
        return a

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/tester/", login_required(self.test_view), name=f"{self.id}-test")]

    def test_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".test")
        a = self.get_object(request, pk)
        ok, result = servers.test_account(a)
        if not ok:
            return fail(request, result, self.url("list"))
        return done(request, self.url("list", flash=a.pk), result, "check")


SCREENS = [ServerScreen(), AccountScreen()]
