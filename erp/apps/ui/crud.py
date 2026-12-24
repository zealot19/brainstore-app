"""Écran générique « liste + feuille » — équivalent serveur du moteur `crud()` du
prototype : recherche, filtre segmenté avec compteurs, tri, pagination, sélection
multiple, menu ••• par ligne, fiche Détail (historique, pièces jointes),
formulaire en feuille (assistant par étapes), transitions d'état, duplication.

Chaque écran déclare ses colonnes, son formulaire et ses actions ; les règles
métier restent dans la couche service (BusinessError -> erreur de champ).
"""
from dataclasses import dataclass, field
from typing import Callable

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.paginator import Paginator
from apps.tenancy import db as transaction
from django.db.models import Q
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import path, reverse
from django.utils.http import urlencode

from apps.core.errors import BusinessError, msg

PER_PAGE = [5, 10, 25, 50]


def uid(value):
    """Identifiant reçu d'un formulaire → UUID, ou None si vide / invalide (jamais d'erreur 500)."""
    import uuid
    try:
        return uuid.UUID(str(value)) if value else None
    except (ValueError, TypeError, AttributeError):
        return None


def is_fetch(request):
    return request.headers.get("X-Requested-With") == "fetch"


def done(request, url, toast=None, icon="check"):
    """Fin d'action : message (affiché par l'îlot après rechargement) + redirection."""
    from apps.tenancy.urls import scoped_url
    url = scoped_url(url)
    if toast:
        messages.success(request, toast, extra_tags=icon)
    if is_fetch(request):
        return JsonResponse({"redirect": url})
    return redirect(url)


def fail(request, text, url=None, status=400):
    if is_fetch(request):
        return JsonResponse({"error": str(text)}, status=status)
    messages.error(request, str(text), extra_tags="x")
    from apps.tenancy.urls import scoped_url
    return redirect(scoped_url(url or request.META.get("HTTP_REFERER") or "/"))


@dataclass
class Col:
    key: str
    label: str
    kind: str = "text"        # text code num money date datetime status chip bool user wrap
    value: Callable = None   # obj -> valeur ; défaut getattr(obj, key)
    sort: str = None          # champ ORM de tri (None = non triable)
    sub: Callable = None     # sous-titre (kind="user")
    optional: bool = False   # colonne secondaire, masquée sur les écrans moyens pour garder Statut / Actions visibles

    def get(self, obj):
        if self.value:
            return self.value(obj)
        v = getattr(obj, self.key, "")
        disp = getattr(obj, f"get_{self.key}_display", None)
        return disp() if disp else v


@dataclass
class Action:
    """Action de ligne / de barre d'outils.

    kind = sheet (ouvre une feuille GET), post (POST avec confirmation éventuelle),
    link (navigation), download (lien direct)."""
    id: str
    label: str
    icon: str = "chev"
    kind: str = "sheet"
    url: Callable = None          # (screen, obj) -> url
    priv: str = ""                # code complet ou suffixe (".reset_password")
    confirm: str = ""             # titre de la confirmation
    text: str = ""                # texte de la confirmation (format avec {label})
    ask: str = ""                 # libellé du champ à saisir (motif, nom du module…)
    ok: str = ""
    visible: Callable = None      # (obj, user) -> bool
    disabled: Callable = None     # (obj) -> raison ou ""


@dataclass
class Transition:
    id: str
    label: str
    icon: str
    from_states: list
    run: Callable                 # (obj, note, request) -> None
    priv: str = ".edit"
    confirm: str = ""
    ask: str = ""
    primary: bool = False
    bulk: bool = True


class CrudScreen:
    id = ""
    menu = ""
    title = ""
    subtitle = ""
    model = None
    form_class = None
    base = ""                       # préfixe d'URL, ex. "securite/utilisateurs"
    module = "ADMIN"
    i18n_ctx = ""                   # contexte de traduction (data-ctx) pour lever une ambiguïté propre à l'écran
    function = ""                   # code de fonction du catalogue (utilisateurs…)
    columns: list = []
    search_fields: list = []
    status_field = "status"
    status_styles: dict = {}
    filter_field = None             # défaut : status_field
    filter_values: list = None      # [(valeur, libellé)] ; défaut : choix du champ
    steps: list = None              # [(titre, [champs])]
    transitions: list = []
    row_actions: list = []
    toolbar: list = []
    new_page = False  # True : la création s'ouvre sur sa propre page, pas dans une feuille
    new_label = "Nouveau"
    can_create = True
    can_edit = True
    can_duplicate = True
    default_order = None
    detail_template = "ui/crud/detail.html"
    form_template = "ui/crud/form.html"
    list_template = "ui/crud/list.html"
    wide_form = None
    has_calc = False                # encart calculé : redéfinir calc(request, form) -> [(libellé, valeur, ton)]

    # ─── Droits ───────────────────────────────────────────────────────────
    def code(self, priv):
        if priv.startswith("."):
            return f"{self.module}.{self.function}{priv}"
        return priv

    def has(self, request, priv):
        return request.user.has_priv(self.code(priv))

    def need(self, request, priv):
        if not self.has(request, priv):
            raise PermissionDenied(msg("FORBIDDEN"))

    # ─── Données ──────────────────────────────────────────────────────────
    def get_queryset(self, request):
        qs = self.model.objects.filter(company=request.company)
        return qs.order_by(*self.default_order) if self.default_order else qs

    def get_object(self, request, pk):
        try:
            return self.get_queryset(request).get(pk=pk)
        except (self.model.DoesNotExist, ValidationError, ValueError):
            raise Http404

    def label(self, obj):
        return str(obj)

    def status_of(self, obj):
        return getattr(obj, self.status_field, None) if self.status_field else None

    def status_label(self, obj):
        disp = getattr(obj, f"get_{self.status_field}_display", None)
        return disp() if disp else self.status_of(obj)

    def can_delete(self, obj):
        return True, ""

    def perform_delete(self, request, obj):
        from apps.audit.services import emit
        emit(self.module, self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete()

    def form_kwargs(self, request, obj):
        return {"request": request}

    def initial(self, request, source=None):
        if source is not None:
            return self.duplicate_initial(request, source)
        return {}

    def duplicate_initial(self, request, src):
        form = self.form_class(instance=src, **self.form_kwargs(request, src))
        data = {}
        for name in form.fields:
            v = form[name].value()
            data[name] = v
        return data

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        if is_new:
            obj.company = request.company
        obj.save()
        form.save_m2m()
        from apps.audit.services import emit
        emit(self.module, self.function, "create" if is_new else "edit", obj=obj,
             label=f"{'Création' if is_new else 'Modification'} · {self.label(obj)}")
        return obj

    def filter_spec(self):
        f = self.filter_field or self.status_field
        if not f:
            return None, []
        if self.filter_values is not None:
            return f, self.filter_values
        return f, list(self.model._meta.get_field(f).choices)

    def search(self, qs, q):
        cond = Q()
        for f in self.search_fields:
            cond |= Q(**{f"{f}__icontains": q})
        return qs.filter(cond).distinct()

    @property
    def url_new(self):
        return self.url("new")

    # ─── URLs ─────────────────────────────────────────────────────────────
    def url(self, name, obj=None, **query):
        args = [obj.pk] if obj is not None else []
        u = reverse(f"{self.id}-{name}", args=args)
        return u + ("?" + urlencode(query) if query else "")

    def urls(self):
        v = lambda fn: login_required(fn)  # noqa: E731
        out = [
            path(f"{self.base}/", v(self.list_view), name=f"{self.id}-list"),
            path(f"{self.base}/nouveau/", v(self.new_view), name=f"{self.id}-new"),
            path(f"{self.base}/groupe/", v(self.bulk_view), name=f"{self.id}-bulk"),
            path(f"{self.base}/<uuid:pk>/", v(self.detail_view), name=f"{self.id}-detail"),
            path(f"{self.base}/<uuid:pk>/modifier/", v(self.edit_view), name=f"{self.id}-edit"),
            path(f"{self.base}/<uuid:pk>/supprimer/", v(self.delete_view), name=f"{self.id}-delete"),
            path(f"{self.base}/<uuid:pk>/etat/<str:tid>/", v(self.transition_view), name=f"{self.id}-transition"),
        ]
        if self.has_calc:
            out.append(path(f"{self.base}/calcul/", v(self.calc_view), name=f"{self.id}-calc"))
        return out + self.extra_urls()

    def extra_urls(self):
        return []

    # ─── Menus ••• ────────────────────────────────────────────────────────
    def transitions_for(self, request, obj):
        st = self.status_of(obj)
        return [t for t in self.transitions if st in t.from_states and self.has(request, t.priv)]

    def row_editable(self, obj):
        """Ligne modifiable (ex. une opération validée ne l'est plus) : masque le crayon et l'entrée « Modifier »."""
        return True

    def row_menu(self, request, obj):
        items = [{"h": self.label(obj)},
                 {"label": "Détail", "icon": "eye", "sheet": self.url("detail", obj)}]
        if self.can_edit and self.row_editable(obj) and self.has(request, ".edit"):
            items.append({"label": "Modifier", "icon": "edit", "sheet": self.url("edit", obj)})
        for a in self.row_actions:
            if a.priv and not self.has(request, a.priv):
                continue
            if a.visible and not a.visible(obj, request.user):
                continue
            items.append(self.action_item(a, obj))
        wf = self.transitions_for(request, obj)
        if wf:
            items.append("-")
            items.append({"h": f"Statut : {self.status_label(obj)}"})
            for t in wf:
                items.append(self.transition_item(t, obj))
        items.append("-")
        if self.can_create and self.can_duplicate and self.has(request, ".create"):
            items.append({"label": "Dupliquer", "icon": "copy", "sheet": self.url("new", source=obj.pk)})
        ok, reason = self.can_delete(obj)
        if self.has(request, ".delete"):
            items.append({"label": "Supprimer" if ok else (reason or "Suppression non autorisée"), "icon": "trash",
                          "disabled": not ok, "post": self.url("delete", obj),
                          "confirm": f"Supprimer « {self.label(obj)} » ?", "text": self.deletion_notice,
                          "ok": "Supprimer"})
        return items

    def action_item(self, a, obj):
        url = a.url(self, obj) if a.url else "#"
        it = {"label": a.label, "icon": a.icon}
        reason = a.disabled(obj) if a.disabled else ""
        if reason:
            it.update(disabled=True, label=f"{a.label} — {reason}")
        if a.kind == "sheet":
            it["sheet"] = url
        elif a.kind == "post":
            it.update(post=url, confirm=a.confirm, text=(a.text or "").format(label=self.label(obj)), ask=a.ask,
                      ok=a.ok or a.label)
        elif a.kind == "download":
            it["download"] = url
        else:
            it["href"] = url
        return it

    def transition_item(self, t, obj):
        return {"label": t.label, "icon": t.icon, "post": reverse(f"{self.id}-transition", args=[obj.pk, t.id]),
                "confirm": (t.label + (" ?" if not t.ask else "")) if (t.confirm or t.ask) else "",
                "text": t.confirm, "ask": t.ask, "ok": t.label}

    def toolbar_items(self, request):
        out = []
        for a in self.toolbar:
            if a.priv and not self.has(request, a.priv):
                continue
            out.append(self.action_item(a, None))
        return out

    @property
    def deletion_notice(self):
        if hasattr(self.model, "soft_delete"):
            return "La fiche sera placée dans la corbeille. Sa restauration dépend des droits et des contrôles métier."
        return "Cette action est définitive."

    def bulk_actions(self, request):
        acts = [{"id": t.id, "label": t.label, "confirm": t.confirm} for t in self.transitions
                if t.bulk and not t.ask and self.has(request, t.priv)]
        if self.has(request, ".delete"):
            acts.append({"id": "__del", "label": "Supprimer", "confirm": self.deletion_notice})
        return acts

    # ─── Vues ─────────────────────────────────────────────────────────────
    def list_context(self, request):
        self.need(request, ".read")
        qs = self.get_queryset(request)
        base_qs = qs
        q = request.GET.get("q", "").strip()
        fkey, fvals = self.filter_spec()
        cur = request.GET.get("filter", "")
        if q:
            qs = self.search(qs, q)
        counts = {}
        if fkey:
            from django.db.models import Count
            plain = self.model._default_manager.filter(pk__in=base_qs.values("pk"))
            for row in plain.order_by().values(fkey).annotate(n=Count("pk")):
                counts[str(row[fkey])] = row["n"]
            if cur:
                qs = qs.filter(**{fkey: cur})
        sort = request.GET.get("sort", "")
        sorts = {c.key: c.sort for c in self.columns if c.sort}
        if sort.lstrip("-") in sorts:
            o = sorts[sort.lstrip("-")]
            qs = qs.order_by(("-" if sort.startswith("-") else "") + o)
        try:
            per = int(request.GET.get("per", 10))
        except ValueError:
            per = 10
        per = per if per in PER_PAGE else 10
        pager = Paginator(qs, per)
        page = pager.get_page(request.GET.get("page", 1))
        rows = []
        # The row pencil follows the same edit right as the "Modifier" menu entry (QA DEF-21).
        can_edit_rows = self.can_edit and self.has(request, ".edit")
        for obj in page.object_list:
            cells = []
            for c in self.columns:
                v = c.get(obj)
                cells.append({"col": c, "v": v, "sub": c.sub(obj) if c.sub else "",
                              "style": self.status_styles.get(self.status_of(obj), "out") if c.kind == "status" else ""})
            rows.append({"obj": obj, "cells": cells, "menu": self.row_menu(request, obj),
                         "editable": can_edit_rows and self.row_editable(obj)})
        filters = [{"v": "", "label": "Tout", "n": None, "on": cur == ""}] + [
            {"v": str(v), "label": lab, "n": counts.get(str(v), 0), "on": cur == str(v)} for v, lab in fvals] if fkey else []
        params = {k: v for k, v in request.GET.items() if k not in ("page",)}
        selects = self.list_selects(request)
        keep = urlencode({x["name"]: request.GET[x["name"]] for x in selects if request.GET.get(x["name"])})
        return {
            "selects": selects, "keep": keep + "&" if keep else "",
            "screen": self, "entry_id": self.id, "rows": rows, "page": page, "pager": pager, "filters": filters,
            "q": q, "cur_filter": cur, "sort": sort, "per": per, "per_options": PER_PAGE, "params": params,
            "can_new": self.can_create and self.has(request, ".create"),
            "toolbar": self.toolbar_items(request), "bulk": self.bulk_actions(request),
            "flash": request.GET.get("flash", ""), "page_range": list(pager.page_range)[:12],
        }

    def list_selects(self, request):
        """Listes déroulantes de filtre en plus du filtre segmenté : [{name, label, value, blank, options}]."""
        return []

    def list_view(self, request):
        return render(request, self.list_template, self.list_context(request))

    def _form(self, request, obj=None, data=None, files=None, initial=None):
        return self.form_class(data=data, files=files, instance=obj, initial=initial,
                               **self.form_kwargs(request, obj))

    def _start_step(self, form):
        if not self.steps or not form.errors:
            return 0
        bad = set(form.errors.keys())
        for i, (_t, names) in enumerate(self.steps):
            if bad & set(names):
                return i
        return len(self.steps) - 1

    def form_context(self, request, form, obj):
        names = list(form.fields.keys())
        steps = self.steps or [("", names)]
        panes = [{"title": t, "fields": [form[n] for n in fs if n in form.fields]} for t, fs in steps]
        return {"screen": self, "form": form, "obj": obj, "is_new": obj is None, "panes": panes,
                "wizard": bool(self.steps), "start": self._start_step(form),
                "wide": self.wide_form if self.wide_form is not None else len(names) > 10,
                "action": self.url("edit", obj) if obj else self.url("new"),
                "non_field": form.non_field_errors(),
                "calc_url": self.url("calc") + (f"?pk={obj.pk}" if obj else "") if self.has_calc else ""}

    def render_form(self, request, form, obj, status=200):
        return render(request, self.form_template, self.form_context(request, form, obj), status=status)

    def sheet_or_list(self, request, url):
        """Une URL de feuille ouverte hors fetch -> la liste, avec la feuille ouverte."""
        return redirect(self.url("list") + "?" + urlencode({"open": url}))

    def _save(self, request, obj):
        is_new = obj is None
        form = self._form(request, obj, request.POST, request.FILES)
        if not form.is_valid():
            return self.render_form(request, form, obj, status=422)
        if not is_new and str(request.POST.get("_version", obj.version)) != str(obj.version):
            form.add_error(None, msg("CONFLICT_VERSION"))
            return self.render_form(request, form, obj, status=409)
        try:
            with transaction.atomic():
                saved = self.perform_save(request, form, is_new)
        except BusinessError as e:
            form.add_error(e.field if e.field in form.fields else None, e.message)
            return self.render_form(request, form, obj, status=422)
        except ValidationError as error:
            if hasattr(error, "message_dict"):
                for name, reasons in error.message_dict.items():
                    form.add_error(name if name in form.fields else None, reasons)
            else:
                form.add_error(None, error)
            return self.render_form(request, form, obj, status=422)
        except PermissionDenied as e:
            form.add_error(None, str(e))
            return self.render_form(request, form, obj, status=403)
        return done(request, self.after_save_url(request, saved, is_new), self.saved_toast(saved, is_new))

    def after_save_url(self, request, saved, is_new):
        return self.url("list", flash=saved.pk)

    def calc(self, request, form, obj):
        return []

    def calc_view(self, request):
        """Encart calculé (aperçu en direct, rien n'est enregistré)."""
        self.need(request, ".edit" if request.GET.get("pk") else ".create")
        obj = self.get_object(request, request.GET["pk"]) if request.GET.get("pk") else None
        form = self._form(request, obj, request.POST)
        form.is_valid()
        try:
            rows = self.calc(request, form, obj)
        except Exception as e:  # noqa: BLE001 — aperçu : une saisie incomplète ne doit pas lever d'erreur
            rows = [("Calcul", getattr(e, "message", "saisie incomplète"), "warn")]
        return render(request, "ui/crud/_calc.html", {"rows": rows})

    def saved_toast(self, obj, is_new):
        return f"Créé · {self.label(obj)}" if is_new else "Enregistré"

    def new_view(self, request):
        self.need(request, ".create")
        if not self.can_create:
            raise PermissionDenied
        if request.method == "POST":
            return self._save(request, None)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        src = None
        if request.GET.get("source"):
            src = self.get_object(request, request.GET["source"])
        return self.render_form(request, self._form(request, initial=self.initial(request, src)), None)

    def edit_view(self, request, pk):
        self.need(request, ".edit")
        if not self.can_edit:
            raise PermissionDenied(msg("FORBIDDEN"))
        obj = self.get_object(request, pk)
        if not self.row_editable(obj):
            raise PermissionDenied(msg("FORBIDDEN"))
        if request.method == "POST":
            return self._save(request, obj)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        return self.render_form(request, self._form(request, obj), obj)

    def detail_context(self, request, obj):
        from apps.audit.services import history_for
        from apps.core.models import Attachment
        form = self._form(request, obj)
        names = list(form.fields.keys())
        groups = [{"title": t, "fields": [form[n] for n in fs if n in form.fields]}
                  for t, fs in (self.steps or [("", names)])]
        ok, reason = self.can_delete(obj)
        st = self.status_of(obj)
        return {"screen": self, "obj": obj, "groups": groups, "history": history_for(obj),
                "status": st, "status_label": self.status_label(obj) if st else "",
                "status_style": self.status_styles.get(st, "out"),
                "transitions": [self.transition_item(t, obj) | {"primary": t.primary}
                                for t in self.transitions_for(request, obj)],
                "menu": [x for x in self.row_menu(request, obj) if not (isinstance(x, dict) and x.get("label") == "Détail")],
                "can_delete": ok and self.has(request, ".delete"), "delete_reason": reason,
                "can_edit": self.can_edit and self.row_editable(obj) and self.has(request, ".edit"),
                "can_attach": self.has(request, ".edit"),
                "attachments": Attachment.objects.filter(object_type=obj._meta.label_lower, object_id=obj.pk),
                "extra": self.detail_extra(request, obj)}

    def detail_extra(self, request, obj):
        return None

    def detail_view(self, request, pk):
        self.need(request, ".read")
        obj = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        return render(request, self.detail_template, self.detail_context(request, obj))

    def delete_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".delete")
        obj = self.get_object(request, pk)
        ok, reason = self.can_delete(obj)
        if not ok:
            return fail(request, reason or msg("NOT_DELETABLE"), self.url("list"))
        try:
            with transaction.atomic():
                self.perform_delete(request, obj)
        except (BusinessError, PermissionDenied) as e:
            return fail(request, getattr(e, "message", str(e)), self.url("list"))
        return done(request, self.url("list"), "Supprimé", "trash")

    def run_transition(self, request, obj, t, note):
        t.run(obj, note, request)

    def transition_view(self, request, pk, tid):
        if request.method != "POST":
            raise Http404
        obj = self.get_object(request, pk)
        t = next((x for x in self.transitions if x.id == tid), None)
        if t is None:
            raise Http404
        self.need(request, t.priv)
        if self.status_of(obj) not in t.from_states:
            return fail(request, msg("STATUS_INCOMPATIBLE"), self.url("list"))
        note = request.POST.get("note", "").strip()
        if t.ask and not note:
            return fail(request, msg("REQUIRED"), self.url("list"))
        try:
            with transaction.atomic():
                self.run_transition(request, obj, t, note)
        except (BusinessError, PermissionDenied) as e:
            return fail(request, getattr(e, "message", str(e)), self.url("list"))
        return done(request, self.url("list", flash=obj.pk), f"{t.label} · {self.label(obj)}", t.icon)

    def bulk_view(self, request):
        if request.method != "POST":
            raise Http404
        action = request.POST.get("action", "")
        ids = [uid(value) for value in request.POST.getlist("ids")]
        if any(value is None for value in ids):
            return fail(request, "Identifiant invalide", self.url("list"))
        objs = list(self.get_queryset(request).filter(pk__in=ids))
        done_n, skipped = 0, []
        if action == "__del":
            self.need(request, ".delete")
            for o in objs:
                ok, reason = self.can_delete(o)
                if not ok:
                    skipped.append(reason)
                    continue
                try:
                    with transaction.atomic():
                        self.perform_delete(request, o)
                    done_n += 1
                except (BusinessError, PermissionDenied) as e:
                    skipped.append(getattr(e, "message", str(e)))
            label = "supprimé(s)"
        else:
            t = next((x for x in self.transitions if x.id == action and x.bulk), None)
            if t is None:
                raise Http404
            self.need(request, t.priv)
            for o in objs:
                if self.status_of(o) not in t.from_states:
                    skipped.append(msg("STATUS_INCOMPATIBLE"))
                    continue
                try:
                    with transaction.atomic():
                        self.run_transition(request, o, t, "")
                    done_n += 1
                except (BusinessError, PermissionDenied) as e:
                    skipped.append(getattr(e, "message", str(e)))
            label = t.label
        text = f"{label} : {done_n} élément(s)" if action != "__del" else f"{done_n} {label}"
        if skipped:
            text += f" · {len(skipped)} ignoré(s) : {skipped[0]}"
        return done(request, self.url("list"), text, "check" if done_n else "x")
