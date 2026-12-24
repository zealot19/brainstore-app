"""G-Accounting — écrans liste + feuille : exercices, plan comptable, journaux, modèles de saisie,
opérations (éditeur d'écriture) et transactions (imports)."""
import json
from datetime import date

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import Count, IntegerField, OuterRef, Q, Subquery, Sum, Value
from django.db.models.functions import Coalesce
from django.http import Http404
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone
from django.utils.http import urlencode

from apps.accounting import forms as F
from apps.accounting import imports as I
from apps.accounting import models as M
from apps.accounting import services as S
from apps.core.errors import BusinessError, msg
from apps.core.models import Attachment, Branch
from apps.ui.crud import Action, Col, CrudScreen, Transition, done, fail, is_fetch, uid


class AccScreen(CrudScreen):
    """Écran G-Accounting : privilèges ACCOUNTING.<fonction>.*, chaque écriture tracée."""
    module = "ACCOUNTING"
    code_field = None
    upper_fields = ()

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        for f in self.upper_fields:
            setattr(obj, f, (getattr(obj, f) or "").upper().strip())
        if is_new:
            obj.company = request.company
        if self.code_field:
            val = getattr(obj, self.code_field)
            if self.model.objects.filter(company=request.company, **{self.code_field: val}).exclude(pk=obj.pk).exists():
                raise BusinessError("CODE_EXISTS", field=self.code_field)
        self.before_save(request, obj, form, is_new)
        obj.save()
        form.save_m2m()
        self.after_save(request, obj, form, is_new)
        S.acc_emit(self.function, "create" if is_new else "edit", obj=obj,
                   label=f"{'Création' if is_new else 'Modification'} · {self.label(obj)}")
        return obj

    def before_save(self, request, obj, form, is_new):
        pass

    def after_save(self, request, obj, form, is_new):
        pass

    def perform_delete(self, request, obj):
        S.acc_emit(self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete()


def _run(fn):
    """Transition : (obj, note, request) → service(company, user, obj, note)."""
    return lambda o, note, rq: fn(rq.company, rq.user, o, note)


# ─── Exercices ──────────────────────────────────────────────────────────────
def _progress(y):
    if y.status != M.FiscalYear.OPEN:
        return "100 %"
    span = (y.end_date - y.start_date).days or 1
    p = min(1, max(0, (timezone.localdate() - y.start_date).days / span))
    return f"{round(p * 100)} %"


class FiscalYearScreen(AccScreen):
    id, menu, title, base, function = "acc-exercices", "acc-conf", "Exercices", "comptabilite/configurations/exercices", "exercices"
    model, form_class = M.FiscalYear, F.FiscalYearForm
    search_fields = ["year"]
    status_styles = {"OPEN": "solid", "CLOSED": "mute", "CANCELLED": "dash"}
    new_label = "Nouvel exercice"
    columns = [Col("year", "Exercice", "code", sort="year"), Col("start_date", "Début", "date", sort="start_date"),
               Col("end_date", "Fin", "date"), Col("tax_regime", "Régime", "chip"),
               Col("p", "Progression", value=_progress),
               Col("cur", "Courant", "bool", value=lambda o: getattr(o, "_is_current", False)),
               Col("result_amount", "Résultat", "money", value=lambda o: o.result_amount if o.result_amount is not None else None),
               Col("status", "Statut", "status")]
    transitions = [Transition("reopen", "Rouvrir", "unlock", ["CLOSED"], _run(S.reopen_year), priv=".reopen",
                              ask="Motif de la réouverture", bulk=False),
                   Transition("cancel", "Annuler l'exercice", "x", ["OPEN"], _run(S.cancel_year), priv=".cancel",
                              ask="Motif", bulk=False)]
    row_actions = [Action("close", "Clôturer l'exercice", "lock", "sheet", lambda s, o: reverse("acc-exercices-close", args=[o.pk]),
                          priv=".close", visible=lambda o, u: o.status == "OPEN"),
                   Action("current", "Définir comme exercice courant", "check", "post",
                          lambda s, o: reverse("acc-exercices-current", args=[o.pk]), priv=".set_current",
                          visible=lambda o, u: o.status == "OPEN" and not getattr(o, "_is_current", False))]

    def get_queryset(self, request):
        return M.FiscalYear.objects.filter(company=request.company).order_by("-year")

    def list_context(self, request):
        cur = S.settings_for(request.company).current_year_id
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            r["obj"]._is_current = r["obj"].pk == cur
        # recalcul des cellules « Courant » et du menu après marquage
        for r in ctx["rows"]:
            r["cells"] = [dict(c, v=c["col"].get(r["obj"])) for c in r["cells"]]
            r["menu"] = self.row_menu(request, r["obj"])
        return ctx

    def label(self, o):
        return f"Exercice {o.year}"

    def initial(self, request, source=None):
        if source is not None:
            return super().initial(request, source)
        from datetime import timedelta
        last = M.FiscalYear.objects.filter(company=request.company).exclude(status="CANCELLED").order_by("-end_date").first()
        if last is None:
            y = timezone.localdate().year
            return {"year": y, "start_date": date(y, 1, 1), "end_date": date(y, 12, 31), "tax_regime": "REAL"}
        start = last.end_date + timedelta(days=1)  # exercice suivant : 12 mois à la suite du dernier
        end = date(start.year + 1, start.month, 1) - timedelta(days=1)
        return {"year": last.year + 1, "start_date": start, "end_date": end, "tax_regime": last.tax_regime}

    def before_save(self, request, obj, form, is_new):
        S.check_year(request.company, obj)

    def after_save(self, request, obj, form, is_new):
        st = S.settings_for(request.company)
        if st.current_year_id is None and obj.status == "OPEN":
            st.current_year = obj
            st.save(update_fields=["current_year", "updated_at"])

    def can_delete(self, o):
        if o.status == "CLOSED":
            return False, "Exercice clôturé"
        if M.Entry.all_objects.filter(fiscal_year=o).exists():
            return False, "L'exercice contient des écritures"
        return True, ""

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/cloture/", login_required(self.close_view), name=f"{self.id}-close"),
                path(f"{self.base}/<uuid:pk>/courant/", login_required(self.current_view), name=f"{self.id}-current")]

    def current_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".set_current")
        y = self.get_object(request, pk)
        try:
            S.set_current_year(request.company, request.user, y)
        except BusinessError as e:
            return fail(request, e.message, self.url("list"))
        return done(request, self.url("list", flash=y.pk), f"Exercice courant : {y.year}")

    def close_view(self, request, pk):
        """Assistant de clôture : contrôles, résultat, conséquences, puis confirmation."""
        self.need(request, ".close")
        y = self.get_object(request, pk)
        if request.method == "POST":
            if y.status != "OPEN":
                return fail(request, msg("STATUS_INCOMPATIBLE"), self.url("list"))
            try:
                with transaction.atomic():
                    out = S.close_year(request.company, request.user, y, early_ok=request.POST.get("confirm_early") == "on")
            except BusinessError as e:
                return fail(request, e.message, self.url("list"))
            r = out["result"]
            return done(request, self.url("list", flash=y.pk),
                        f"Exercice {y.year} clôturé · résultat {'bénéficiaire' if r >= 0 else 'déficitaire'} de "
                        f"{S.money(abs(r))} XAF · {out['an']} à-nouveau(x) sur {out['next'].year}", "lock")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "accounting/close.html", {"y": y, "p": S.closing_preview(request.company, y),
                                                         "st": S.settings_for(request.company)})


# ─── Plan comptable ─────────────────────────────────────────────────────────
class AccountScreen(AccScreen):
    id, menu, title, base, function = "acc-plan", "acc-conf", "Plan comptable", "comptabilite/configurations/plan", "plan_comptable"
    model, form_class = M.Account, F.AccountForm
    search_fields = ["number", "label"]
    status_styles = {"OPEN": "solid", "CLOSED": "mute"}
    filter_field = "class_digit"
    filter_values = [("1", "1 Capitaux"), ("2", "2 Immob."), ("3", "3 Stocks"), ("4", "4 Tiers"), ("5", "5 Trésor."),
                     ("6", "6 Charges"), ("7", "7 Produits"), ("8", "8 HAO")]
    new_label = "Nouveau compte"
    columns = [Col("number", "Numéro", "code", sort="number"), Col("label", "Intitulé", "wrap", sort="label"),
               Col("lvl", "Niveau", value=lambda o: o.level_label),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "Toutes"),
               Col("d", "Débit", "money", value=lambda o: o.d), Col("c", "Crédit", "money", value=lambda o: o.c),
               Col("s", "Solde", value=lambda o: _ds(o.d - o.c + o.ob)), Col("status", "Statut", "status")]
    transitions = [Transition("lock", "Fermer le compte", "lock", ["OPEN"], lambda o, n, rq: _lock(rq, o, "CLOSED"), priv=".lock",
                              confirm="Plus aucune écriture ne pourra être imputée sur ce compte ni sur ses sous-comptes."),
                   Transition("unlock", "Ouvrir le compte", "unlock", ["CLOSED"], lambda o, n, rq: _lock(rq, o, "OPEN"),
                              priv=".lock")]
    row_actions = [Action("releve", "Relevé du compte", "doc", "link",
                          lambda s, o: reverse("accounting:report", args=["releve"]) + "?" + urlencode({"compte": o.number, "go": 1}),
                          priv="ACCOUNTING.etats_financiers.releve"),
                   Action("sub", "Créer un sous-compte", "plus", "sheet",
                          lambda s, o: s.url("new") + f"?parent={o.pk}", priv=".create",
                          disabled=lambda o: "compte mouvementé" if o.is_leaf and o.lines.exists() else "")]

    def get_queryset(self, request):
        year = S.current_year(request.company)
        base = M.EntryLine.objects.filter(entry__company=OuterRef("company"), entry__status="VALIDATED",
                                          entry__is_deleted=False, account__number__startswith=OuterRef("number"))
        if year:
            base = base.filter(entry__fiscal_year=year)
        sub = lambda f: Coalesce(Subquery(base.order_by().values("entry__company").annotate(s=Sum(f)).values("s")[:1],  # noqa: E731
                                          output_field=IntegerField()), Value(0))
        qs = M.Account.objects.filter(company=request.company).select_related("branch").annotate(d=sub("debit"), c=sub("credit"))
        fy = S.first_year(request.company)
        if year and fy and fy.pk == year.pk:
            ob = M.Account.objects.filter(company=OuterRef("company"), number__startswith=OuterRef("number")) \
                .order_by().values("company").annotate(s=Sum("opening_balance")).values("s")[:1]
            qs = qs.annotate(ob=Coalesce(Subquery(ob, output_field=IntegerField()), Value(0)))
        else:
            qs = qs.annotate(ob=Value(0, output_field=IntegerField()))
        return qs.order_by("number")

    def label(self, o):
        return f"{o.number} · {o.label}"

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            d["number"] = ""
            return d
        parent = M.Account.objects.filter(company=request.company, pk=uid(request.GET.get("parent"))).first()
        if parent:
            return {"number": parent.number, "label": f"{parent.label} — ", "branch": parent.branch_id}
        return {}

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        if is_new:
            obj.company = request.company
        S.check_account(request.company, obj, is_new)
        obj.save()
        S.rebuild_tree(request.company)
        S.acc_emit(self.function, "create" if is_new else "edit", obj=obj,
                   label=f"{'Création' if is_new else 'Modification'} · {obj.number} · {obj.label}")
        if form.cleaned_data.get("series"):
            self.need(request, ".series")
            obj.refresh_from_db()
            n = S.create_series(request.company, request.user, obj, form.cleaned_data["series_count"],
                                form.cleaned_data.get("series_start") or 1)
            obj._series = n
        return obj

    def saved_toast(self, obj, is_new):
        n = getattr(obj, "_series", None)
        return f"Compte {obj.number} enregistré" + (f" · {n} sous-compte(s) créés" if n is not None else "")

    def can_delete(self, o):
        if not o.is_leaf:
            return False, "Compte avec des sous-comptes"
        if o.lines.exists():
            return False, "Compte mouvementé"
        return True, ""

    def perform_delete(self, request, obj):
        super().perform_delete(request, obj)
        S.rebuild_tree(request.company)


def _ds(v):
    return f"{S.money(abs(v))} {'D' if v > 0 else 'C'}" if v else "0"


def _lock(request, o, status):
    o.status = status
    o.save(update_fields=["status", "updated_at"])
    S.acc_emit("plan_comptable", "lock" if status == "CLOSED" else "unlock", obj=o,
               label=f"{'Fermeture' if status == 'CLOSED' else 'Réouverture'} du compte {o.number}")


# ─── Journaux ───────────────────────────────────────────────────────────────
class JournalScreen(AccScreen):
    id, menu, title, base, function = "acc-journaux", "acc-conf", "Journaux comptables", "comptabilite/configurations/journaux", "journaux"
    model, form_class = M.Journal, F.JournalForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label", "allowed_accounts"]
    status_styles = {"OPEN": "solid", "CLOSED": "mute"}
    new_label = "Nouveau journal"
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "Toutes"),
               Col("posting_mode", "Imputation", "chip"), Col("allowed_accounts", "Comptes", value=lambda o: o.allowed_accounts or "Tous"),
               Col("n", "Écritures", "num", value=lambda o: o.n), Col("status", "Statut", "status")]
    transitions = [Transition("close", "Fermer", "lock", ["OPEN"], lambda o, n, rq: _jstatus(o, "CLOSED"), priv=".lock",
                              confirm="Plus aucune écriture ne pourra être saisie dans ce journal."),
                   Transition("open", "Ouvrir", "unlock", ["CLOSED"], lambda o, n, rq: _jstatus(o, "OPEN"), priv=".lock")]

    def get_queryset(self, request):
        return M.Journal.objects.filter(company=request.company).select_related("branch").annotate(
            n=Count("entries", filter=Q(entries__is_deleted=False))).order_by("code")

    def label(self, o):
        return o.code

    def after_save(self, request, obj, form, is_new):
        last = form.cleaned_data.get("last_number")
        y = S.current_year(request.company)
        if last is not None and y and last != S.journal_last_number(obj, y.year):
            S.set_journal_last_number(obj, y.year, last)

    def can_delete(self, o):
        if o.kind != M.Journal.GENERAL:
            return False, "Journal système"
        if M.Entry.all_objects.filter(journal=o).exists():
            return False, "Journal mouvementé : fermez-le"
        return True, ""


def _jstatus(o, status):
    if o.kind != M.Journal.GENERAL and status == "CLOSED":
        raise BusinessError("JOURNAL_SYSTEM")
    o.status = status
    o.save(update_fields=["status", "updated_at"])
    S.acc_emit("journaux", "lock" if status == "CLOSED" else "unlock", obj=o, label=f"Journal {o.code} {'fermé' if status == 'CLOSED' else 'ouvert'}")


# ─── Correspondances d'import ───────────────────────────────────────────────
class MappingScreen(AccScreen):
    id, menu, title, base, function = ("acc-correspondances", "acc-conf", "Correspondances d'import",
                                       "comptabilite/configurations/correspondances", "parametrage")
    model, form_class = M.ImportSource, F.MappingForm
    search_fields = ["source_code", "label", "account"]
    filter_field = "module"
    can_create = False
    can_duplicate = False
    columns = [Col("module", "Module", "chip"), Col("source_code", "Code source", "code", sort="source_code"),
               Col("label", "Libellé", "wrap"), Col("account", "Compte", "code", sort="account"),
               Col("ok", "Dans le plan", value=lambda o: "Oui" if S.resolve_account(o.company, o.account) else "Compte introuvable")]

    def get_queryset(self, request):
        I.seed_sources(request.company)  # sociétés créées en ligne : la table est initialisée à la première ouverture
        return M.ImportSource.objects.filter(company=request.company).order_by("module", "source_code")

    def label(self, o):
        return o.source_code

    def can_delete(self, o):
        return False, "Correspondance système"


# ─── Modèles de saisie ──────────────────────────────────────────────────────
class TemplateScreen(AccScreen):
    id, menu, title, base, function = "acc-modeles", "acc-conf", "Modèles de saisie", "comptabilite/configurations/modeles", "modeles"
    model, form_class = M.EntryTemplate, F.TemplateForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label", "group"]
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    new_label = "Nouveau modèle"
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"), Col("group", "Groupe", "chip"),
               Col("edit_mode", "Édition"), Col("n", "Lignes", "num", value=lambda o: o.n),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "Toutes"), Col("status", "Statut", "status")]
    transitions = [Transition("off", "Désactiver", "x", ["ACTIVE"], lambda o, n, rq: _tstatus(o, "INACTIVE")),
                   Transition("on", "Activer", "check", ["INACTIVE"], lambda o, n, rq: _tstatus(o, "ACTIVE"))]
    row_actions = [Action("lines", "Lignes du modèle (flux)", "list", "sheet", lambda s, o: reverse("acc-modeles-lines", args=[o.pk]),
                          priv=".read"),
                   Action("use", "Saisir avec ce modèle", "edit", "sheet",
                          lambda s, o: reverse("acc-operations-new") + f"?template={o.pk}", priv="ACCOUNTING.ecritures.create",
                          visible=lambda o, u: o.status == "ACTIVE")]

    def get_queryset(self, request):
        return M.EntryTemplate.objects.filter(company=request.company).select_related("branch").annotate(
            n=Count("lines", distinct=True)).order_by("group", "code")

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Modèle utilisé : désactivez-le") if M.Entry.all_objects.filter(template=o).exists() else (True, "")

    def saved_toast(self, obj, is_new):
        return f"Modèle {obj.code} créé · ajoutez ses lignes (menu ••• › Lignes du modèle)" if is_new else "Enregistré"

    def duplicate_initial(self, request, src):
        d = super().duplicate_initial(request, src)
        d["code"] = f"{src.code}2"[:10]
        return d

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/lignes/", login_required(self.lines_view), name=f"{self.id}-lines")]

    def lines_view(self, request, pk):
        self.need(request, ".read")
        o = self.get_object(request, pk)
        rows = list(o.lines.all())
        err = ""
        if request.method == "POST":
            self.need(request, ".lines")
            P = request.POST
            rows = [{"side": a, "required": b == "1", "allowed_accounts": c.replace(" ", ""), "label": d.strip(),
                     "default_amount": S.parse_amount(e) or None, "comment": f.strip()}
                    for a, b, c, d, e, f in zip(P.getlist("side"), P.getlist("required"), P.getlist("allowed"),
                                                P.getlist("label"), P.getlist("amount"), P.getlist("comment"))
                    if c.strip() or d.strip()]
            try:
                S.check_template_lines(request.company, rows)
            except BusinessError as e:
                err = e.message
            else:
                with transaction.atomic():
                    o.lines.all().delete()
                    M.EntryTemplateLine.objects.bulk_create([M.EntryTemplateLine(template=o, position=i, **r)
                                                             for i, r in enumerate(rows)])
                    S.acc_emit(self.function, "edit", obj=o, label=f"Lignes du modèle {o.code} modifiées ({len(rows)})")
                return done(request, self.url("list", flash=o.pk), f"Modèle enregistré · {len(rows)} ligne(s)", "list")
            rows = [M.EntryTemplateLine(**r) for r in rows]
        elif not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "accounting/template_lines.html", {"o": o, "rows": rows or [M.EntryTemplateLine()], "err": err,
                                                                  "sides": M.SIDES}, status=422 if err else 200)


def _tstatus(o, status):
    o.status = status
    o.save(update_fields=["status", "updated_at"])
    S.acc_emit("modeles", "edit", obj=o, label=f"Modèle {o.code} {'activé' if status == 'ACTIVE' else 'désactivé'}")


# ─── Opérations (écritures) ─────────────────────────────────────────────────
def _pieces(o):
    return getattr(o, "pj", 0) or ""


class EntryScreen(AccScreen):
    id, menu, title, base, function = "acc-operations", "acc-saisie", "Opérations", "comptabilite/saisie/operations", "ecritures"
    model, form_class = M.Entry, F.EntryHeaderForm
    search_fields = ["number", "label", "journal_number", "journal__code", "batch__number", "branch__code", "template__code",
                     "lines__account__number", "source_ref"]
    status_styles = {"DRAFT": "out", "VALIDATED": "solid"}
    new_label = "Nouvelle écriture"
    detail_template = "accounting/entry_detail.html"
    columns = [Col("number", "Numéro", "code", sort="number"), Col("date", "Date", "date", sort="date"),
               Col("journal", "Journal", "code", value=lambda o: o.journal.code), Col("label", "Libellé", "wrap"),
               Col("branch", "Agence", value=lambda o: o.branch.code),
               Col("template", "Modèle", value=lambda o: o.template.code if o.template_id else "—", optional=True),
               Col("batch", "Transaction", value=lambda o: o.batch.number if o.batch_id else "—", optional=True),
               Col("pj", "Pièces", "num", value=_pieces, optional=True),
               Col("total_debit", "Montant", "money", sort="total_debit"),
               Col("eq", "Équilibre", value=lambda o: "✓" if not o.gap else S.money(abs(o.gap))),
               Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["DRAFT"],
                              lambda o, n, rq: S.validate_entry(rq.company, rq.user, o), priv=".validate", primary=True),
]
    row_actions = [Action("reverse", "Contre-passer", "undo", "post", lambda s, o: reverse("acc-operations-reverse", args=[o.pk]),
                          priv=".reverse", confirm="Contre-passer l'écriture ?",
                          text="Une écriture inverse est créée en brouillon, datée du jour, dans le même journal.", ask="Motif de correction",
                          visible=lambda o, u: o.status == "VALIDATED" and not o.system_kind),
                   Action("correct", "Corriger", "edit", "post", lambda s,o: reverse("acc-operations-correct",args=[o.pk]),
                          priv=".edit",ask="Motif de correction",text="L'original est conservé. Une contre-passation et une écriture de remplacement seront préparées.",
                          visible=lambda o,u:o.status=="VALIDATED" and not o.system_kind and u.has_priv("ACCOUNTING.ecritures.reverse")),
                   Action("print", "Imprimer", "doc", "link", lambda s, o: reverse("acc-operations-print", args=[o.pk]))]

    def row_editable(self,obj):
        return obj.status=='DRAFT' and not obj.system_kind and not obj.reversal_of_id and bool(obj.fiscal_year and obj.fiscal_year.status=='OPEN')

    def get_queryset(self, request):
        pj = Attachment.objects.filter(object_type="accounting.entry", object_id=OuterRef("pk")).order_by().values(
            "object_id").annotate(n=Count("id")).values("n")[:1]
        from apps.transport.scope import scope
        qs = scope(M.Entry.objects.filter(company=request.company),request).select_related("journal", "branch", "template", "batch", "fiscal_year").annotate(
            pj=Coalesce(Subquery(pj, output_field=IntegerField()), Value(0)))
        if not getattr(request, "_acc_listing", False):  # fiche, édition, actions groupées : pas de filtre d'affichage
            return qs.order_by("-date", "-number")
        y = request.GET.get("annee")
        if y != "*":
            year = M.FiscalYear.objects.filter(company=request.company, year=y).first() if y else S.current_year(request.company)
            if year:
                qs = qs.filter(fiscal_year=year)
        if request.GET.get("journal"):
            qs = qs.filter(journal__code=request.GET["journal"])
        if request.GET.get("agence"):
            qs = qs.filter(branch__code=request.GET["agence"])
        return qs.order_by("-date", "-number")

    def list_selects(self, request):
        cur = S.current_year(request.company)
        years = [(str(y), str(y)) for y in M.FiscalYear.objects.filter(company=request.company).exclude(status="CANCELLED")
                 .order_by("-year").values_list("year", flat=True)]
        return [{"name": "annee", "label": "Exercice", "value": request.GET.get("annee") or (str(cur.year) if cur else ""),
                 "options": years + [("*", "Tous les exercices")], "blank": None},
                {"name": "journal", "label": "Journal", "value": request.GET.get("journal", ""), "blank": "Tous les journaux",
                 "options": [(j.code, f"{j.code} · {j.label}") for j in M.Journal.objects.filter(company=request.company)]},
                {"name": "agence", "label": "Agence", "value": request.GET.get("agence", ""), "blank": "Toutes les agences",
                 "options": [(b.code, f"{b.code} · {b.name}") for b in Branch.objects.filter(company=request.company)]}]

    def list_context(self, request):
        request._acc_listing = True
        ctx = super().list_context(request)
        request._acc_listing = False
        ctx["totals"] = {"Montant": sum(r["obj"].total_debit for r in ctx["rows"])}
        return ctx

    def label(self, o):
        return o.number

    def can_delete(self, o):
        return S.can_delete_entry(o)

    def perform_delete(self, request, obj):
        S.acc_emit(self.function, "delete", obj=obj, label=f"Suppression du brouillon {obj.number} · {obj.label}")
        obj.soft_delete()

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/corriger/", login_required(self.correct_view), name=f"{self.id}-correct"),
                path(f"{self.base}/<uuid:pk>/contre-passer/", login_required(self.reverse_view), name=f"{self.id}-reverse"),
                path(f"{self.base}/<uuid:pk>/imprimer/", login_required(self.print_view), name=f"{self.id}-print")]

    # ── éditeur d'écriture
    def _editor_ctx(self, request, entry, header, lines, errors=None, line_errors=None):
        st = S.settings_for(request.company)
        accounts = S.postable_accounts(request.company)
        tpl = header.get("template") or (entry.template if entry else None)
        journals = [j for j in M.Journal.objects.filter(company=request.company, kind=M.Journal.GENERAL).order_by("code")
                    if (j.status == "OPEN" and S.can_use_journal(request.user, j)) or (header.get("journal") and j.pk == header["journal"].pk)]
        templates = [t for t in M.EntryTemplate.objects.filter(company=request.company, status="ACTIVE").order_by("group", "code")
                     if S.can_use_template(request.user, t)]
        tlines = list(tpl.lines.all()) if tpl else []
        rows = []
        for i, l in enumerate(lines):
            tl = tlines[i] if i < len(tlines) else None
            rows.append(dict(l, i=i, err=(line_errors or {}).get(i, ""), allowed=tl.allowed_accounts if tl else "",
                             balance=bool(tl and tl.side.startswith("BALANCE")),
                             balance_side=tl.side if tl and tl.side.startswith("BALANCE") else ""))
        names = {a.number: a.label for a in accounts}
        for r in rows:
            if r["account"] and r["account"] not in names:
                a = M.Account.objects.filter(company=request.company, number=r["account"]).first()
                r["account_label"] = a.label if a else "Compte inconnu"
            else:
                r["account_label"] = names.get(r["account"], "")
        return {"screen": self, "entry": entry, "h": header, "rows": rows, "accounts": accounts,
                "names_json": names, "journals": journals, "templates": templates, "tpl": tpl,
                "controlled": bool(tpl and tpl.edit_mode == M.EntryTemplate.CONTROLLED),
                "branches": Branch.objects.filter(company=request.company).filter(pk__in=request.user.branches.values('pk')).order_by('code')
                    if not request.user.is_superuser and not request.user.has_priv('BOOKING.portee.all_branches') else Branch.objects.filter(company=request.company).order_by('code'),
                "errors": errors or [], "st": st, "is_new": entry is None,
                "action": self.url("edit", entry) if entry else self.url("new"),
                "reload_url": self.url("new"), "can_validate": self.has(request, ".validate")}

    def _blank_header(self, request):
        cur = S.current_year(request.company)
        today = timezone.localdate()
        d = today if not cur or cur.contains(today) else cur.end_date
        branch = getattr(request, "branch", None) or S._head_branch(request.company)
        od = M.Journal.objects.filter(company=request.company, code="OD").first()
        return {"date": d, "journal": od, "branch": branch, "template": None, "label": "", "detail": ""}

    def _read_post(self, request):
        P = request.POST
        c = request.company
        header = {"date": _parse_date(P.get("date")),
                  "journal": M.Journal.objects.filter(company=c, pk=uid(P.get("journal"))).first(),
                  "branch": Branch.objects.filter(company=c, pk=uid(P.get("branch"))).first(),
                  "template": M.EntryTemplate.objects.filter(company=c, pk=uid(P.get("template"))).first(),
                  "label": P.get("label", ""), "detail": P.get("detail", "")}
        lines = [{"account": (a or "").strip(), "label": (lb or "").strip(), "debit": S.parse_amount(d, signed=True),
                  "credit": S.parse_amount(cr, signed=True)}
                 for a, lb, d, cr in zip(P.getlist("acc"), P.getlist("lbl"), P.getlist("deb"), P.getlist("cre"))]
        return header, lines

    def _editor_save(self, request, entry):
        header, lines = self._read_post(request)
        validate = request.POST.get("_action") == "validate"
        if validate:
            self.need(request, ".validate")
        if entry is not None:
            header["template"] = entry.template
        try:
            with transaction.atomic():
                saved = S.save_entry(request.company, request.user, entry, header, lines, validate=validate)
        except S.EntryInvalid as e:
            keep = [l for l in lines if l["account"] or l["debit"] or l["credit"]] or lines
            while len(keep) < 2:
                keep.append({"account": "", "label": "", "debit": 0, "credit": 0})
            ctx = self._editor_ctx(request, entry, header, keep, e.errors or [e.message], e.line_errors)
            return render(request, "accounting/entry_editor.html", ctx, status=422)
        except BusinessError as e:
            ctx = self._editor_ctx(request, entry, header, lines, [e.message])
            return render(request, "accounting/entry_editor.html", ctx, status=422)
        toast = f"{'Validée' if saved.status == 'VALIDATED' else 'Brouillon enregistré'} · {saved.number}"
        if saved.status == "VALIDATED":
            toast += f" · pièce {saved.journal_number}"
        return done(request, self.url("list", flash=saved.pk), toast)

    def new_view(self, request):
        self.need(request, ".create")
        if request.method == "POST":
            return self._editor_save(request, None)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        header = self._blank_header(request)
        G = request.GET
        c = request.company
        if G.get("date"):
            header["date"] = _parse_date(G["date"]) or header["date"]
        for k, model in (("journal", M.Journal), ("branch", Branch)):
            if G.get(k):
                header[k] = model.objects.filter(company=c, pk=uid(G[k])).first() or header[k]
        header["label"], header["detail"] = G.get("label", ""), G.get("detail", "")
        lines = [{"account": "", "label": "", "debit": 0, "credit": 0} for _ in range(2)]
        src = M.Entry.objects.filter(company=c, pk=uid(G.get("source"))).first() if G.get("source") else None
        tpl = M.EntryTemplate.objects.filter(company=c, pk=uid(G.get("template")), status="ACTIVE").first() if G.get("template") else None
        if src is not None:  # dupliquer en brouillon
            header.update(journal=src.journal, branch=src.branch, template=src.template, label=src.label, detail=src.detail)
            lines = [{"account": l.account.number, "label": l.label, "debit": l.debit, "credit": l.credit} for l in src.lines.all()]
        elif tpl is not None and S.can_use_template(request.user, tpl):
            header["template"] = tpl
            if tpl.default_journal_id and not G.get("journal"):
                header["journal"] = tpl.default_journal
            if not header["label"]:
                header["label"] = tpl.label
            lines = [{"account": x["account"], "label": x["label"], "debit": x["debit"], "credit": x["credit"]}
                     for x in S.template_lines_for_entry(c, tpl)]
        return render(request, "accounting/entry_editor.html", self._editor_ctx(request, None, header, lines))

    def edit_view(self, request, pk):
        self.need(request, ".edit")
        obj = self.get_object(request, pk)
        st = S.settings_for(request.company)
        locked = obj.system_kind or obj.reversal_of_id or obj.status == "VALIDATED" or \
            (obj.fiscal_year and obj.fiscal_year.status != "OPEN")
        if request.method == "POST":
            if locked:
                return fail(request, msg("ENTRY_SYSTEM" if obj.system_kind else "ENTRY_VALIDATED"), self.url("list"))
            return self._editor_save(request, obj)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        if locked:  # écriture non modifiable : on montre la fiche, avec la raison
            ctx = self.detail_context(request, obj)
            ctx["notice"] = msg("ENTRY_SYSTEM" if obj.system_kind else "YEAR_CLOSED" if obj.fiscal_year.status != "OPEN"
                                else "ENTRY_VALIDATED")
            return render(request, self.detail_template, ctx)
        header = {"date": obj.date, "journal": obj.journal, "branch": obj.branch, "template": obj.template, "label": obj.label,
                  "detail": obj.detail}
        lines = [{"account": l.account.number, "label": l.label, "debit": l.debit, "credit": l.credit} for l in obj.lines.all()]
        return render(request, "accounting/entry_editor.html", self._editor_ctx(request, obj, header, lines))

    def detail_context(self, request, obj):
        ctx = super().detail_context(request, obj)
        st = S.settings_for(request.company)
        ctx["lines"] = obj.lines.select_related("account")
        ctx["st"] = st
        ctx["editable"] = not obj.system_kind and not obj.reversal_of_id and (obj.status == "DRAFT") and \
            obj.fiscal_year and obj.fiscal_year.status == "OPEN" and self.has(request, ".edit")
        ctx["can_reverse"] = obj.status == "VALIDATED" and not obj.system_kind and self.has(request, ".reverse") and \
            not M.Entry.objects.filter(reversal_of=obj).exists()
        ctx["reversal"] = M.Entry.objects.filter(reversal_of=obj).first()
        ctx["replacement"] = M.Entry.objects.filter(correction_of=obj).first()
        ctx["can_correct"] = obj.status=="VALIDATED" and not obj.system_kind and self.has(request,".edit") and self.has(request,".reverse")
        ctx["missing"] = S.validation_errors(request.company, obj, st) if obj.status == "DRAFT" else []
        ctx["can_attach"] = self.has(request, ".attach")
        return ctx

    def correct_view(self,request,pk):
        if request.method != 'POST':raise Http404
        self.need(request,'.edit');self.need(request,'.reverse')
        obj=self.get_object(request,pk)
        try:replacement=S.prepare_correction(request.company,request.user,obj,request.POST.get('note',''))
        except BusinessError as exc:return fail(request,exc.message,self.url('list'))
        return done(request,self.url('list',flash=replacement.pk)+'&'+urlencode({'open':self.url('edit',replacement)}))

    def reverse_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".reverse")
        obj = self.get_object(request, pk)
        try:
            with transaction.atomic():
                rev = S.reverse_entry(request.company, request.user, obj, reason=request.POST.get("note", ""))
        except BusinessError as e:
            return fail(request, e.message, self.url("list"))
        from django.contrib import messages
        messages.success(request, f"Contre-passation créée en brouillon · {rev.number}", extra_tags="undo")
        return done(request, self.url("list", flash=rev.pk) + "&" + urlencode({"open": self.url("detail", rev)}))

    def print_view(self, request, pk):
        self.need(request, ".read")
        obj = self.get_object(request, pk)
        return render(request, "accounting/entry_print.html", {"e": obj, "lines": obj.lines.select_related("account"),
                                                               "today": timezone.localdate()})


def _parse_date(v):
    try:
        return date.fromisoformat(v) if v else None
    except ValueError:
        return None


# ─── Transactions (imports) ─────────────────────────────────────────────────
class BatchScreen(AccScreen):
    id, menu, title, base, function = "acc-transactions", "acc-saisie", "Transactions", "comptabilite/saisie/transactions", "transactions"
    model, form_class = M.ImportBatch, F.BatchForm
    search_fields = ["number", "label", "kind", "journal__code"]
    status_styles = {"PENDING": "out", "VALIDATED": "solid", "PARTIAL": "dash"}
    filter_field = "module"
    can_create = False
    can_duplicate = False
    columns = [Col("number", "Numéro", "code", sort="number"), Col("label", "Libellé", "wrap"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "Toutes"),
               Col("journal", "Journal", "code", value=lambda o: o.journal.code), Col("n", "Opérations", "num", value=lambda o: o.n),
               Col("kind", "Type", value=lambda o: I.KIND_LABEL.get(o.kind, o.kind)), Col("module", "Module", "chip"),
               Col("m", "Montant", "money", value=lambda o: o.m), Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["PENDING", "PARTIAL"],
                              lambda o, n, rq: S.validate_batch(rq.company, rq.user, o), priv=".validate", primary=True,
                              confirm="Toutes les écritures équilibrées de la transaction sont validées."),
                   Transition("reverse", "Préparer les contre-passations", "undo", ["VALIDATED", "PARTIAL"],
                              lambda o,n,rq:S.reverse_batch(rq.company,rq.user,o,n),priv=".invalidate",ask="Motif de correction",bulk=False)]
    row_actions = [Action("ops", "Voir les opérations", "list", "link",
                          lambda s, o: reverse("acc-operations-list") + "?" + urlencode({"q": o.number, "annee": "*"}),
                          priv="ACCOUNTING.ecritures.read")]
    toolbar = [Action("import", "Importer", "down", "sheet", lambda s, o: reverse("acc-transactions-import"), priv=".import")]

    def get_queryset(self, request):
        live = Q(entries__is_deleted=False)
        return M.ImportBatch.objects.filter(company=request.company).select_related("journal", "branch").annotate(
            n=Count("entries", filter=live), m=Coalesce(Sum("entries__total_debit", filter=live), Value(0))).order_by("-created_at")

    def label(self, o):
        return o.number

    def can_delete(self, o):
        return S.can_delete_batch(o)

    def perform_delete(self, request, obj):
        S.delete_batch(request.company, request.user, obj)

    def run_transition(self, request, obj, t, note):
        t.run(obj, note, request)
        if t.id == "validate" and obj.status == "PARTIAL":  # validation partielle : on dit lesquelles et pourquoi
            from django.contrib import messages
            rej = obj.report.get("rejected", [])
            messages.error(request, f"{obj.report.get('validated', 0)} validée(s), {len(rej)} en erreur · {rej[0]['entry']} : "
                                    f"{rej[0]['reason']}", extra_tags="x")

    def extra_urls(self):
        return [path(f"{self.base}/importer/", login_required(self.import_view), name=f"{self.id}-import")]

    def import_view(self, request):
        """Assistant : Source → Aperçu → Import."""
        self.need(request, ".import")
        c = request.company
        P = request.POST if request.method == "POST" else request.GET
        today = timezone.localdate()
        st = {"module": P.get("module") or ("G_HR" if I.module_installed(c, "G_HR") else "G_BOOKING"),
              "mode": P.get("mode") or "MONTH", "month": int(P.get("month") or today.month),
              "year": int(P.get("year") or today.year), "du": P.get("du") or "", "au": P.get("au") or "",
              "branch": P.get("branch") or "", "journal": P.get("journal") or "", "kind": P.get("kind") or ""}
        kinds = I.KINDS[st["module"]] if st["module"] in I.KINDS else I.KINDS["G_BOOKING"]
        if st["kind"] not in dict(kinds):
            st["kind"] = kinds[0][0]
        journals = M.Journal.objects.filter(company=c, kind=M.Journal.GENERAL, status="OPEN").order_by("code")
        if not st["journal"]:
            j = journals.filter(code=I.KIND_JOURNAL.get(st["kind"]) or I.DEFAULT_JOURNAL.get(st["module"])).first() or journals.first()
            st["journal"] = str(j.pk) if j else ""
        ctx = {"st": st, "modules": [(k, l, I.module_installed(c, k)) for k, l in M.ImportBatch.MODULES], "kinds": kinds,
               "journals": journals, "branches": Branch.objects.filter(company=c).order_by("code"), "step": 1,
               "months": list(enumerate(["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre",
                                         "Octobre", "Novembre", "Décembre"], 1)),
               "years": list(range(today.year - 3, today.year + 2)), "auto": S.settings_for(c).auto_validate_imports}
        op = request.POST.get("op") if request.method == "POST" else None
        if op in ("preview", "run"):
            if st["mode"] == "DATES":
                d1, d2 = _parse_date(st["du"]), _parse_date(st["au"])
            else:
                d1, d2 = I.month_range(st["year"], st["month"])
            branch = Branch.objects.filter(company=c, pk=uid(st["branch"])).first()
            journal = M.Journal.objects.filter(company=c, pk=uid(st["journal"])).first()
            try:
                if not d1 or not d2:
                    raise BusinessError("REQUIRED")
                if journal is None or journal.status != "OPEN":
                    raise BusinessError("JOURNAL_CLOSED", j=journal.code if journal else "—")
                if op == "run":
                    batch, p = I.run(c, request.user, st["module"], st["kind"], d1, d2, journal, branch)
                    n = len(p["entries"])
                    return done(request, self.url("list", flash=batch.pk),
                                f"{n} écriture(s) importée(s) · transaction {batch.number}", "down")
                ctx["preview"] = I.preview(c, st["module"], st["kind"], d1, d2, branch)
                ctx["step"] = 2
                ctx["journal"] = journal
            except BusinessError as e:
                ctx["error"] = e.message
                return render(request, "accounting/import.html", ctx, status=422)
        elif not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        return render(request, "accounting/import.html", ctx)


SCREENS = [FiscalYearScreen(), AccountScreen(), JournalScreen(), MappingScreen(), TemplateScreen(), EntryScreen(),
           BatchScreen()]
