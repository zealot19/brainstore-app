"""G-Booking › Trésorerie : journaux de vente, demandes d'explication, opérations, caisses et banques."""
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path, reverse

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.fleet.models import Partner, Vehicle
from apps.transport.models import OperationType
from apps.transport.screens import BkScreen
from apps.transport.scope import scope
from apps.transport.services import bk_emit, next_number
from apps.treasury import services as svc
from apps.treasury.models import DENOMINATIONS, OTHER_VALUES, CashSession, ExplanationRequest, Operation, Payment, Treasury
from apps.trips.models import Trip
from apps.ui.crud import Action, Col, Transition, is_fetch
from apps.ui.forms import UiForm

User = get_user_model()


# ─── Journaux de vente ──────────────────────────────────────────────────────
class SessionForm(UiForm):
    ui = {"observation": {"span": 6}}

    class Meta:
        model = CashSession
        fields = ["observation"]
        widgets = {"observation": forms.Textarea(attrs={"rows": 2})}


class SessionScreen(BkScreen):
    id, menu, title, base, function = "bk-sessions", "tres", "Journaux de vente", "transport/tresorerie/sessions", "sessions"
    model, form_class = CashSession, SessionForm
    can_create = can_edit = can_duplicate = False
    status_field = "status"
    status_styles = {"OPEN": "solid", "CLOSED": "dash", "SETTLED": "mute"}
    search_fields = ["number", "title", "treasury__code", "cashier__username", "cashier__last_name"]
    columns = [Col("number", "N° session", "code", sort="number"), Col("title", "Titre"), Col("scheduled_start", "Début prévu", "datetime"), Col("scheduled_end", "Fin prévue", "datetime"), Col("treasury", "Caisse", "code", value=lambda o: o.treasury.code),
               Col("cashier", "Caissier", value=lambda o: o.cashier.full_name or o.cashier.username),
               Col("opened_at", "Ouverture", "datetime", sort="opened_at"), Col("closed_at", "Fermeture", "datetime"),
               Col("theoretical_balance", "Théorique", "money", value=lambda o: _theoretical(o)),
               Col("counted_balance", "Compté", "money", value=lambda o: None if o.status == "OPEN" else o.counted_balance),
               Col("gap", "Écart", "money", sort="gap", value=lambda o: None if o.status == "OPEN" else o.gap),
               Col("status", "Statut", "status")]
    transitions = [Transition("settle", "Clôturer", "check", ["CLOSED"], lambda o, n, r: svc.settle_session(o, r.user), ".settle",
                              confirm="La session clôturée ne peut plus être modifiée (sauf réouverture)."),
                   Transition("reopen", "Rouvrir", "undo", ["CLOSED", "SETTLED"],
                              lambda o, n, r: svc.reopen_session(o, r.user, n), ".reopen", ask="Motif de la réouverture",
                              bulk=False)]
    row_actions = [Action("journal", "Journal de la session", "doc", "sheet",
                          lambda s, o: reverse("bk-sessions-journal", args=[o.pk]))]

    def get_queryset(self, request):
        return scope(CashSession.objects.filter(company=request.company), request, "treasury__branch") \
            .select_related("treasury", "cashier")

    def label(self, o):
        return f"{o.number} · {o.treasury.code}"

    def can_delete(self, o):
        return False, "Une session ne se supprime pas"

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/journal/", login_required(self.journal_view), name=f"{self.id}-journal")]

    def journal_view(self, request, pk):
        self.need(request, ".read")
        s = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        t = svc.totals(s) if s.status == CashSession.OPEN else None
        snapshot = s.count_snapshot or ({k: [label, value] for k, label, value in DENOMINATIONS} | {k: [label, 1] for k, label in OTHER_VALUES})
        names = {k: v[0] for k, v in snapshot.items()}
        vals = {k: v[1] for k, v in snapshot.items()}
        lines = [(names.get(k, k), q, q * vals.get(k, 1)) for k, q in (s.count_lines or {}).items()]
        return render(request, "treasury/journal.html", {
            "s": s, "t": t, "lines": lines,
            "payments": Payment.objects.filter(session=s).select_related("ticket", "baggage", "parcel"),
            "ops": Operation.objects.filter(session=s).select_related("type")})


def _theoretical(s):
    """Session ouverte : solde théorique en direct (comme Ma caisse) ; fermée : valeur figée à la fermeture."""
    return svc.totals(s)["theoretical"] if s.status == CashSession.OPEN else s.theoretical_balance


# ─── Demandes d'explication ─────────────────────────────────────────────────
class ExplanationForm(UiForm):
    ui = {"treasury": {"span": 3}, "addressed_to": {"span": 3}, "subject": {"span": 4}, "due_hours": {"span": 2, "unit": "h"},
          "body": {"span": 6}}

    class Meta:
        model = ExplanationRequest
        fields = ["treasury", "addressed_to", "subject", "due_hours", "body"]
        widgets = {"body": forms.Textarea(attrs={"rows": 3})}
        labels = {"addressed_to": "Destinataire"}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["treasury"].queryset = Treasury.objects.filter(company=self.company, kind=Treasury.CASH)
        self.fields["addressed_to"].queryset = User.objects.filter(company=self.company, status="ACTIVE")
        self.fields["addressed_to"].required = True


class ExplanationScreen(BkScreen):
    id, menu, title, base, function = "bk-demandes", "tres", "Demandes d'explication", "transport/tresorerie/demandes", "demandes"
    model, form_class = ExplanationRequest, ExplanationForm
    can_edit = can_duplicate = False  # le contenu d'une demande est figé ; la réponse passe par « Répondre »
    status_field = "status"
    status_styles = {"PENDING": "out", "ANSWERED": "dash", "FILED": "mute"}
    search_fields = ["number", "subject", "treasury__code"]
    columns = [Col("number", "N°", "code", sort="number"), Col("requested_on", "Date", "date", sort="requested_on"),
               Col("treasury", "Caisse", "code", value=lambda o: o.treasury.code),
               Col("session", "Session", value=lambda o: o.session.number if o.session_id else "—"),
               Col("subject", "Objet", "wrap"),
               Col("addressed_to", "Destinataire", value=lambda o: o.addressed_to.username if o.addressed_to_id else "—"),
               Col("status", "Statut", "status")]
    transitions = [Transition("answer", "Répondre", "edit", ["PENDING"], lambda o, n, r: svc.answer(o, n, r.user), ".answer",
                              ask="Votre explication", bulk=False),
                   Transition("file", "Classer", "check", ["ANSWERED"], lambda o, n, r: svc.file_request(o, r.user), ".file"),
                   Transition("reopen", "Invalider la réponse", "undo", ["ANSWERED", "FILED"],
                              lambda o, n, r: svc.reopen_request(o, r.user), ".file")]

    def get_queryset(self, request):
        qs = scope(ExplanationRequest.objects.filter(company=request.company), request, "treasury__branch") \
            .select_related("treasury", "session", "addressed_to")
        if not (request.user.has_priv("BOOKING.demandes.file") or request.user.is_superuser):
            qs = qs.filter(addressed_to=request.user)  # un caissier ne voit que ses demandes
        return qs

    def transitions_for(self, request, obj):
        ts = super().transitions_for(request, obj)
        # répondre : le destinataire lui-même, ou un responsable
        if obj.addressed_to_id != request.user.pk and not request.user.has_priv("BOOKING.demandes.file"):
            ts = [t for t in ts if t.id != "answer"]
        return ts

    def label(self, o):
        return f"{o.number} · {o.subject}"

    def can_delete(self, o):
        return (True, "") if o.status == "PENDING" and o.session_id is None else (False, "Demande issue d'une fermeture")

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        if is_new:
            o.company = request.company
            o.number = next_number(request.company, "explanation", o.treasury.branch)
        o.save()
        bk_emit("demandes", "create" if is_new else "edit", obj=o, label=f"Demande {o.number}")
        if is_new and o.addressed_to:
            from apps.core.services.notifications import notify
            notify(o.company, o.addressed_to, "INFO", f"Demande d'explication {o.number}", o.subject,
                   link="/transport/tresorerie/demandes/")
        return o


# ─── Opérations ─────────────────────────────────────────────────────────────
class OperationForm(UiForm):
    ui = {"kind": {"span": 6, "kind": "seg"}, "group": {"span": 3}, "type": {"span": 3, "empty": "—"},
          "treasury": {"span": 3}, "counter_treasury": {"span": 3, "show_if": "kind=TRANSFER"}, "date": {"span": 2},
          "amount": {"span": 2, "unit": "XAF"}, "label": {"span": 2}, "vehicle": {"span": 2, "empty": "—"},
          "trip": {"span": 2, "empty": "—"}, "partner": {"span": 2, "empty": "—"}, "detail": {"span": 6}}

    class Meta:
        model = Operation
        fields = ["kind", "group", "type", "treasury", "counter_treasury", "date", "amount", "label", "vehicle", "trip",
                  "partner", "detail"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"}), "detail": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        c = self.company
        self.fields["type"].queryset = OperationType.objects.filter(company=c, active=True).exclude(group__in=["REFUND", "PAYROLL"])
        self.fields["treasury"].queryset = Treasury.objects.filter(company=c, active=True)
        self.fields["counter_treasury"].queryset = Treasury.objects.filter(company=c, active=True)
        self.fields["vehicle"].queryset = Vehicle.objects.filter(company=c)
        self.fields["trip"].queryset = Trip.objects.filter(company=c).order_by("-departs_at")[:200]
        self.fields["partner"].queryset = Partner.objects.filter(company=c)
        self.fields["group"].choices = [x for x in Operation.GROUPS if x[0] not in ("REFUND", "PAYROLL")]

    def clean_amount(self):
        a = self.cleaned_data.get("amount") or 0
        if a <= 0:
            raise forms.ValidationError("Le montant doit être positif")
        return a

    def clean(self):
        d = super().clean()
        if d.get("kind") == "TRANSFER":
            if not d.get("counter_treasury"):
                self.add_error("counter_treasury", "Ce champ est requis")
            elif d["counter_treasury"] == d.get("treasury"):
                self.add_error("counter_treasury", "Choisissez une autre trésorerie")
        if d.get("group") == "VEHICLE" and not d.get("vehicle") and not d.get("trip"):
            self.add_error("vehicle", "Indiquez le véhicule concerné")
        return d


class OperationScreen(BkScreen):
    id, menu, title, base, function = "bk-operations", "tres", "Opérations", "transport/tresorerie/operations", "operations"
    model, form_class = Operation, OperationForm
    status_field = "status"
    status_styles = {"DRAFT": "out", "VALIDATED": "solid", "INVALIDATED": "mute"}
    search_fields = ["number", "label", "source_ref", "treasury__code", "trip__number"]
    columns = [Col("number", "Pièce", "code", sort="number"), Col("date", "Date", "date", sort="date"),
               Col("kind", "Nature", "chip"), Col("group", "Groupe"), Col("label", "Libellé", "wrap"),
               Col("treasury", "Trésorerie", "code", value=lambda o: o.treasury.code +
                   (f" → {o.counter_treasury.code}" if o.counter_treasury_id else "")),
               Col("amount", "Montant", "money", sort="amount"), Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["DRAFT"], lambda o, n, r: svc.validate_operation(o, r.user),
                              ".validate", primary=True),
                   Transition("invalidate", "Invalider", "undo", ["VALIDATED"],
                              lambda o, n, r: svc.invalidate_operation(o, r.user, n), ".invalidate",
                              ask="Motif (une contre-passation est passée)", bulk=False)]

    def get_queryset(self, request):
        return scope(Operation.objects.filter(company=request.company), request, "treasury__branch") \
            .select_related("treasury", "counter_treasury", "type")

    def label(self, o):
        return f"{o.number} · {o.label}"

    def detail_extra(self, request, o):
        if o.kind not in ('EXPENSE','RECEIPT'):
            return ''
        from django.template.loader import render_to_string
        return render_to_string('documents/_operation_print.html',{'op':o,'print_code':'expense' if o.kind=='EXPENSE' else 'receipt'})

    def row_editable(self, obj):
        return obj.status == Operation.DRAFT  # une opération validée ne se modifie plus : on l'invalide

    def edit_view(self, request, pk):
        o = self.get_object(request, pk)
        if o.status != Operation.DRAFT:
            from apps.ui.crud import fail
            return fail(request, "Une opération validée ne se modifie pas : invalidez-la", self.url("list"))
        return super().edit_view(request, pk)

    def can_delete(self, o):
        return (True, "") if o.status == Operation.DRAFT else (False, "Écriture validée : invalidez-la")

    def initial(self, request, source=None):
        if source is not None:
            return super().initial(request, source)
        from django.utils import timezone
        return {"kind": "EXPENSE", "group": "BRANCH", "date": timezone.localdate()}

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        if is_new:
            o.company = request.company
            o.number = svc._op_number(request.company, {"EXPENSE": "EXP", "RECEIPT": "REC", "TRANSFER": "TRF"}[o.kind])
            o.session = svc.open_session(o.treasury) if o.treasury.kind == Treasury.CASH else None
        if not o.label and o.type_id:
            o.label = o.type.label
        if o.kind != "TRANSFER":
            o.counter_treasury = None
        if o.trip_id and not o.vehicle_id:
            o.vehicle = o.trip.vehicle
        o.save()
        bk_emit("operations", "create" if is_new else "edit", obj=o, label=f"Opération {o.number} · {o.amount}")
        return o

    def saved_toast(self, o, is_new):
        return f"Opération {o.number} enregistrée en brouillon · validez-la" if is_new else "Enregistré"


# ─── Caisses et banques ─────────────────────────────────────────────────────
class TreasuryForm(UiForm):
    ui = {"code": {"span": 2, "upper": True}, "label": {"span": 4}, "nature": {"span": 3}, "branch": {"span": 3},
          "gl_account": {"span": 2}, "min_balance": {"span": 2, "unit": "XAF"}, "is_main": {"span": 2},
          "managers": {"span": 6}, "active": {"span": 6}}
    KIND = Treasury.CASH

    class Meta:
        model = Treasury
        fields = ["code", "label", "nature", "branch", "gl_account", "journal", "allow_negative_balance", "min_balance", "is_main", "managers", "active"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["branch"].queryset = Branch.objects.filter(company=self.company)
        if "journal" in self.fields:
            from apps.accounting.models import Journal
            self.fields["journal"].queryset = Journal.objects.filter(company=self.company)
        self.fields["managers"].queryset = User.objects.filter(company=self.company, status="ACTIVE")
        self.fields["managers"].required = False


class BankForm(TreasuryForm):
    ui = TreasuryForm.ui | {"kind": {"span": 6, "kind": "seg"}, "rib": {"span": 3}, "merchant_number": {"span": 3,
                                                                                                         "show_if": "kind=MOBILE_MONEY"}}

    class Meta(TreasuryForm.Meta):
        fields = ["kind", "code", "label", "branch", "gl_account", "rib", "merchant_number", "min_balance", "managers", "active"]

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["kind"].choices = [x for x in Treasury.KINDS if x[0] != Treasury.CASH]


class TreasuryScreen(BkScreen):
    id, menu, title, base, function = "bk-caisses", "tres", "Caisses et banques", "transport/tresorerie/caisses", "tresoreries"
    model, form_class = Treasury, TreasuryForm
    KINDS = [Treasury.CASH]
    search_fields = ["code", "label"]
    filter_field, filter_values = "nature", Treasury.NATURES
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Désignation", sort="label"), Col("nature", "Nature", "chip"),
               Col("branch", "Agence", value=lambda o: o.branch.code if o.branch_id else "—"),
               Col("managers", "Gestionnaires", value=lambda o: ", ".join(u.username for u in o.managers.all()) or "—"),
               Col("session", "Session", value=lambda o: (svc.open_session(o).number if svc.open_session(o) else "Fermée")
                   if o.kind == Treasury.CASH else "—"),
               Col("balance", "Solde", "money", value=lambda o: svc.balance(o))]

    def get_queryset(self, request):
        return scope(Treasury.objects.filter(company=request.company, kind__in=self.KINDS), request) \
            .select_related("branch").prefetch_related("managers")

    def label(self, o):
        return f"{o.code} · {o.label}"

    def can_delete(self, o):
        if o.sessions.exists() or o.operations.exists() or o.payments.exists():
            return False, "Trésorerie mouvementée : désactivez-la"
        return True, ""

    def perform_save(self, request, form, is_new):
        o = form.save(commit=False)
        o.code = o.code.upper()
        if is_new:
            o.company = request.company
            if o.kind not in self.KINDS:
                o.kind = self.KINDS[0]
        self.check_code(request, o, Treasury)
        if o.is_main:
            Treasury.objects.filter(company=o.company, is_main=True).exclude(pk=o.pk).update(is_main=False)
        o.save()
        if self.has(request, ".managers") or is_new:
            form.save_m2m()
        bk_emit("tresoreries", "create" if is_new else "edit", obj=o, label=f"Trésorerie {o.code}")
        return o


class BankScreen(TreasuryScreen):
    id, menu, title, base = "bk-banques", "tres", "Banques", "transport/tresorerie/banques"
    form_class = BankForm
    KINDS = [Treasury.BANK, Treasury.MOBILE_MONEY]
    filter_field, filter_values = "kind", [x for x in Treasury.KINDS if x[0] != Treasury.CASH]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Désignation", sort="label"), Col("kind", "Type", "chip"),
               Col("rib", "RIB / n° marchand", value=lambda o: o.rib or o.merchant_number or "—"),
               Col("balance", "Solde", "money", value=lambda o: svc.balance(o))]

    def initial(self, request, source=None):
        return super().initial(request, source) if source is not None else {"kind": Treasury.BANK, "nature": "MAIN"}


SCREENS = [SessionScreen(), ExplanationScreen(), OperationScreen(), TreasuryScreen(), BankScreen()]


from apps.treasury.models import Denomination, ValueType, PaymentMethod, RefundPolicy, TreasurySettings


class DenominationForm(UiForm):
    class Meta:
        model = Denomination
        fields = ['code', 'label', 'value', 'active']

    def clean_value(self):
        value = self.cleaned_data['value']
        if value <= 0:
            raise forms.ValidationError('La valeur doit être positive.')
        return value


class ValueTypeForm(UiForm):
    class Meta:
        model = ValueType
        fields = ['code', 'label', 'active']


class PaymentMethodForm(UiForm):
    class Meta:
        model = PaymentMethod
        fields = ['code', 'label', 'mode', 'requires_payment', 'active']

    def clean_code(self):
        code = self.cleaned_data['code'].upper()
        if code == 'ON_ARRIVAL':
            raise forms.ValidationError("Ce code est réservé au paiement à l'arrivée.")
        return code


class RefundPolicyForm(UiForm):
    class Meta:
        model = RefundPolicy
        fields = ['category', 'kind', 'value', 'active']


class TreasurySettingsForm(UiForm):
    class Meta:
        model = TreasurySettings
        fields = ['shift_hours', 'partial_withdrawal']

    def clean_shift_hours(self):
        value = self.cleaned_data['shift_hours']
        if value < 1 or value > 168:
            raise forms.ValidationError('Choisissez une durée entre 1 et 168 heures.')
        return value


class TreasuryCatalogScreen(BkScreen):
    menu, function = 'tres', 'tresoreries'

    def get_queryset(self, request):
        svc.ensure_catalogs(request.company)
        return super().get_queryset(request)
    search_fields = ['code', 'label']
    columns = [Col('code', 'Code'), Col('label', 'Libellé'), Col('active', 'Actif', 'bool')]

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        obj.company = request.company
        if hasattr(obj, 'code'):
            obj.code = obj.code.upper()
        try:
            obj.full_clean()
        except forms.ValidationError as error:
            raise BusinessError('; '.join(error.messages))
        obj.save()
        bk_emit('tresoreries', 'create' if is_new else 'edit', obj=obj, label=str(obj))
        return obj

    def can_delete(self, obj):
        return False, 'Désactivez cette configuration pour conserver les références.'


class DenominationScreen(TreasuryCatalogScreen):
    id, title, base = 'bk-denominations', 'Coupures monétaires', 'transport/tresorerie/coupures'
    model, form_class = Denomination, DenominationForm
    columns = TreasuryCatalogScreen.columns + [Col('value', 'Valeur', 'money')]


class ValueTypeScreen(TreasuryCatalogScreen):
    id, title, base = 'bk-value-types', 'Autres valeurs', 'transport/tresorerie/valeurs'
    model, form_class = ValueType, ValueTypeForm


class PaymentMethodScreen(TreasuryCatalogScreen):
    id, title, base = 'bk-payment-methods', 'Modes de paiement', 'transport/tresorerie/modes-paiement'
    model, form_class = PaymentMethod, PaymentMethodForm
    columns = TreasuryCatalogScreen.columns + [Col('requires_payment', 'Exige un paiement', 'bool')]


class RefundPolicyScreen(TreasuryCatalogScreen):
    id, title, base = 'bk-refund-policies', 'Politiques de remboursement', 'transport/tresorerie/remboursements-regles'
    model, form_class = RefundPolicy, RefundPolicyForm
    search_fields = ['category']
    default_order = ['category']
    columns = [Col('category', 'Catégorie'), Col('kind', 'Calcul'), Col('value', 'Valeur'), Col('active', 'Actif', 'bool')]


class TreasurySettingsScreen(TreasuryCatalogScreen):
    id, title, base = 'bk-treasury-settings', 'Règles de caisse et retrait', 'transport/tresorerie/regles'
    model, form_class = TreasurySettings, TreasurySettingsForm
    search_fields = []
    can_duplicate = False
    default_order = ['pk']
    columns = [Col('shift_hours', 'Durée (heures)'), Col('partial_withdrawal', 'Retrait partiel', 'bool')]


SCREENS += [DenominationScreen(), ValueTypeScreen(), PaymentMethodScreen(), RefundPolicyScreen(), TreasurySettingsScreen()]
