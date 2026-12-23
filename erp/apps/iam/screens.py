"""Sécurité › Profils, Utilisateurs."""
import json

from django.db.models import Count, Q
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.urls import path, reverse

from apps.core.errors import BusinessError, msg
from apps.iam.forms import ProfileForm, UserForm
from apps.iam.models import Profile, User
from apps.iam.services import privileges, profiles, users
from apps.ui.crud import Action, Col, CrudScreen, Transition, done, fail, is_fetch


# ─── Profils ────────────────────────────────────────────────────────────────
class ProfileScreen(CrudScreen):
    id, menu, title, base, function = "sec-profils", "secu", "Profils", "securite/profils", "profils"
    model, form_class = Profile, ProfileForm
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["name", "description"]
    columns = [Col("name", "Désignation", sort="name"), Col("description", "Description", "wrap"),
               Col("modules", "Modules", "wrap", value=lambda o: ""),
               Col("n_users", "Utilisateurs", "num", sort="n_users"), Col("status", "Statut", "status")]
    row_actions = [Action("priv", "Privilèges", "key", "sheet", lambda s, o: reverse("sec-profils-privileges", args=[o.pk]),
                          priv=".edit_privileges")]
    toolbar = [Action("templates", "Modèles de profils", "wand", "sheet", lambda s, o: reverse("sec-profils-templates"),
                      priv=".create")]
    transitions = [
        Transition("off", "Désactiver", "x", ["ACTIVE"], lambda o, n, r: profiles.deactivate(o, n), ".edit",
                   confirm="Les utilisateurs perdent immédiatement les droits de ce profil."),
        Transition("on", "Réactiver", "check", ["INACTIVE"], lambda o, n, r: profiles.reactivate(o, n), ".edit"),
    ]

    def get_queryset(self, request):
        from apps.iam.models import ModuleCatalog
        names = dict(ModuleCatalog.objects.values_list("code", "name"))
        qs = Profile.objects.filter(company=request.company).annotate(
            n_users=Count("users", filter=Q(users__is_deleted=False), distinct=True)).prefetch_related("module_grants")
        self._mods = names
        return qs.order_by("name")

    def list_context(self, request):
        ctx = super().list_context(request)
        for r in ctx["rows"]:
            o = r["obj"]
            codes = [g.module_code for g in o.module_grants.all()]
            label = ", ".join(self._mods.get(c, c) for c in codes) or "—"
            for c in r["cells"]:
                if c["col"].key == "modules":
                    c["v"] = label
        return ctx

    def can_delete(self, o):
        return profiles.deletable(o)

    def perform_delete(self, request, o):
        profiles.delete_profile(o)

    def perform_save(self, request, form, is_new):
        p = form.save(commit=False)
        if is_new:
            p.company = request.company
        return profiles.save_profile(p, is_new)

    def extra_urls(self):
        from django.contrib.auth.decorators import login_required
        return [path(f"{self.base}/modeles/", login_required(self.templates_view), name=f"{self.id}-templates"),
                path(f"{self.base}/<uuid:pk>/privileges/", login_required(self.privileges_view), name=f"{self.id}-privileges"),
                path(f"{self.base}/<uuid:pk>/arbre/", login_required(self.tree_json), name=f"{self.id}-tree")]

    def templates_view(self, request):
        """Modèles de rôles opérationnels : aperçu des droits, puis création des profils choisis."""
        from apps.iam.services import role_templates
        self.need(request, ".create")
        self.need(request, ".edit_privileges")
        if request.method == "POST":
            codes, fill = request.POST.getlist("tpl"), request.POST.getlist("fill")
            if not codes and not fill:
                return fail(request, "Choisissez au moins un modèle")
            try:
                created = role_templates.create_from_templates(request.company, codes, request.user)
                completed = role_templates.complete_from_templates(request.company, fill, request.user)
            except BusinessError as e:
                return fail(request, e.message)
            if not created and not completed:
                return fail(request, "Ces profils existent déjà et sont à jour")
            parts = []
            if created:
                parts.append(f"{len(created)} profil(s) créé(s)")
            if completed:
                parts.append(f"{sum(n for _, n in completed)} droit(s) ajouté(s) à {len(completed)} profil(s) existant(s)")
            return done(request, self.url("list"), " · ".join(parts) + " · affectez-les aux utilisateurs avec leurs agences",
                        "key")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        return render(request, "iam/profile_templates.html", {"templates": role_templates.preview(request.company)})

    def tree_json(self, request, pk):
        self.need(request, ".read")
        return JsonResponse(privileges.profile_tree(self.get_object(request, pk)))

    def privileges_view(self, request, pk):
        self.need(request, ".edit_privileges")
        p = self.get_object(request, pk)
        if request.method == "POST":
            try:
                tree = json.loads(request.POST.get("tree", "{}"))
                diff = privileges.save_profile_tree(p, tree, request.user)
            except (ValueError, BusinessError) as e:
                return JsonResponse({"error": getattr(e, "message", "Arborescence invalide")}, status=400)
            n = len(diff["added"]) + len(diff["removed"])
            return done(request, self.url("list", flash=p.pk),
                        f"Privilèges enregistrés · {p.name}" + (f" ({n} changement(s))" if n else ""), "key")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        others = Profile.objects.filter(company=request.company).exclude(pk=p.pk).order_by("name")
        return render(request, "iam/privileges.html", {
            "profile": p, "catalog": privileges.catalog_tree(), "tree": privileges.profile_tree(p),
            "others": [{"id": str(o.pk), "name": o.name, "url": reverse("sec-profils-tree", args=[o.pk])} for o in others]})


# ─── Utilisateurs ───────────────────────────────────────────────────────────
def _reset(s, o):
    return reverse("sec-utilisateurs-reset", args=[o.pk])


class UserScreen(CrudScreen):
    id, menu, title, base, function = "sec-utilisateurs", "secu", "Utilisateurs", "securite/utilisateurs", "utilisateurs"
    model, form_class = User, UserForm
    status_styles = {"ACTIVE": "solid", "LOCKED": "dash", "INACTIVE": "mute"}
    search_fields = ["employee_no", "last_name", "first_name", "username", "work_email", "job_title"]
    steps = [("Identité", ["title", "last_name", "first_name", "employee_no", "job_title", "birth_date", "birth_place"]),
             ("Contacts", ["work_email", "work_phone", "personal_email", "personal_phone", "address"]),
             ("Accès", ["is_superuser", "username", "new_password", "profiles", "default_branch", "branches"])]
    columns = [Col("employee_no", "Matricule", "code", sort="employee_no", optional=True),
               Col("full_name", "Nom et prénom", "user", sort="last_name",
                   sub=lambda o: {"text": o.job_title, "badge": "Super admin" if o.is_superuser else ""}),
               Col("username", "Identifiant", "code", sort="username"),
               Col("profiles", "Profils", "wrap", value=lambda o: ", ".join(p.name for p in o.profiles.all())),
               Col("default_branch", "Agence", value=lambda o: o.default_branch.name if o.default_branch else "—", optional=True),
               Col("last_login_at", "Dernière connexion", "datetime", sort="last_login_at", optional=True),
               Col("status", "Statut", "status")]
    row_actions = [
        Action("droits", "Voir les droits effectifs", "key", "sheet", lambda s, o: reverse("sec-utilisateurs-rights", args=[o.pk])),
        Action("pwd", "Réinitialiser le mot de passe", "refresh", "post", _reset, priv=".reset_password",
               confirm="Réinitialiser le mot de passe ?",
               text="Un lien de réinitialisation valable 24 h sera envoyé. Les sessions ouvertes seront fermées.",
               ok="Envoyer le lien", visible=lambda o, u: o.status == User.ACTIVE),
        Action("hist", "Activité de l'utilisateur", "clock", "link",
               lambda s, o: reverse("audit:history") + f"?user={o.username}", priv="ADMIN.historique.read"),
    ]
    transitions = [
        Transition("lock", "Verrouiller le compte", "lock", ["ACTIVE"], lambda o, n, r: users.lock(o, n, r.user),
                   ".lock_unlock", ask="Motif du verrouillage"),
        Transition("unlock", "Déverrouiller", "unlock", ["LOCKED"], lambda o, n, r: users.unlock(o, n, r.user),
                   ".lock_unlock", primary=True),
        Transition("off", "Désactiver", "x", ["ACTIVE", "LOCKED"], lambda o, n, r: users.deactivate(o, n, r.user), ".edit",
                   confirm="L'utilisateur ne pourra plus se connecter. Ses sessions ouvertes sont fermées."),
        Transition("on", "Réactiver", "check", ["INACTIVE"], lambda o, n, r: users.reactivate(o, n, r.user), ".edit"),
    ]

    def get_queryset(self, request):
        return User.objects.filter(company=request.company).select_related("default_branch") \
            .prefetch_related("profiles").order_by("employee_no")

    def label(self, o):
        return o.full_name or o.username

    def can_delete(self, o):
        return users.deletable(o)

    def perform_delete(self, request, o):
        users.delete_user(o)

    def initial(self, request, source=None):
        if source is not None:
            d = self.duplicate_initial(request, source)
            for k in ("username", "work_email", "employee_no", "last_name", "first_name", "personal_email"):
                d[k] = ""
            d["is_superuser"] = False
            return d
        return {"title": User.MR, "default_branch": getattr(request.branch, "pk", None)}

    def perform_save(self, request, form, is_new):
        u = form.save(commit=False)
        if is_new:
            u.company = request.company
        u, activation = users.save_user(u, actor=request.user, password=form.cleaned_data.get("new_password", ""),
                                        profiles=form.cleaned_data.get("profiles"),
                                        branches=form.cleaned_data.get("branches"), is_new=is_new, request=request)
        self._activation = activation
        return u

    def saved_toast(self, o, is_new):
        if is_new and getattr(self, "_activation", False):
            return f"Créé · {self.label(o)} · lien d'activation envoyé à {o.work_email}"
        return super().saved_toast(o, is_new)

    def extra_urls(self):
        from django.contrib.auth.decorators import login_required
        return [path(f"{self.base}/<uuid:pk>/droits/", login_required(self.rights_view), name=f"{self.id}-rights"),
                path(f"{self.base}/<uuid:pk>/reinitialiser/", login_required(self.reset_view), name=f"{self.id}-reset")]

    def rights_view(self, request, pk):
        self.need(request, ".read")
        u = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.get_full_path())
        return render(request, "iam/rights.html", {"u": u, "rows": privileges.effective_by_function(u),
                                                   "profiles": u.profiles.all()})

    def reset_view(self, request, pk):
        if request.method != "POST":
            raise Http404
        self.need(request, ".reset_password")
        u = self.get_object(request, pk)
        try:
            users.reset_password(u, request, request.user)
        except BusinessError as e:
            return fail(request, e.message)
        return done(request, self.url("list", flash=u.pk), f"Lien envoyé à {u.work_email}", "mail")

    def detail_extra(self, request, o):
        from django.template.loader import render_to_string
        from apps.iam.services.sessions import active_sessions
        return render_to_string("iam/_user_extra.html", {"u": o, "sessions": active_sessions(o)[:5]})


SCREENS = [ProfileScreen(), UserScreen()]
