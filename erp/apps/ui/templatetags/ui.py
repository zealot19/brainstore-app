"""Balises de l'interface : icônes SVG (mêmes tracés que le prototype), formats
français (montants, dates), pastilles de statut et rendu des champs de formulaire."""
import json

from django import forms, template
from django.utils import timezone
from django.utils.html import conditional_escape, format_html, mark_safe

register = template.Library()


@register.filter
def module_name(code):
    from apps.core.module_names import module_label
    return module_label(code)

P = {
    "plus": "M12 5v14M5 12h14", "search": "M11 19a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM21 21l-4.3-4.3",
    "edit": "M4 20h4L19 9l-4-4L4 16v4zM14 6l4 4", "trash": "M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3",
    "more": "M5 12h.01M12 12h.01M19 12h.01", "check": "M5 12l5 5 9-11", "x": "M6 6l12 12M18 6L6 18",
    "undo": "M9 14L4 9l5-5M4 9h10a6 6 0 0 1 0 12h-3", "play": "M7 4l13 8-13 8V4z", "pause": "M8 5v14M16 5v14",
    "stop": "M6 6h12v12H6z", "doc": "M7 3h7l5 5v13H7zM14 3v5h5M10 13h6M10 17h6",
    "clip": "M21 11l-8.5 8.5a5 5 0 0 1-7-7L14 4a3.5 3.5 0 0 1 5 5l-8.5 8.5a2 2 0 0 1-3-3L15 7",
    "clock": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2", "user": "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0",
    "list": "M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01",
    "sliders": "M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M1 14h6M9 8h6M17 16h6", "bolt": "M13 2L4 14h7l-1 8 9-12h-7l1-8z",
    "lock": "M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4", "unlock": "M6 11h12v10H6zM8 11V7a4 4 0 0 1 7.5-2",
    "sun": "M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4",
    "moon": "M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z", "spark": "M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2 2-6z",
    "chev": "M9 6l6 6-6 6", "arrow": "M5 12h14M13 6l6 6-6 6",
    "bell": "M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0",
    "cal": "M4 5h16v16H4zM4 10h16M9 3v4M15 3v4", "grid": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z",
    "down": "M12 4v12M6 10l6 6 6-6M4 20h16", "copy": "M9 9h11v11H9zM5 15H4V4h11v1",
    "refresh": "M20 11a8 8 0 0 0-14.9-3M4 4v4h4M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4",
    "eye": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
    "left": "M15 6l-6 6 6 6", "right": "M9 6l6 6-6 6", "dleft": "M18 6l-6 6 6 6M11 6l-6 6 6 6", "dright": "M6 6l6 6-6 6M13 6l6 6-6 6",
    "users": "M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM2 21a7 7 0 0 1 14 0M17 3a4 4 0 0 1 0 8M22 21a7 7 0 0 0-5-6.7",
    "wand": "M15 4V2M15 10V8M11 6H9M21 6h-2M3 21l12-12", "code": "M8 6l-6 6 6 6M16 6l6 6-6 6",
    "key": "M15 7a4 4 0 1 1-3.9 5H3v3h3v3h3v-3h2.1A4 4 0 0 1 15 7zM16 10h.01", "up": "M12 20V8M6 14l6-6 6 6M4 4h16",
    "mail": "M4 6h16v12H4zM4 7l8 6 8-6", "server": "M4 4h16v6H4zM4 14h16v6H4zM8 7h.01M8 17h.01",
    "shield": "M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z", "hdd": "M3 12h18l-2-7H5zM3 12v6h18v-6M7 15h.01",
    "send": "M22 2L11 13M22 2l-7 20-4-9-9-4z", "inbox": "M3 13h5l2 3h4l2-3h5M5 5h14l2 8v6H3v-6z",
    "box": "M3 7l9-4 9 4-9 4zM3 7v10l9 4 9-4V7M12 11v10", "logout": "M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10",
    "info": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8h.01",
    "bus": "M5 17V6a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v11M5 17h14M5 11h14M7 17v3M17 17v3M8 14h.01M16 14h.01",
    "case": "M4 8h16v11H4zM9 8V5h6v3M9 12h6", "cash": "M3 7h18v10H3zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM6 10v.01M18 14v.01",
    "door": "M6 3h12v18H6zM14 12h.01", "gift": "M4 11h16v9H4zM3 7h18v4H3zM12 7v13M12 7c-2-4-6-3-5 0M12 7c2-4 6-3 5 0",
    "swap": "M7 4L3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7",
    "ticket": "M3 8a2 2 0 0 0 0 4v0a2 2 0 0 1 0 4v2h18v-2a2 2 0 0 1 0-4 2 2 0 0 0 0-4V6H3zM14 6v12",
    "wheel": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3.5 10h5.6M14.9 10h5.6M12 15v6",
    "chart": "M4 20V10M10 20V4M16 20v-7M22 20H2",
    "scale": "M12 3v18M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0zM8 21h8",
    "bank": "M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18M12 3l9 5H3z", "eye-menu": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z",
}
MENU_ICON = {"dash": "grid", "conf": "sliders", "secu": "lock", "mail": "mail", "surv": "eye", "perso": "user",
             "t-dash": "grid", "t-conf": "sliders", "voy": "bus", "bil": "ticket", "bag": "case", "col": "box", "tres": "cash",
             "com": "mail", "stat": "chart", "hr-dash": "grid", "hr-conf": "sliders", "hr-rh": "users", "hr-paie": "cash",
             "hr-rap": "chart", "acc-dash": "grid", "acc-conf": "sliders", "acc-saisie": "edit", "acc-etats": "doc",
             "biz-dash": "grid", "biz-param": "sliders", "biz-part": "users", "biz-tres": "cash", "biz-art": "list", "biz-stock": "box",
             "biz-achat": "down", "biz-vente": "up", "biz-abo": "refresh", "biz-pdv": "ticket", "biz-od": "swap", "biz-regl": "check",
             "biz-stat": "chart"}


@register.simple_tag
def ic(name, cls="", style=""):
    d = P.get(MENU_ICON.get(name, name), P["spark"])
    return format_html('<svg class="{}" {} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
                       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>',
                       cls, mark_safe(f'style="{conditional_escape(style)}"') if style else "", d)


@register.filter
def money(v):
    try:
        return f"{round(float(v)):,}".replace(",", " ")
    except (TypeError, ValueError):
        return "—"


@register.filter
def frnum(v, digits=None):
    """Nombre au format français (virgule décimale)."""
    if v in (None, ""):
        return "—"
    try:
        f = float(v)
    except (TypeError, ValueError):
        return v
    if digits is not None and int(digits) < 0:  # comme floatformat:"-n" : au plus n décimales, sans zéros inutiles
        s = f"{round(f, -int(digits)):,.{-int(digits)}f}".rstrip("0").rstrip(".")
    elif digits is not None:
        s = f"{f:,.{int(digits)}f}"
    else:
        s = (f"{f:,.6f}".rstrip("0").rstrip(".")) if f != int(f) else f"{int(f):,}"
    return s.replace(",", " ").replace(".", ",")


MOIS_C = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre",
        "décembre"]
JOURS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


@register.filter
def fdate(v):
    """18 nov. 2026"""
    if not v:
        return "—"
    if hasattr(v, "tzinfo") and getattr(v, "hour", None) is not None and timezone.is_aware(v):
        v = timezone.localtime(v)
    return f"{v.day:02d} {MOIS_C[v.month - 1]} {v.year}"


@register.filter
def fdt(v):
    """18 nov. 2026 · 09:12"""
    if not v:
        return "—"
    if timezone.is_aware(v):
        v = timezone.localtime(v)
    return f"{v.day:02d} {MOIS_C[v.month - 1]} {v.year} · {v:%H:%M}"


@register.filter
def fday(v):
    """Mercredi 18 novembre 2026"""
    if not v:
        return ""
    return f"{JOURS[v.weekday()].capitalize()} {v.day} {MOIS[v.month - 1]} {v.year}"


@register.filter
def fdaymonth(v):
    if not v:
        return "—"
    if hasattr(v, "hour") and timezone.is_aware(v):
        v = timezone.localtime(v)
    return f"{v.day} {MOIS_C[v.month - 1]}"


@register.filter
def mois(m):
    return MOIS[int(m) - 1].capitalize()


@register.filter
def mb(v, digits=1):
    try:
        return f"{float(v) / 1048576:.{int(digits)}f}".replace(".", ",")
    except (TypeError, ValueError):
        return "0"


@register.simple_tag
def pill(value, label, styles=None):
    style = (styles or {}).get(value, "out")
    return format_html('<span class="st st-{}">{}</span>', style, label)


@register.filter
def jsonattr(v):
    return (json.dumps(v, ensure_ascii=False, default=str)
            .replace("&", "\\u0026").replace("<", "\\u003C").replace(">", "\\u003E"))


@register.filter
def get(d, k):
    try:
        return d.get(k)
    except AttributeError:
        return None


@register.filter
def initials(s):
    parts = [p for p in str(s or "?").split() if p][:2]
    return "".join(p[0] for p in parts).upper() or "?"


def help_text_default(hint):
    return hint.get("help")


# ─── Champs de formulaire (balisage identique au prototype) ─────────────────
def _hint(form, name):
    return getattr(form, "ui", {}).get(name, {})


def _kind(bf, hint):
    if hint.get("kind"):
        return hint["kind"]
    w = bf.field.widget
    if isinstance(w, forms.PasswordInput):
        return "password"
    if isinstance(w, forms.Textarea):
        return "textarea"
    if isinstance(w, forms.CheckboxInput):
        return "toggle"
    if isinstance(w, (forms.SelectMultiple, forms.CheckboxSelectMultiple)):
        return "chips"
    if isinstance(w, forms.Select):
        return "select"
    if isinstance(w, forms.DateInput):
        return "date"
    if isinstance(w, forms.TimeInput):
        return "time"
    if isinstance(w, forms.EmailInput):
        return "email"
    if isinstance(w, (forms.NumberInput,)) or isinstance(bf.field, (forms.IntegerField, forms.DecimalField, forms.FloatField)):
        return "number"
    if isinstance(w, forms.ClearableFileInput) or isinstance(w, forms.FileInput):
        return "file"
    return "text"


def _str(v):
    return "" if v is None else str(v)


@register.simple_tag
def field(bf, span=None):
    form = bf.form
    hint = _hint(form, bf.name)
    kind = _kind(bf, hint)
    span = span or hint.get("span", 3)
    fid = f"f-{bf.name}"
    err = bf.errors[0] if bf.errors else ""
    req = (bf.field.required or hint.get("req")) and kind not in ("toggle", "seg", "chips")
    req_if = hint.get("req_if")
    if req_if is True:  # obligatoire dès que le champ est affiché
        req_if = hint.get("show_if")
    if req_if and not req:
        star = format_html(' <span class="req" data-req-if="{}">*</span>', req_if)
    else:
        star = mark_safe(' <span class="req">*</span>') if req else ""
    label = format_html('<label for="{}">{}{}</label>', fid, bf.label, star)
    val = bf.value()
    ecls = " err" if err else ""
    data_req = mark_safe(' data-req="1"') if req else ""
    if kind == "select":
        opts = []
        for v, lab in bf.field.choices:
            sel = " selected" if _str(v) == _str(val) else ""
            opts.append(format_html('<option value="{}"{}>{}</option>', _str(v), sel, lab))
        inp = format_html('<select class="in{}" id="{}" name="{}"{}{}>{}</select>', ecls, fid, bf.html_name, data_req,
                          mark_safe(" disabled" if bf.field.disabled else ""), mark_safe("".join(opts)))
    elif kind == "seg":
        btns = [format_html('<button type="button" style="flex:1;height:100%" class="{}" data-v="{}">{}</button>',
                            "on" if _str(v) == _str(val) else "", _str(v), lab)
                for v, lab in bf.field.choices if _str(v) != ""]
        inp = format_html('<div class="seg" style="height:42px;align-items:center;padding:3px" id="{}" data-seg="{}">{}</div>'
                          '<input type="hidden" name="{}" value="{}">', fid, bf.html_name, mark_safe("".join(btns)),
                          bf.html_name, _str(val))
    elif kind == "toggle":
        on = bool(val) and val not in ("False", "false", "0")
        inp = format_html('<label class="tg" for="{}"><span data-tg-label>{}</span><input type="checkbox" class="sw" '
                          'id="{}" name="{}" value="on"{}></label>', fid, "Oui" if on else "Non", fid, bf.html_name,
                          " checked" if on else "")
    elif kind == "chips":
        cur = {_str(x) for x in (val or [])}
        btns, boxes = [], []
        for v, lab in bf.field.choices:
            v = _str(getattr(v, "value", v))
            on = v in cur
            btns.append(format_html('<button type="button" class="{}" data-v="{}">{}</button>', "on" if on else "", v, lab))
            boxes.append(format_html('<input type="checkbox" hidden name="{}" value="{}"{}>', bf.html_name, v,
                                     " checked" if on else ""))
        inp = format_html('<div class="chips" id="{}" data-chips="{}">{}</div>{}', fid, bf.html_name,
                          mark_safe("".join(btns)), mark_safe("".join(boxes)))
    elif kind == "mapping":
        rows = []
        for col, champ, tr in getattr(form, "lines", []):
            rows.append(format_html(
                '<div class="mapline"><input class="in" name="map_col" value="{}" aria-label="Colonne du fichier">'
                '<span class="tiny">→</span><input class="in mono" name="map_field" value="{}" aria-label="Champ cible">'
                '<input class="in mono tr" name="map_tr" value="{}" placeholder="transformation" aria-label="Transformation">'
                '<button type="button" class="icon-btn" data-rm aria-label="Retirer">{}</button></div>', col, champ, tr or "", ic("x")))
        inp = format_html('<div id="{}" data-mapping style="display:flex;flex-direction:column;gap:6px"><div data-map-lines '
                          'style="display:flex;flex-direction:column;gap:6px">{}</div><div style="display:flex;gap:8px;'
                          'flex-wrap:wrap"><button type="button" class="btn btn-s btn-sm" data-map-add>{}Ajouter</button>'
                          '<button type="button" class="btn btn-o btn-sm" data-map-gen>{}Générer depuis les en-têtes</button>'
                          '</div></div>', fid, mark_safe("".join(rows)), ic("plus"), ic("wand"))
        if not help_text_default(hint):
            hint = dict(hint, help="Vide = colonne → table.colonne. Transformations : date:DD/MM/YYYY, upper, map:M=MASCULIN,F=FEMININ")
    elif kind in ("textarea", "code"):
        rows = hint.get("rows", 7 if kind == "code" else 3)
        cls = "in mono" if kind == "code" else "in"
        inp = format_html('<textarea class="{}{}" id="{}" name="{}" rows="{}" spellcheck="{}"{}>{}</textarea>', cls, ecls,
                          fid, bf.html_name, rows, "false" if kind == "code" else "true", data_req, _str(val))
    elif kind == "password":
        inp = format_html('<input class="in{}" id="{}" name="{}" type="password" autocomplete="{}" value="">',
                          ecls, fid, bf.html_name, bf.field.widget.attrs.get("autocomplete", "new-password"))
    elif kind == "file":
        inp = format_html('<input class="in" id="{}" name="{}" type="file" style="padding-top:9px"{}>', fid, bf.html_name,
                          mark_safe(f' accept="{hint["accept"]}"') if hint.get("accept") else "")
    else:
        typ = {"date": "date", "time": "time", "email": "email"}.get(kind, "text")
        if kind == "date" and val and hasattr(val, "isoformat"):
            val = val.isoformat()
        if kind == "time" and val and hasattr(val, "strftime"):
            val = val.strftime("%H:%M")
        extra = ' inputmode="decimal"' if kind == "number" else ""
        if hint.get("upper"):
            extra += ' style="text-transform:uppercase"'
        if hint.get("placeholder"):
            extra += f' placeholder="{conditional_escape(hint["placeholder"])}"'
        for key, value in bf.field.widget.attrs.items():
            if key.startswith("data-") or key == "autocomplete":
                extra += f' {key}="{conditional_escape(value)}"'
        i = format_html('<input class="in{}{}" id="{}" name="{}" type="{}" value="{}"{}{}>', ecls,
                        " num" if kind == "number" else "", fid, bf.html_name, typ, _str(val), mark_safe(extra), data_req)
        inp = format_html('<div class="unit">{}<em>{}</em></div>', i, hint["unit"]) if hint.get("unit") else i
    help_ = hint.get("help") or bf.help_text
    foot = format_html('<div class="ferr">{}</div>', err) if err else (format_html('<div class="fh">{}</div>', help_) if help_ else "")
    show = format_html(' data-show-if="{}"', hint["show_if"]) if hint.get("show_if") else ""
    return format_html('<div class="f s{}"{}>{}{}{}</div>', span, show, label, inp, foot)


@register.simple_tag
def display(bf):
    """Valeur lisible d'un champ (fiche Détail)."""
    hint = _hint(bf.form, bf.name)
    kind = _kind(bf, hint)
    val = bf.initial if bf.form.is_bound is False else bf.value()
    if kind == "password":
        return "••••••••" if val else "—"
    if kind == "toggle":
        return "Oui" if val else "Non"
    if kind == "chips":
        cur = {_str(getattr(x, "pk", x)) for x in (val or [])}
        labs = [lab for v, lab in bf.field.choices if _str(getattr(v, "value", v)) in cur]
        return mark_safe(" ".join(format_html('<span class="chip">{}</span>', l) for l in labs)) if labs else "—"
    if kind in ("select", "seg"):
        for v, lab in bf.field.choices:
            if _str(getattr(v, "value", v)) == _str(val):
                return lab or "—"
        return "—"
    if kind == "code":
        return format_html('<pre class="code">{}</pre>', _str(val))
    if kind == "date" and val:
        return fdate(val)
    if val in (None, ""):
        return "—"
    return format_html("{}{}", _str(val), f" {hint['unit']}" if hint.get("unit") else "")


@register.filter
def attach_type(obj):
    return obj._meta.label_lower


@register.filter
def has(user, code):
    """{% if request.user|has:"ADMIN.utilisateurs.create" %}"""
    return bool(getattr(user, "is_authenticated", False) and user.has_priv(code))


@register.filter
def split_pairs(s):
    """"a|A,b|B" -> [("a","A"),("b","B")] (petits segments statiques dans les gabarits)."""
    return [tuple(x.split("|", 1)) for x in s.split(",")]


@register.filter
def split_words(s):
    return str(s).split()


@register.simple_tag
def qr(text, size=96):
    """QR code réel (SVG) pour billets, étiquettes et reçus (lecture à l'embarquement / au retrait)."""
    import io
    import qrcode
    import qrcode.image.svg
    img = qrcode.make(str(text), image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    buf = io.BytesIO()
    img.save(buf)
    svg = buf.getvalue().decode()
    svg = svg[svg.index("<svg"):].replace("<svg ", f'<svg width="{size}" height="{size}" role="img" aria-label="QR code" ', 1)
    return mark_safe(svg)


@register.simple_tag(takes_context=True)
def qs(context, **kw):
    """Lien vers la page courante en modifiant quelques paramètres : {% qs trip=t.pk seat="" %}"""
    q = context["request"].GET.copy()
    for k, v in kw.items():
        if v in ("", None):
            q.pop(k, None)
        else:
            q[k] = str(v)
    return "?" + q.urlencode()


@register.simple_tag
def asset_v(path):
    """Jeton de version d'un fichier statique (date de modification) : le navigateur recharge la
    feuille de style / le script dès qu'ils changent, sans vider son cache."""
    from django.contrib.staticfiles import finders
    import os
    f = finders.find(path)
    return int(os.path.getmtime(f)) if f else 0


@register.filter
def smart(v):
    """Montant entier → « 1 234 », sinon texte tel quel (encarts calculés)."""
    from decimal import Decimal
    if isinstance(v, bool) or v is None:
        return "" if v is None else ("Oui" if v else "Non")
    if isinstance(v, int) or (isinstance(v, Decimal) and v == v.to_integral_value()):
        return money(int(v))
    if isinstance(v, (float, Decimal)):
        return f"{v:.1f}".replace(".", ",")
    return v


@register.filter(name="company_url")
def company_url(value):
    from apps.tenancy.urls import scoped_url
    return scoped_url(value)
