"""G-Payroll — écrans : Prêts / Avances, Paiements."""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.hr import services as S
from apps.hr.screens import EventScreen, HrScreen, MAT, PERSON
from apps.payroll import services as P
from apps.payroll.forms import LoanForm, PaymentForm
from apps.payroll.models import Loan, Payment
from apps.transport.scope import scope
from apps.ui.crud import Action, Col, Transition, done, fail, is_fetch


class LoanScreen(EventScreen):
    id, menu, title, base, function = "hr-prets", "hr-paie", "Prêts / Avances", "paie/prets", "prets_avances"
    model, form_class = Loan, LoanForm
    status_field, initial_status = "status", "PENDING"
    status_styles = {"PENDING": "out", "APPROVED": "solid", "REPAID": "mute", "REJECTED": "mute"}
    search_fields = ["contract__person__matricule", "contract__person__last_name", "contract__person__first_name"]
    has_calc = True
    columns = [Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON),
               Col("loan_date", "Date", "date", sort="loan_date"), Col("reason", "Motif"), Col("amount", "Montant", "money"),
               Col("interest_pct", "Intérêt", value=lambda o: f"{o.interest_pct:g} %"),
               Col("installment", "Mensualité", "money"), Col("remaining", "Reste", "money", value=lambda o: o.remaining),
               Col("progress", "Remboursé", value=lambda o: f"{o.progress} %"), Col("status", "Statut", "status")]
    transitions = [Transition("approve", "Valider", "check", ["PENDING"], lambda o, n, r: P.approve_loan(o, r.user), ".validate",
                              primary=True, confirm="Le prêt sera décaissé et les mensualités retenues à partir du mois de début."),
                   Transition("reject", "Rejeter", "x", ["PENDING"], lambda o, n, r: _reject(o, n), ".validate", ask="Motif"),
                   Transition("reset", "Invalider", "undo", ["APPROVED", "REJECTED"], lambda o, n, r: P.reset_loan(o, r.user),
                              ".invalidate"),
                   Transition("settle", "Solder", "check", ["APPROVED"], lambda o, n, r: P.settle_loan(o, r.user), ".settle",
                              confirm="Le reste dû sera considéré comme remboursé.")]
    row_actions = [Action("schedule", "Échéancier", "cal", "sheet", lambda s, o: reverse("hr-prets-schedule", args=[o.pk]))]

    def label(self, o):
        return f"{o.get_reason_display()} · {o.contract.person.full_name}"

    def list_context(self, request):
        ctx = super().list_context(request)
        qs = [r["obj"] for r in ctx["rows"]]
        ctx["totals"] = {"Montant": sum(o.amount for o in qs), "Mensualité": sum(o.installment for o in qs),
                         "Reste": sum(o.remaining for o in qs)}
        return ctx

    def new_initial(self, request):
        d = super().new_initial(request)
        d.update(loan_date=timezone.localdate(), months=1, start_period=P.add_months(P.current_key(), 1), pay_mode="CASH",
                 to_repay=True, reason="ACPTE")
        return d

    def before_save(self, request, obj, form, is_new):
        self._warnings = P.loan_check(obj)

    def saved_toast(self, o, is_new):
        w = getattr(self, "_warnings", [])
        return f"Prêt enregistré · mensualité {S.money(o.installment)} XAF" + (" · ⚠ " + " ; ".join(w) if w else "")

    def calc(self, request, form, obj):
        d = form.cleaned_data
        c = d.get("contract")
        if not c or not d.get("amount"):
            return [("Saisissez la personne et le montant", "", "")]
        ln = Loan(company=request.company, contract=c, amount=d["amount"], interest_pct=d.get("interest_pct") or 0,
                  advance=d.get("advance") or 0, months=int(d.get("months") or 1), start_period=d.get("start_period") or P.current_key(),
                  to_repay=d.get("to_repay", True))
        sched = P.loan_schedule(ln)
        from decimal import Decimal
        limit = S.scales.r0(Decimal(c.base_salary) * Decimal(S.settings_for(request.company).loan_max_ratio))
        each = sched[0][2] if sched else 0
        return [("Total dû", ln.total_due, ""), ("Mensualité", each, "ok"),
                ("Dernière échéance", f"{S.money(sched[-1][2])} XAF · {S.period_label(sched[-1][1])}" if sched else "—", ""),
                ("Quotité cessible", "Conforme" if each <= limit or not ln.to_repay else f"Mensualité trop élevée (max {S.money(limit)})",
                 "" if each <= limit or not ln.to_repay else "warn")]

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/echeancier/", login_required(self.schedule_view), name=f"{self.id}-schedule")]

    def schedule_view(self, request, pk):
        o = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        rows = list(o.installments.all()) or [{"seq": s, "period": p, "planned_amount": a, "status": "Prévisionnel"}
                                             for s, p, a in P.loan_schedule(o)]
        return render(request, "payroll/schedule.html", {"o": o, "rows": rows})


def _reject(o, note):
    o.status, o.comments = "REJECTED", (o.comments + f"\nRejet : {note}").strip()
    o.save(update_fields=["status", "comments", "updated_at", "version"])
    S.hr_emit("prets_avances", "validate", obj=o, label=f"Prêt rejeté · {note}")


class PaymentScreen(HrScreen):
    id, menu, title, base, function = "hr-paiements", "hr-paie", "Paiements", "paie/paiements", "paiements"
    model, form_class = Payment, PaymentForm
    status_field = "status"
    status_styles = {"DRAFT": "out", "VALIDATED": "solid", "CANCELLED": "mute"}
    search_fields = ["reference", "beneficiary_label", "person__last_name", "partner__label", "comments"]
    columns = [Col("payment_date", "Date", "date", sort="payment_date"), Col("pay_mode", "Mode"),
               Col("reference", "N° pièce", "code", value=lambda o: o.reference or "—", sort="reference"),
               Col("treasury_account", "Trésorerie", value=lambda o: o.treasury_account.code),
               Col("expense_type", "Type de dépense", value=lambda o: o.expense_type.label),
               Col("beneficiary", "Bénéficiaire", value=lambda o: o.beneficiary_name), Col("amount", "Montant", "money", sort="amount"),
               Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["DRAFT"], lambda o, n, r: _validate(o, r), ".validate", primary=True,
                              confirm="Le paiement sera comptabilisé en trésorerie et les bulletins concernés marqués « Réglé »."),
                   Transition("reset", "Invalider", "undo", ["VALIDATED"], lambda o, n, r: P.invalidate_payment(o, r.user, n),
                              ".invalidate", ask="Motif (l'écriture de trésorerie est contre-passée)", bulk=False),
                   Transition("cancel", "Annuler", "x", ["DRAFT"], lambda o, n, r: P.cancel_payment(o, r.user), ".invalidate")]
    row_actions = [Action("voucher", "Pièce de caisse / ordre de virement", "doc", "sheet",
                          lambda s, o: reverse("hr-paiements-voucher", args=[o.pk]), priv=".print"),
                   Action("slips", "Bulletins réglés", "list", "sheet", lambda s, o: reverse("hr-paiements-voucher", args=[o.pk]) + "?detail=1",
                          visible=lambda o, u: o.beneficiary_kind == "GROUP")]
    toolbar = [Action("gen", "Générer depuis la paie", "bolt", "sheet", lambda s, o: reverse("hr-paiements-generate"),
                      priv=".generate")]

    def get_queryset(self, request):
        return scope(Payment.objects.filter(company=request.company), request, "treasury_account__branch").select_related(
            "expense_type", "treasury_account", "person", "partner")

    def label(self, o):
        return f"{o.reference or 'Brouillon'} · {o.beneficiary_name}"

    def list_context(self, request):
        ctx = super().list_context(request)
        ctx["totals"] = {"Montant": sum(r["obj"].amount for r in ctx["rows"])}
        return ctx

    def new_initial(self, request):
        return {"payment_date": timezone.localdate(), "pay_mode": "CASH", "beneficiary_kind": "PERSON"}

    def can_delete(self, o):
        return (True, "") if o.status == "DRAFT" and not o.payslips.exists() else (False, "Seul un brouillon libre se supprime")

    def edit_view(self, request, pk):
        o = self.get_object(request, pk)
        if o.status != "DRAFT":
            return fail(request, "Un paiement validé ne se modifie pas : invalidez-le", self.url("list"))
        return super().edit_view(request, pk)

    def before_save(self, request, obj, form, is_new):
        if obj.beneficiary_kind != "PERSON":
            obj.person = None
        if obj.beneficiary_kind != "PARTNER":
            obj.partner = None

    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/generer/", v(self.generate_view), name=f"{self.id}-generate"),
                path(f"{self.base}/<uuid:pk>/piece/", v(self.voucher_view), name=f"{self.id}-voucher")]

    def generate_view(self, request):
        from apps.hr.forms import period_choices
        self.need(request, ".generate")
        if request.method == "POST":
            try:
                created = P.generate_from_payroll(request.company, request.POST.get("period") or P.current_key(), request.user)
            except BusinessError as e:
                return fail(request, e.message)
            return done(request, self.url("list") + "?filter=DRAFT", f"{len(created)} paiement(s) en brouillon" if created
                        else "Aucun paiement à générer (bulletins non validés ou déjà réglés)", "bolt")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "payroll/generate.html", {"periods": period_choices(back=6, ahead=1), "cur": P.current_key()})

    def voucher_view(self, request, pk):
        o = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "payroll/voucher.html", {"p": o, "company": request.company,
                                                        "slips": o.payslips.select_related("person").order_by("person__last_name")})


def _validate(o, request):
    warn = P.validate_payment(o, request.user)
    if warn:
        from django.contrib import messages
        messages.warning(request, warn, extra_tags="x")


SCREENS = [LoanScreen(), PaymentScreen()]
