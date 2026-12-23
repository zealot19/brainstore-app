"""Évaluation des privilèges (spécification §12.3).

effective(user) = TOUT si super administrateur, sinon l'union, sur ses profils
ACTIFS, des privilèges dont la fonction ET le module sont aussi accordés.
Un module en lecture seule (licence expirée) n'accorde que les privilèges de lecture.
"""
from contextlib import contextmanager
from contextvars import ContextVar

from django.core.cache import cache
from apps.tenancy import db as transaction

from apps.core.errors import BusinessError
from apps.iam.models import (FunctionCatalog, ModuleCatalog, PrivilegeCatalog, Profile, ProfileFunction,
                             ProfileModule, ProfilePrivilege)

_TTL = 600


def _gen(company_id):
    return cache.get_or_set(f"iam:privgen:{company_id}", 1, None)


# Licence and privilege answers computed once per request. They are never kept
# across requests (a revoked licence must take effect on the next one), but a
# single page asks the same question for every menu entry.
_request_memo = ContextVar("iam_request_memo", default=None)


@contextmanager
def request_memo():
    token = _request_memo.set({})
    try:
        yield
    finally:
        _request_memo.reset(token)


def _memoized(key, compute):
    memo = _request_memo.get()
    if memo is None:
        return compute()
    if key not in memo:
        memo[key] = compute()
    return memo[key]


def invalidate(company_id=None):
    """Invalide le cache des droits (changement de droits, de profils, de licence…)."""
    memo = _request_memo.get()
    if memo is not None:
        memo.clear()
    key = f"iam:privgen:{company_id}"
    try:
        cache.incr(key)
    except ValueError:
        cache.set(key, 2, None)


def _module_status(company_id):
    from apps.tenancy.context import current_scope
    scope = current_scope()
    return dict(_memoized(("status", company_id, getattr(scope, "database", None)),
                          lambda: _compute_module_status(company_id)))


def _compute_module_status(company_id):
    from apps.plateforme.models import InstalledModule
    from django.conf import settings
    modules = InstalledModule.objects.filter(company_id=company_id)
    if getattr(settings, "AGENCY_MODE", False):
        from apps.agency.licensing import local_module_status
        return local_module_status(company_id, modules)
    from apps.tenancy.context import current_scope
    scope = current_scope()
    if getattr(settings, "SAAS_ENABLED", False) and scope is not None and scope.mode == "tenant":
        from apps.plateforme.services.entitlements import cloud_module_status
        return cloud_module_status(company_id, modules)
    return dict(modules.values_list("code", "status"))


def all_codes():
    return {f"{m}.{f}.{p}" for m, f, p in PrivilegeCatalog.objects.filter(is_active=True, function__is_active=True)
            .values_list("function__module_code", "function__code", "code")}


def compute_effective(user) -> set:
    statuses = _module_status(user.company_id)
    live = {c for c, s in statuses.items() if s != "UNINSTALLED"}
    from apps.tenancy.support import support_for
    if support_for(user):
        codes = {f"{m}.{f}.{p}" for m, f, p in PrivilegeCatalog.objects.filter(is_read=True,
            is_active=True, function__is_active=True).values_list("function__module_code", "function__code", "code")}
    elif user.is_superuser:
        codes = all_codes()
    else:
        profiles = list(user.profiles.filter(status=Profile.ACTIVE).values_list("pk", flat=True))
        if not profiles:
            return set()
        mods = set(ProfileModule.objects.filter(profile_id__in=profiles).values_list("profile_id", "module_code"))
        funcs = set(ProfileFunction.objects.filter(profile_id__in=profiles, function__is_active=True)
                    .values_list("profile_id", "function_id"))
        codes = set()
        for pid, fid, mcode, fcode, pcode in ProfilePrivilege.objects.filter(
                profile_id__in=profiles, privilege__is_active=True).values_list(
                "profile_id", "privilege__function_id", "privilege__function__module_code",
                "privilege__function__code", "privilege__code"):
            if (pid, mcode) in mods and (pid, fid) in funcs:
                codes.add(f"{mcode}.{fcode}.{pcode}")
    # Modules désinstallés : aucun droit ; lecture seule : seulement les lectures
    read_only = {c for c, s in statuses.items() if s == "READ_ONLY"}
    reads = None
    out = set()
    for code in codes:
        m = code.split(".", 1)[0]
        if m not in live:
            continue
        if m in read_only:
            if reads is None:
                reads = {f"{a}.{b}.{c}" for a, b, c in PrivilegeCatalog.objects.filter(is_read=True)
                         .values_list("function__module_code", "function__code", "code")}
            if code not in reads:
                continue
        out.add(code)
    return out


def effective(user) -> set:
    return set(_effective(user))


def _effective(user):
    """Effective codes, possibly shared within the request: callers must not mutate them."""
    if not getattr(user, "is_authenticated", False):
        return set()
    from apps.tenancy.support import support_for
    if support_for(user):
        return compute_effective(user)
    from django.conf import settings
    from apps.tenancy.context import current_scope
    scope = current_scope()
    if (getattr(settings, "AGENCY_MODE", False)
            or (getattr(settings, "SAAS_ENABLED", False) and scope is not None and scope.mode == "tenant")):
        # No privilege cache may outlive a device grant or a vendor licence,
        # even while a different business module keeps the global gate open.
        return _memoized(("effective", user.pk, getattr(scope, "database", None)), lambda: compute_effective(user))
    key = f"iam:priv:{user.company_id}:{_gen(user.company_id)}:{user.pk}"
    codes = cache.get(key)
    if codes is None:
        codes = compute_effective(user)
        cache.set(key, codes, _TTL)
    return codes


def has_priv(user, code) -> bool:
    return code in _effective(user)


def has_any(user, prefix) -> bool:
    return any(c.startswith(prefix) for c in _effective(user))


# ─── Arborescence des droits d'un profil (forme exacte utilisée par l'éditeur) ─
def catalog_tree():
    """modules → fonctions → privilèges (codes, libellés, is_read)."""
    out = []
    fns = {}
    for f in FunctionCatalog.objects.filter(is_active=True).prefetch_related("privileges"):
        fns.setdefault(f.module_code, []).append({
            "code": f.code, "label": f.label,
            "privileges": [{"code": p.code, "label": p.label, "is_read": p.is_read}
                           for p in f.privileges.all() if p.is_active]})
    for m in ModuleCatalog.objects.all():
        out.append({"code": m.code, "name": m.display_name, "functions": fns.get(m.code, [])})
    return out


def profile_tree(profile) -> dict:
    tree = {"modules": [], "functions": {}, "privileges": {}}
    tree["modules"] = sorted(profile.module_grants.values_list("module_code", flat=True))
    for m, f in ProfileFunction.objects.filter(profile=profile).values_list("function__module_code", "function__code"):
        tree["functions"].setdefault(m, []).append(f)
    for m, f, p in ProfilePrivilege.objects.filter(profile=profile).values_list(
            "privilege__function__module_code", "privilege__function__code", "privilege__code"):
        tree["privileges"].setdefault(f"{m}/{f}", []).append(p)
    return tree


def tree_codes(tree) -> set:
    out = set()
    for key, privs in (tree.get("privileges") or {}).items():
        m, f = key.split("/", 1)
        for p in privs:
            out.add(f"{m}.{f}.{p}")
    return out


@transaction.atomic
def save_profile_tree(profile, tree, user):
    """Remplace l'arborescence (module → fonction → privilège) d'un profil.

    Refuse un privilège dont la fonction n'est pas cochée ou une fonction dont le
    module ne l'est pas (GRANT_HIERARCHY). Renvoie le diff {added, removed}."""
    from apps.tenancy.support import deny_identity_changes
    deny_identity_changes()
    if profile.name == "ADMINISTRATEUR" and not user.is_superuser:
        raise BusinessError("SUPERUSER_ONLY")
    modules = set(tree.get("modules") or [])
    functions = {m: set(fs) for m, fs in (tree.get("functions") or {}).items()}
    privileges = {k: set(v) for k, v in (tree.get("privileges") or {}).items()}
    for m in functions:
        if functions[m] and m not in modules:
            raise BusinessError("GRANT_HIERARCHY")
    for key in privileges:
        m, f = key.split("/", 1)
        if privileges[key] and (m not in modules or f not in functions.get(m, set())):
            raise BusinessError("GRANT_HIERARCHY")

    known_mods = set(ModuleCatalog.objects.values_list("code", flat=True))
    fn_index = {(f.module_code, f.code): f for f in FunctionCatalog.objects.all()}
    pv_index = {(p.function.module_code, p.function.code, p.code): p
                for p in PrivilegeCatalog.objects.select_related("function")}

    # Garde-fou anti verrouillage : on ne retire pas ses propres droits d'administration
    if not user.is_superuser and profile.users.filter(pk=user.pk).exists():
        before_mine = effective(user)
        for crit in ("ADMIN.profils.edit_privileges", "ADMIN.utilisateurs.edit"):
            if crit in before_mine and crit not in tree_codes(tree):
                other = user.profiles.filter(status=Profile.ACTIVE).exclude(pk=profile.pk)
                if not any(crit in tree_codes(profile_tree(o)) for o in other):
                    raise BusinessError("SELF_LOCKOUT")

    before = tree_codes(profile_tree(profile))
    ProfilePrivilege.objects.filter(profile=profile).delete()
    ProfileFunction.objects.filter(profile=profile).delete()
    ProfileModule.objects.filter(profile=profile).delete()
    for m in sorted(modules & known_mods):
        ProfileModule.objects.create(profile=profile, module_code=m)
        for f in sorted(functions.get(m, set())):
            fn = fn_index.get((m, f))
            if fn is None:
                continue
            ProfileFunction.objects.create(profile=profile, function=fn)
            for p in sorted(privileges.get(f"{m}/{f}", set())):
                pv = pv_index.get((m, f, p))
                if pv is not None:
                    ProfilePrivilege.objects.create(profile=profile, privilege=pv)
    after = tree_codes(profile_tree(profile))
    diff = {"added": sorted(after - before), "removed": sorted(before - after)}
    profile.save(update_fields=["updated_at"])
    invalidate(profile.company_id)
    from apps.audit.services import emit
    summary = ", ".join(["+" + c for c in diff["added"]][:20] + ["−" + c for c in diff["removed"]][:20])
    emit("ADMIN", "profils", "privileges_change", obj=profile,
         label=f"Privilèges modifiés · {profile.name}", diff=diff, params={"diff": summary}, security=True)
    return diff


def grant_full(profile, module_codes):
    """Accorde tous les privilèges des modules donnés (seed, profil ADMINISTRATEUR)."""
    tree = {"modules": list(module_codes), "functions": {}, "privileges": {}}
    for f in FunctionCatalog.objects.filter(module_code__in=module_codes, is_active=True).prefetch_related("privileges"):
        tree["functions"].setdefault(f.module_code, []).append(f.code)
        tree["privileges"][f"{f.module_code}/{f.code}"] = [p.code for p in f.privileges.all()]
    return tree


def effective_by_function(user):
    """« Voir les droits effectifs » : [(module, fonction, [libellés])]."""
    codes = effective(user)
    rows = []
    for m in ModuleCatalog.objects.all():
        for f in FunctionCatalog.objects.filter(module_code=m.code, is_active=True).prefetch_related("privileges"):
            labels = [p.label for p in f.privileges.all() if f"{m.code}.{f.code}.{p.code}" in codes]
            if labels:
                rows.append((m.display_name, f.label, labels))
    return rows


def menu_for(user):
    """Modules → fonctions que l'utilisateur peut au moins consulter (menus)."""
    codes = effective(user)
    out = {}
    for c in codes:
        m, f, _p = c.split(".")
        out.setdefault(m, set()).add(f)
    return out
