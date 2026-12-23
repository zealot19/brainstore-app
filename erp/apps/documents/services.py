"""templates.render(doc_type, context, branch, user) — rendu des documents.

Jinja2 « sandboxé » (pas d'accès fichiers/réseau, échappement automatique) ;
{{contenu}} est injecté tel quel (HTML déjà produit par le module appelant).
Résolution : modèles actifs du type, accessibles à l'utilisateur, l'agence
courante prime sur « toutes les agences », puis le plus récent.
"""
import base64
import logging
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit

from apps.tenancy import db as transaction
from django.db.models import Q
from django.utils import timezone
from jinja2 import TemplateSyntaxError, Undefined
from jinja2.sandbox import SandboxedEnvironment
from markupsafe import Markup, escape

from apps.audit.services import emit
from apps.core.errors import BusinessError
from apps.documents.models import DocumentTemplate, DocumentTemplateVersion

log = logging.getLogger(__name__)

VARIABLES = ["{{entreprise.nom}}", "{{entreprise.sigle}}", "{{entreprise.adresse}}", "{{entreprise.telephone}}",
             "{{entreprise.niu}}", "{{entreprise.rccm}}", "{{entreprise.siteweb}}", "{{entreprise.logo}}",
             "{{agence.nom}}", "{{agence.adresse}}", "{{agence.telephone}}", "{{utilisateur.nom}}",
             "{{date}}", "{{heure}}", "{{contenu}}"]

SAMPLE_CONTENT = ('<div style="border:1.5px dashed #bbb;border-radius:8px;padding:18px;text-align:center;color:#888;'
                  'font-size:11px">Zone {{contenu}} — remplie par le module à l\'impression</div>')


class _PreviewUndefined(Undefined):
    """En aperçu : variable inconnue surlignée."""
    def __str__(self):
        return str(Markup("<mark>{{%s}}</mark>") % escape(self._undefined_name or "?"))

    def __html__(self):
        return str(self)


class _ProdUndefined(Undefined):
    def __str__(self):
        log.warning("Variable de modèle inconnue : %s", self._undefined_name)
        return ""


def _money(v):
    try:
        return f"{round(float(v)):,}".replace(",", " ")
    except (TypeError, ValueError):
        return v


def _env(preview):
    env = SandboxedEnvironment(autoescape=True, undefined=_PreviewUndefined if preview else _ProdUndefined)
    env.filters["money"] = _money
    env.filters["upper"] = lambda v: str(v).upper()
    return env


class _DocumentHTML(HTMLParser):
    """Keep document formatting while excluding executable browser content."""
    tags = set("main article section header footer aside nav figure figcaption address time div span p br hr h1 h2 h3 h4 h5 h6 b strong i em u s small sup sub blockquote pre code mark "
               "table thead tbody tfoot tr th td caption colgroup col ul ol li dl dt dd img a style svg path rect circle g line polygon polyline ellipse text".split())

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.parts = []
        self.blocked = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "iframe", "object", "embed", "math"):
            self.blocked += 1
            return
        if self.blocked or tag not in self.tags:
            return
        safe = []
        for name, value in attrs:
            if name.startswith("on") or name in ("srcdoc", "formaction", "action"):
                continue
            if name in ("href", "src", "xlink:href"):
                url = re.sub(r"[\x00-\x20]", "", value or "")
                scheme = urlsplit(url).scheme.lower()
                if scheme not in ("", "http", "https", "mailto", "tel") and not (
                        tag == "img" and name == "src" and re.match(r"^data:image/(png|jpeg|gif|webp);base64,", url, re.I)):
                    continue
            safe.append(f' {name}="{escape(value or "")}"')
        self.parts.append(f'<{tag}{"".join(safe)}>')

    def handle_endtag(self, tag):
        if tag in ("script", "iframe", "object", "embed", "math"):
            self.blocked = max(0, self.blocked - 1)
        elif not self.blocked and tag in self.tags:
            self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.blocked:
            self.parts.append(data)

    def handle_entityref(self, name):
        if not self.blocked:
            self.parts.append(f"&{name};")

    def handle_charref(self, name):
        if not self.blocked:
            self.parts.append(f"&#{name};")


def _clean(src):
    parser = _DocumentHTML()
    parser.feed(src or "")
    parser.close()
    return "".join(parser.parts)


def company_context(company, branch=None, user=None):
    s = company.settings
    logo = ""
    if s.logo:
        try:
            with s.logo.open("rb") as f:
                logo = "data:image/png;base64," + base64.b64encode(f.read()).decode()
        except Exception:
            logo = ""
    now = timezone.localtime()
    return {
        "entreprise": {"nom": s.legal_name or s.name, "sigle": s.short_name, "adresse": s.full_address,
                       "telephone": s.phone, "niu": s.niu, "rccm": s.rccm, "siteweb": s.website,
                       "logo": Markup(logo) if logo else ""},
        "agence": {"nom": getattr(branch, "name", ""), "adresse": getattr(branch, "address", ""),
                   "telephone": getattr(branch, "phone", "")},
        "utilisateur": {"nom": (getattr(user, "full_name", "") or "").upper()},
        "date": now.strftime("%d/%m/%Y"), "heure": now.strftime("%H:%M"),
    }


def check_syntax(source):
    try:
        _env(True).parse(source or "")
    except TemplateSyntaxError as e:
        raise BusinessError("TEMPLATE_SYNTAX", field="source", l=e.lineno, detail=e.message)


def render_source(source, ctx, preview=False):
    env = _env(preview)
    try:
        return _clean(env.from_string(source or "").render(**ctx))
    except TemplateSyntaxError as e:
        if preview:
            return str(Markup('<div class="tpl-err">Erreur ligne %s : %s</div>') % (e.lineno, e.message))
        raise BusinessError("TEMPLATE_SYNTAX", l=e.lineno, detail=e.message)
    except Exception as e:  # sandbox (SecurityError) ou autre
        if preview:
            return str(Markup('<div class="tpl-err">%s</div>') % str(e))
        raise


def compose(tpl: DocumentTemplate, ctx, preview=False, source=None):
    """HTML final = en-tête + corps + pied dans la boîte de page."""
    for related in (tpl.header_template,tpl.footer_template):
        if related and related.company_id != tpl.company_id:
            raise BusinessError('FORBIDDEN')
    parts = []
    if tpl.header_template_id and tpl.header_template_id != tpl.pk:
        parts.append(render_source(tpl.header_template.source, ctx, preview))
    parts.append(render_source(tpl.source if source is None else source, ctx, preview))
    if tpl.footer_template_id and tpl.footer_template_id != tpl.pk:
        parts.append(render_source(tpl.footer_template.source, ctx, preview))
    return "\n".join(parts)


def preview(tpl, user, branch=None, source=None):
    ctx = company_context(tpl.company, branch or tpl.branch, user)
    ctx["contenu"] = Markup(SAMPLE_CONTENT)
    return compose(tpl, ctx, preview=True, source=source)


def resolve(company, doc_type, branch=None, user=None, module_code=None):
    qs = DocumentTemplate.objects.filter(company=company, doc_type=doc_type, is_active=True)
    if module_code is not None:
        qs = qs.filter(module_code=module_code)
    if user is not None:
        qs = qs.filter(Q(users__isnull=True) | Q(users=user)).distinct()
    cands = list(qs.order_by("-updated_at"))
    if branch is not None:
        own = [t for t in cands if t.branch_id == branch.pk]
        if own:
            return own[0]
    generic = [t for t in cands if t.branch_id is None]
    return (generic or [None])[0]


def render(company, doc_type, contenu="", branch=None, user=None, extra=None):
    """Point d'entrée des autres modules : renvoie le HTML complet du document."""
    tpl = resolve(company, doc_type, branch, user)
    if tpl is None:
        raise BusinessError("PACKAGE_INVALID", detail=f"aucun modèle actif pour {doc_type}")
    ctx = company_context(company, branch, user)
    ctx.update(extra or {})
    ctx["contenu"] = Markup(contenu)
    return tpl, compose(tpl, ctx)


@transaction.atomic
def save_source(tpl, source, user, activate=False):
    check_syntax(source)
    tpl.source = source
    if activate:
        tpl.is_active = True  # a new HTML layout becomes the document only once it is saved (QA DEF-22)
    tpl.current_version = (tpl.current_version or 0) + 1
    tpl.save()
    DocumentTemplateVersion.objects.create(template=tpl, version=tpl.current_version, source=source,
                                           params=tpl.params, user=user)
    emit("ADMIN", "modeles", "edit", obj=tpl, label=f"Fichier du modèle modifié · {tpl.label}",
         params={"version": tpl.current_version})
    return tpl


def restore_version(tpl, version, user):
    v = tpl.versions.filter(version=version).first()
    if v is None:
        raise BusinessError("PACKAGE_INVALID", detail="version introuvable")
    return save_source(tpl, v.source, user)


def doc_types_for(module_code):
    from apps.plateforme import manifests
    from apps.documents.layouts import LAYOUTS
    return list(dict.fromkeys(list((manifests.get(module_code) or {}).get("document_types", []))+
        [spec.doc_type for spec in LAYOUTS.values() if spec.module==module_code]))


def deletable(tpl):
    if DocumentTemplate.objects.filter(Q(header_template=tpl) | Q(footer_template=tpl)).exclude(pk=tpl.pk).exists():
        return False, "Utilisé comme en-tête ou pied de page par d'autres modèles"
    from apps.documents.layouts import layout_for_type
    if layout_for_type(tpl.doc_type) is not None:
        return True, ""  # deleting an HTML layout returns to the standard document (QA DEF-22)
    same = DocumentTemplate.objects.filter(company=tpl.company, doc_type=tpl.doc_type, is_active=True).exclude(pk=tpl.pk)
    if not same.exists() and tpl.doc_type in doc_types_for(tpl.module_code):
        from apps.plateforme.models import InstalledModule
        if InstalledModule.objects.filter(company=tpl.company, code=tpl.module_code).exclude(
                status=InstalledModule.UNINSTALLED).exists():
            return False, "Dernier modèle de ce type pour un module installé"
    return True, ""


@transaction.atomic
def save_template(tpl, is_new, user):
    if tpl.doc_type not in doc_types_for(tpl.module_code):
        raise BusinessError("PACKAGE_INVALID", detail=f"type {tpl.doc_type} inconnu du module {tpl.module_code}")
    if is_new and tpl.copied_from_id and not tpl.source:
        src = tpl.copied_from
        tpl.source = src.source
    check_syntax(tpl.source)
    tpl.save()
    if is_new:
        DocumentTemplateVersion.objects.create(template=tpl, version=1, source=tpl.source, params=tpl.params, user=user)
    emit("ADMIN", "modeles", "create" if is_new else "edit", obj=tpl, label=f"Modèle {tpl.label}")
    return tpl
