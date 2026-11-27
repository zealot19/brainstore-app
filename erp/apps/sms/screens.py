"""G-Booking › Communication : historique, modèles, listes de diffusion."""
from django import forms
from django.urls import reverse

from apps.core.errors import BusinessError
from apps.sms import services as svc
from apps.sms.models import VARIABLES, SmsList, SmsMessage, SmsTemplate
from apps.transport.screens import BkScreen
from apps.transport.services import bk_emit
from apps.ui.crud import Action, Col, Transition
from apps.ui.forms import UiForm


class MessageForm(UiForm):
    ui = {"to_name": {"span": 3}, "to_phone": {"span": 3}, "body": {"span": 6}}

    class Meta:
        model = SmsMessage
        fields = ["to_name", "to_phone", "body"]


class HistoryScreen(BkScreen):
    id, menu, title, base, function = "bk-sms", "com", "Historique SMS", "transport/communication/historique", "sms"
    model, form_class = SmsMessage, MessageForm
    can_create = can_edit = can_duplicate = False
    status_field = "status"
    status_styles = {"QUEUED": "out", "SENT": "solid", "FAILED": "dash"}
    search_fields = ["to_phone", "to_name", "body", "source_ref"]
    columns = [Col("queued_at", "Date", "datetime", sort="queued_at"), Col("to_name", "Destinataire", sort="to_name"),
               Col("to_phone", "Téléphone"), Col("body", "Message", "wrap"), Col("segments", "SMS", "num"),
               Col("kind", "Origine", "chip", value=lambda o: "Auto" if o.is_auto else "Manuel"),
               Col("error", "Motif", value=lambda o: o.error or "—"), Col("status", "Statut", "status")]
    transitions = [Transition("retry", "Renvoyer", "refresh", ["FAILED"], lambda o, n, r: svc.retry(o), ".send")]
    toolbar = [Action("new", "Nouvel envoi", "send", "link", lambda s, o: reverse("sms:send"), priv=".send")]

    def get_queryset(self, request):
        return SmsMessage.objects.filter(company=request.company, is_deleted=False)

    def label(self, o):
        return f"SMS · {o.to_phone}"

    def can_delete(self, o):
        return False, "L'historique SMS est conservé"


class TemplateForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "auto_event": {"span": 3}, "status": {"span": 3, "kind": "seg"},
          "body": {"span": 6}}

    class Meta:
        model = SmsTemplate
        fields = ["code", "label", "auto_event", "status", "body"]
        widgets = {"body": forms.Textarea(attrs={"rows": 4, "data-sms-count": "1"})}

    def clean_body(self):
        b = self.cleaned_data.get("body", "")
        try:
            svc.check_variables(b)
        except BusinessError as e:
            raise forms.ValidationError(e.message)
        return b


class TemplateScreen(BkScreen):
    id, menu, title, base, function = "bk-smstpl", "com", "SMS prédéfinis", "transport/communication/modeles", "sms"
    model, form_class = SmsTemplate, TemplateForm
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["code", "label", "body"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("auto_event", "Déclencheur", "chip"), Col("body", "Message", "wrap"),
               Col("seg", "SMS", "num", value=lambda o: svc.segments(o.body)), Col("status", "Statut", "status")]
    subtitle = "Variables : " + " ".join("{" + v + "}" for v in VARIABLES)

    def code(self, priv):
        return "BOOKING.sms.templates" if priv in (".create", ".edit", ".delete") else super().code(priv)

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.code = o.code.upper()
        if is_new:
            o.company = request.company
        self.check_code(request, o, SmsTemplate)
        if o.auto_event != "NONE" and o.status == "ACTIVE":
            # un seul modèle actif par événement automatique
            SmsTemplate.objects.filter(company=o.company, auto_event=o.auto_event, status="ACTIVE").exclude(pk=o.pk) \
                .update(status="INACTIVE")
        o.save()
        bk_emit("sms", "create" if is_new else "edit", obj=o, label=f"Modèle SMS {o.code}")
        return o


class ListForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "type": {"span": 3}, "status": {"span": 3, "kind": "seg"},
          "period_field": {"span": 2}, "date_from": {"span": 2}, "date_to": {"span": 2},
          "min_points": {"span": 6, "show_if": "type=CUSTOMERS"}, "contacts_text": {"span": 6, "show_if": "type=MANUAL", "req_if": True}}

    class Meta:
        model = SmsList
        fields = ["code", "label", "type", "status", "period_field", "date_from", "date_to", "min_points", "contacts_text"]
        widgets = {"date_from": forms.DateInput(attrs={"type": "date"}), "date_to": forms.DateInput(attrs={"type": "date"}),
                   "contacts_text": forms.Textarea(attrs={"rows": 5})}

    def clean(self):
        d = super().clean()
        if d.get("date_from") and d.get("date_to") and d["date_to"] < d["date_from"]:
            self.add_error("date_to", "La fin doit suivre le début")
        if d.get("type") == "MANUAL" and not (d.get("contacts_text") or "").strip():
            self.add_error("contacts_text", "Ce champ est requis")
        return d


class ListScreen(BkScreen):
    id, menu, title, base, function = "bk-smslistes", "com", "Listes de diffusion", "transport/communication/listes", "sms"
    model, form_class = SmsList, ListForm
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"), Col("type", "Type", "chip"),
               Col("period_field", "Période"), Col("n", "Contacts", "num", value=lambda o: len(svc.list_contacts(o))),
               Col("status", "Statut", "status")]
    row_actions = [Action("send", "Envoyer à cette liste", "send", "link", lambda s, o: reverse("sms:send") + f"?list={o.pk}",
                          priv=".send")]

    def code(self, priv):
        return "BOOKING.sms.lists" if priv in (".create", ".edit", ".delete") else super().code(priv)

    def label(self, o):
        return o.label

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.code = o.code.upper()
        if is_new:
            o.company = request.company
        self.check_code(request, o, SmsList)
        o.save()
        bk_emit("sms", "create" if is_new else "edit", obj=o, label=f"Liste {o.code}")
        return o


SCREENS = [HistoryScreen(), TemplateScreen(), ListScreen()]
