"""Applique les langues à chaque réponse : interface = langue de l'utilisateur ; documents = langue de la société."""
import json

from django.utils import translation

from apps.ui import i18n

LOCALES = {"fr": "fr-FR", "en": "en-GB"}


def ui_language(request):
    u = getattr(request, "user", None)
    if u is not None and u.is_authenticated:
        adopt_login_choice(request)
        return i18n.norm(getattr(u, "language", ""))
    if request.session.get("ui_lang"):
        return i18n.norm(request.session["ui_lang"])
    return doc_language(request)


def adopt_login_choice(request):
    """La langue choisie sur l'écran de connexion devient celle de l'utilisateur qui se connecte."""
    u = getattr(request, "user", None)
    chosen = request.session.pop("ui_lang_login", None) if u is not None and u.is_authenticated else None
    if chosen and i18n.norm(chosen) != i18n.norm(u.language):
        u.language = LOCALES[i18n.norm(chosen)]
        u.save(update_fields=["language"])


def doc_language(request):
    s = getattr(getattr(request, "company", None), "settings", None)
    if s is None:
        from apps.core.models import CompanySettings
        s = CompanySettings.objects.first()
    return i18n.norm(getattr(s, "default_language", ""))


class LanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        ui = ui_language(request)
        request.ui_lang = ui
        with translation.override(ui):
            return self._respond(request, ui)

    def _respond(self, request, ui):
        response = self.get_response(request)
        adopt_login_choice(request)  # connexion réussie pendant cette requête
        if getattr(response, "streaming", False):
            from apps.tenancy.streams import bind_stream_response
            return bind_stream_response(response)
        if response.status_code in (204, 304):
            return response
        ctype = response.get("Content-Type", "")
        doc = doc_language(request) if ("text/html" in ctype or "text/csv" in ctype) else ui
        t_ui, t_doc = i18n.catalog(ui), i18n.catalog(doc)
        if "text/html" in ctype and (t_ui or t_doc):
            body = response.content.decode(response.charset or "utf-8")
            body = body.replace('<html lang="fr">', f'<html lang="{ui}">', 1)
            from apps.ui.context_processors import current_module
            ctx = ("m-" + current_module(request).lower(),)
            response.content = i18n.translate_html(body, t_ui, t_doc, ctx).encode("utf-8")
            if response.has_header("Content-Length"):
                response["Content-Length"] = str(len(response.content))
        elif "text/csv" in ctype and t_doc:  # export = document : langue des documents
            response.content = i18n.translate_csv(response.content.decode("utf-8-sig"), t_doc).encode("utf-8-sig")
        elif "application/json" in ctype and t_ui:
            try:
                data = json.loads(response.content)
            except ValueError:
                return response
            if isinstance(data, dict):
                response.content = json.dumps(i18n.translate_json(data, t_ui), ensure_ascii=False).encode("utf-8")
        return response
