"""Coquille : module courant, menus filtrés par droits, écran courant, verrouillage."""
from django.conf import settings

from apps.ui.registry import ENTRIES, MENU_LABEL, MENUS, MODULES, URL_ALIASES


def _current(request):
    m = getattr(request, "resolver_match", None)
    if not m:
        return None
    name = f"{m.namespace}:{m.url_name}" if m.namespace else m.url_name
    name = URL_ALIASES.get(name, name)
    args = tuple(str(a) for a in (m.args or tuple(m.kwargs.values())))
    for e in ENTRIES:
        if e.url_name == name and (not e.url_args or tuple(e.url_args) == args[:len(e.url_args)]):
            return e
    for e in ENTRIES:  # écrans CRUD : <id>-list, <id>-new, …
        if e.url_name.endswith("-list") and name and name.startswith(e.url_name[:-5] + "-"):
            return e
    return None


def current_module(request, cur=None):
    if cur is not None:
        return cur.module
    if request.path_info.startswith("/transport/"):
        return "BOOKING"
    if request.path_info.startswith(("/rh/", "/paie/")):
        return "HRPAYROLL"
    if request.path_info.startswith("/comptabilite/"):
        return "ACCOUNTING"
    if request.path_info.startswith("/commerce/"):
        return "BUSINESS"
    return "ADMIN"


def shell(request):
    from apps.tenancy.context import current_scope
    scope = current_scope()
    if scope and scope.mode == "control":
        return {}
    user = getattr(request, "user", None)
    if user is None or not user.is_authenticated:
        return {}
    cur = _current(request)
    module = current_module(request, cur)
    menus, modules = [], []
    allowed = [e for e in ENTRIES if e.allowed(user)]
    for code, label in MODULES:
        first = next((e for e in allowed if e.module == code), None)
        if first is not None:
            modules.append({"code": code, "label": label, "url": first.url, "on": code == module})
    for m in MENUS:
        if m["module"] != module:
            continue
        subs = [e for e in allowed if e.menu == m["id"]]
        if not subs:
            continue
        items = [{"id": e.id, "title": e.title, "url": e.url, "on": cur is not None and cur.id == e.id} for e in subs]
        badge = 0
        if m["id"] == "secu" and user.has_priv("ADMIN.utilisateurs.read"):
            from apps.iam.models import User
            badge = User.objects.filter(company=user.company, status=User.LOCKED).count()
        menus.append({"id": m["id"], "label": m["label"], "items": items, "single": len(items) == 1,
                      "on": cur is not None and cur.menu == m["id"], "badge": badge, "first": items[0]["url"]})
    s = getattr(user.company, "settings", None)
    from apps.core.models import Notification
    unread = Notification.objects.filter(user=user, read_at__isnull=True).count()
    branch = getattr(request, "branch", None)
    return {
        "shell_menus": menus,
        "shell_modules": modules,
        "shell_module_label": dict(MODULES).get(module, module),
        "cur": cur,
        "cur_menu_label": MENU_LABEL.get(cur.menu) if cur else "",
        "cur_menu_first": next((m["first"] for m in menus if cur and m["id"] == cur.menu), "/"),
        "company_settings": s,
        "lock_seconds": (s.lock_after_minutes if s else 30) * 60,
        "unread_notifications": unread,
        "work_branch": branch,
        "user_branches": list(user.branches.filter(status="ACTIVE").order_by("code")) if user.branches.exists() else [],
        "agency_node": getattr(settings, "NODE_ROLE", "master") == "agency" and getattr(settings, "SYNC_ENABLED", False),
    }


def languages(request):
    """Langue de l'interface et sélecteur de la barre du haut."""
    from apps.ui import i18n
    lang = getattr(request, "ui_lang", i18n.SOURCE)
    module_ctx = "m-" + current_module(request).lower()
    p = i18n.LOCALE_DIR / f"{lang}.json"
    return {"ui_module_ctx": module_ctx, "ui_lang": lang, "ui_langs": i18n.LANGS, "i18n_v": int(p.stat().st_mtime) if p.exists() else 0}
