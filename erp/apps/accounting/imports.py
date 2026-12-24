"""Transactions : import des écritures produites par les autres modules (§11.9).

Les producteurs n'écrivent jamais dans la comptabilité : on lit leurs données validées
(encaissements et opérations de trésorerie G-Booking, bulletins et paiements G-HR),
on les traduit en écritures avec les comptes qu'ils portent (trésorerie, type
d'opération, rubrique de paie), complétés par la table de correspondance, puis on
crée un lot idempotent d'écritures en brouillon (ou validées selon le Paramétrage)."""
import calendar
import hashlib
from collections import OrderedDict, defaultdict
from datetime import date
from decimal import Decimal

from apps.tenancy import db as transaction
from django.db.models import Q
from django.utils import timezone

from apps.accounting import services as S
from apps.accounting.models import ImportBatch, ImportSource, Journal
from apps.core.errors import BusinessError, msg

KINDS = {
    "G_BOOKING": [("TICKETS", "Réservations"), ("PARCELS", "Colisage"), ("EXPENSES", "Dépenses")],
    "G_HR": [("PAYROLL", "Salaires"), ("PAYMENTS", "Paiements")],
    "G_BUSINESS": [("PURCHASES", "Les achats"), ("SALES", "Les ventes"), ("STOCK", "Les variations de stock"),
                   ("CUSTOMERS", "Les règlements clients"), ("SUPPLIERS", "Les règlements fournisseurs"),
                   ("MISC", "Les opérations diverses")],
}
KIND_LABEL = {k: l for v in KINDS.values() for k, l in v}
MODULE_CODE = {"G_BOOKING": "BOOKING", "G_HR": "HRPAYROLL", "G_BUSINESS": "BUSINESS"}
DEFAULT_JOURNAL = {"G_BOOKING": "BKG", "G_HR": "PAIE", "G_BUSINESS": "VTE"}
KIND_JOURNAL = {"SALES": "VTE", "PURCHASES": "ACH", "CUSTOMERS": "OD", "SUPPLIERS": "OD", "STOCK": "OD", "MISC": "OD"}

# Correspondances par défaut (modifiables dans la table ImportSource) : code source → compte
DEFAULT_SOURCES = [
    ("G_BOOKING", "BOOKING.CASH", "Espèces (caisse sans compte)", "571"),
    ("G_BOOKING", "BOOKING.MOMO", "Encaissements Mobile Money", "553"),
    ("G_BOOKING", "BOOKING.TRANSFER", "Encaissements par virement", "521"),
    ("G_BOOKING", "BOOKING.TICKETS", "Billetterie", "7061"),
    ("G_BOOKING", "BOOKING.BAGGAGE", "Bagages", "7062"),
    ("G_BOOKING", "BOOKING.PARCELS", "Messagerie (colis)", "7063"),
    ("G_BOOKING", "BOOKING.DELIVERY", "Livraisons à domicile", "7063"),
    ("G_BOOKING", "BOOKING.VAT", "TVA facturée", "4431"),
    ("G_BOOKING", "BOOKING.EXPENSE", "Dépense sans compte", "6188"),
    ("G_BOOKING", "BOOKING.RECEIPT", "Recette diverse sans compte", "7078"),
    ("G_BOOKING", "BOOKING.REFUND", "Remboursements de billets", "7061"),
    ("G_BOOKING", "BOOKING.CASH_GAP", "Écarts de caisse à régulariser", "4711"),
    ("G_HR", "HR.GROSS", "Salaires bruts", "6611"),
    ("G_HR", "HR.EMPLOYER", "Charges patronales", "6641"),
    ("G_HR", "HR.NET", "Rémunérations dues (net)", "4221"),
    ("G_HR", "HR.DEDUCTION", "Retenues sans compte de tiers", "4471"),
    ("G_HR", "HR.PAYMENT", "Paiement sans compte", "4221"),
    ("G_HR", "HR.TREASURY", "Trésorerie sans compte", "521"),
    ("G_BUSINESS", "BIZ.CUSTOMERS", "Clients (tiers sans compte)", "4111"),
    ("G_BUSINESS", "BIZ.SUPPLIERS", "Fournisseurs (tiers sans compte)", "4011"),
    ("G_BUSINESS", "BIZ.SALES", "Ventes (article sans compte)", "7078"),
    ("G_BUSINESS", "BIZ.PURCHASES", "Achats (article sans compte)", "601"),
    ("G_BUSINESS", "BIZ.VAT_COLLECTED", "TVA facturée", "4431"),
    ("G_BUSINESS", "BIZ.VAT_DEDUCTIBLE", "TVA récupérable", "4452"),
    ("G_BUSINESS", "BIZ.EXCISE", "Droits d'accise", "4476"),
    ("G_BUSINESS", "BIZ.PRECOMPTE", "Précompte", "4478"),
    ("G_BUSINESS", "BIZ.TRANSPORT_SALE", "Transport facturé", "7071"),
    ("G_BUSINESS", "BIZ.TRANSPORT_PURCHASE", "Transport sur achats", "618"),
    ("G_BUSINESS", "BIZ.TREASURY", "Trésorerie sans compte", "521"),
    ("G_BUSINESS", "BIZ.BANK_FEES", "Frais bancaires", "631"),
    ("G_BUSINESS", "BIZ.WITHHOLDING", "Retenues à la source", "4478"),
    ("G_BUSINESS", "BIZ.STOCK", "Stocks (article sans compte)", "31"),
    ("G_BUSINESS", "BIZ.VARIATION", "Variation des stocks", "603"),
    ("G_BUSINESS", "BIZ.MISC", "Opération diverse sans compte", "658"),
    ("G_BUSINESS", "BIZ.MISC_PARTNER", "Contrepartie d'opération de tiers", "4711"),
]


def seed_sources(company):
    for module, code, label, acc in DEFAULT_SOURCES:
        ImportSource.objects.get_or_create(company=company, source_code=code,
                                           defaults={"module": module, "label": label, "account": acc})


def module_installed(company, module):
    from apps.iam.services.privileges import _module_status
    code = MODULE_CODE[module]
    return _module_status(company.pk).get(code) not in (None, "UNINSTALLED")


def month_range(year, month):
    return date(year, month, 1), date(year, month, calendar.monthrange(year, month)[1])


class Plan:
    """Écritures proposées : regroupées par clé, lignes cumulées par compte et par sens."""

    def __init__(self, company):
        self.company = company
        # correspondances par défaut si la table n'a pas encore été initialisée (société créée en ligne)
        self.sources = {code: acc for _m, code, _l, acc in DEFAULT_SOURCES}
        self.sources.update(ImportSource.objects.filter(company=company).values_list("source_code", "account"))
        self.entries = OrderedDict()
        self.missing = OrderedDict()
        self.warnings = []
        self.cache = {}

    def account(self, explicit, code):
        """Compte explicite du producteur (ex. « 571 » d'une caisse), sinon la correspondance `code`."""
        for cand in (explicit, self.sources.get(code)):
            if cand:
                a = S.resolve_account(self.company, cand, self.cache)
                if a:
                    return a
        self.missing[code] = explicit or self.sources.get(code) or "—"
        return None

    def add(self, key, head, acc, label, debit=0, credit=0):
        if acc is None or not (debit or credit):
            return
        if debit < 0 or credit < 0:  # montant négatif : on change de sens
            debit, credit = -credit, -debit
        e = self.entries.setdefault(key, dict(head, lines=OrderedDict()))
        side = "D" if debit else "C"
        ln = e["lines"].setdefault((acc.number, side, label), {"account": acc, "label": label, "debit": 0, "credit": 0})
        ln["debit"] += debit
        ln["credit"] += credit

    def result(self):
        out = []
        for e in self.entries.values():
            lines = [l for l in e["lines"].values() if l["debit"] or l["credit"]]
            # un compte mouvementé des deux côtés pour un solde nul (transfert entre deux caisses rattachées
            # au même compte) n'apporte rien : on retire ses lignes
            net, sides = defaultdict(int), defaultdict(set)
            for l in lines:
                net[l["account"].number] += l["debit"] - l["credit"]
                sides[l["account"].number].add("D" if l["debit"] else "C")
            lines = [l for l in lines if net[l["account"].number] or len(sides[l["account"].number]) < 2]
            if len(lines) < 2:
                continue
            e = dict(e, lines=lines)
            e["debit"] = sum(l["debit"] for l in lines)
            e["credit"] = sum(l["credit"] for l in lines)
            out.append(e)
        return out


def _branch_label(b):
    return b.code if b else "Siège"


# ─── G-Booking ──────────────────────────────────────────────────────────────
def _payment_account(plan, p):
    t = p.treasury
    if p.mode == "MOMO":
        explicit = t.gl_account if t and t.kind == "MOBILE_MONEY" else ""
        return plan.account(explicit, "BOOKING.MOMO")
    if p.mode == "TRANSFER":
        explicit = t.gl_account if t and t.kind == "BANK" else ""
        return plan.account(explicit, "BOOKING.TRANSFER")
    return plan.account(t.gl_account if t else "", "BOOKING.CASH")


def booking_accounts(company):
    """Comptes de recette portés par le Paramétrage Transvia (prioritaires sur la correspondance)."""
    from apps.transport.services import settings_for as bk_settings
    st = bk_settings(company)
    return {"TICKET": st.gl_ticket, "BAGGAGE": st.gl_baggage, "PARCEL": st.gl_parcel, "DELIVERY": st.gl_parcel}


def booking_sales(plan, d1, d2, branch, kind, head_branch, month_label):
    from apps.transport.services import settings_for as bk_settings
    from apps.treasury.models import Payment
    sources = ("TICKET", "BAGGAGE") if kind == "TICKETS" else ("PARCEL", "DELIVERY")
    qs = Payment.objects.filter(company=plan.company, source__in=sources, at__date__range=(d1, d2)).select_related(
        "treasury__branch", "ticket")
    if branch:
        qs = qs.filter(treasury__branch=branch)
    courier_vat = Decimal(bk_settings(plan.company).courier_vat_rate or 0)
    title = "Recettes billetterie" if kind == "TICKETS" else "Recettes messagerie"
    revenue_code = {"TICKET": "BOOKING.TICKETS", "BAGGAGE": "BOOKING.BAGGAGE", "PARCEL": "BOOKING.PARCELS",
                    "DELIVERY": "BOOKING.DELIVERY"}
    revenue_acc = booking_accounts(plan.company)
    vat_acc = None
    for p in qs:
        br = p.treasury.branch if p.treasury and p.treasury.branch_id else head_branch
        key = (br.pk if br else None,)
        head = {"date": d2, "branch": br, "label": f"{title} {_branch_label(br)} · {month_label}",
                "source_ref": f"{kind}:{_branch_label(br)}:{d1:%Y%m%d}-{d2:%Y%m%d}"}
        cash = _payment_account(plan, p)
        rev = plan.account(revenue_acc.get(p.source, ""), revenue_code[p.source])
        rate = Decimal(p.ticket.vat_rate or 0) if p.ticket_id else courier_vat if p.source in ("PARCEL", "DELIVERY") else Decimal(0)
        ht = int((Decimal(p.amount) / (1 + rate / 100)).quantize(Decimal(1))) if rate else p.amount
        mode = {"CASH": "Espèces", "MOMO": "Mobile Money", "TRANSFER": "Virements"}.get(p.mode, p.mode)
        plan.add(key, head, cash, mode, debit=p.amount)
        plan.add(key, head, rev, dict(Payment.SOURCES)[p.source] + (" HT" if rate else ""), credit=ht)
        if p.amount - ht:
            vat_acc = vat_acc or plan.account("", "BOOKING.VAT")
            plan.add(key, head, vat_acc, "TVA facturée", credit=p.amount - ht)


def booking_expenses(plan, d1, d2, branch, head_branch, month_label):
    """Dépenses, recettes diverses, remboursements, écarts et transferts de trésorerie G-Booking.
    Les opérations invalidées restent comptées à leur date : leur contre-passation les annule à la sienne."""
    from apps.treasury.models import Operation
    qs = Operation.objects.filter(company=plan.company, date__range=(d1, d2), status__in=["VALIDATED", "INVALIDATED"]) \
        .exclude(source__in=["PAYROLL", "BUSINESS"]).select_related("treasury__branch", "counter_treasury", "type")
    if branch:
        qs = qs.filter(treasury__branch=branch)
    for op in qs:
        br = op.treasury.branch if op.treasury.branch_id else head_branch
        key = (br.pk if br else None,)
        head = {"date": d2, "branch": br, "label": f"Opérations de trésorerie {_branch_label(br)} · {month_label}",
                "source_ref": f"EXPENSES:{_branch_label(br)}:{d1:%Y%m%d}-{d2:%Y%m%d}"}
        treas = plan.account(op.treasury.gl_account, "BOOKING.CASH")
        label = (op.label or op.get_kind_display())[:200]
        if op.kind == "TRANSFER":
            other = plan.account(op.counter_treasury.gl_account if op.counter_treasury else "", "BOOKING.CASH")
            plan.add(key, head, other, label, debit=op.amount)
            plan.add(key, head, treas, label, credit=op.amount)
            continue
        if op.source == "CASH_GAP":
            code = "BOOKING.CASH_GAP"
        elif op.group == "REFUND":
            code = "BOOKING.REFUND"
        else:
            code = "BOOKING.EXPENSE" if op.kind == "EXPENSE" else "BOOKING.RECEIPT"
        counter = plan.account(op.type.gl_account if op.type_id else "", code)
        if op.kind == "EXPENSE":
            plan.add(key, head, counter, label, debit=op.amount)
            plan.add(key, head, treas, label, credit=op.amount)
        else:
            plan.add(key, head, treas, label, debit=op.amount)
            plan.add(key, head, counter, label, credit=op.amount)


# ─── G-HR & Payroll ─────────────────────────────────────────────────────────
def hr_payroll(plan, d1, d2, branch, head_branch, month_label):
    from apps.hr.models import Allowance, Deduction
    from apps.payroll.models import Payslip
    qs = Payslip.objects.filter(company=plan.company, status__in=["VALIDATED", "CLOSED"], period__end_date__gte=d1,
                                period__end_date__lte=d2).select_related("branch", "period").prefetch_related("lines")
    if branch:
        qs = qs.filter(branch=branch)
    allow = {a.code: a for a in Allowance.objects.filter(company=plan.company)}
    deds = {x.code: x for x in Deduction.objects.filter(company=plan.company)}
    nets = defaultdict(int)
    for ps in qs:
        br = ps.branch or head_branch
        key = (br.pk if br else None, ps.period.period)
        head = {"date": min(ps.period.end_date, d2), "branch": br,
                "label": f"Salaires · {_period_label(ps.period)} · {_branch_label(br)}",
                "source_ref": f"PAYROLL:{ps.period.period}:{_branch_label(br)}"}
        gains = emp = 0
        for l in ps.lines.all():
            if l.section == "GAIN":
                a = allow.get(l.code)
                plan.add(key, head, plan.account(a.gl_charge1 if a else "", "HR.GROSS"), "Salaires et accessoires", debit=l.employee_amount)
                gains += l.employee_amount
            else:
                d = deds.get(l.code)
                third = plan.account(d.gl_third if d else "", "HR.DEDUCTION")
                if l.employee_amount:
                    plan.add(key, head, third, f"{l.label} (part salariale)", credit=l.employee_amount)
                    emp += l.employee_amount
                if l.employer_amount:
                    plan.add(key, head, plan.account(d.gl_charge1 if d else "", "HR.EMPLOYER"), f"{l.label} (part patronale)",
                             debit=l.employer_amount)
                    plan.add(key, head, third, f"{l.label} (part patronale)", credit=l.employer_amount)
        nets[key] += gains - emp
        if gains - emp != ps.net:
            plan.warnings.append(f"Bulletin {ps}: net recalculé {S.money(gains - emp)} ≠ net du bulletin {S.money(ps.net)}")
        plan.add(key, head, plan.account("", "HR.NET"), "Nets à payer", credit=gains - emp)


def _period_label(p):
    from apps.ui.templatetags.ui import mois
    return f"{mois(p.month)} {p.year}"


def hr_payments(plan, d1, d2, branch, head_branch, month_label):
    from apps.payroll.models import Payment
    qs = Payment.objects.filter(company=plan.company, status="VALIDATED", payment_date__range=(d1, d2)).select_related(
        "expense_type", "treasury_account__branch", "person", "partner")
    if branch:
        qs = qs.filter(treasury_account__branch=branch)
    for p in qs:
        br = p.treasury_account.branch if p.treasury_account.branch_id else head_branch
        key = (p.pk,)
        head = {"date": p.payment_date, "branch": br,
                "label": f"{p.expense_type.label} · {p.beneficiary_name}"[:200], "source_ref": f"PAYMENT:{p.reference or p.pk}"}
        plan.add(key, head, plan.account(p.expense_type.gl_account, "HR.PAYMENT"), p.expense_type.label, debit=p.amount)
        plan.add(key, head, plan.account(p.treasury_account.gl_account, "HR.TREASURY"), p.treasury_account.label, credit=p.amount)


# ─── G-Business (§15.3 de sa spécification) ─────────────────────────────────
def _partner_acc(plan, p):
    return plan.account(p.account_code, "BIZ.CUSTOMERS" if p.role == "CUSTOMER" else "BIZ.SUPPLIERS")


def _treasury_acc(plan, t):
    return plan.account(t.gl_account if t else "", "BIZ.TREASURY")


def _biz_docs(plan, d1, d2, branch, direction):
    from apps.business.models import Document
    qs = Document.objects.filter(company=plan.company, direction=direction, kind__in=["INVOICE", "CREDIT_NOTE"],
                                 date__range=(d1, d2), is_deleted=False).exclude(status="CANCELLED") \
        .select_related("partner", "branch").prefetch_related("lines__article")
    return qs.filter(branch=branch) if branch else qs


def biz_invoices(plan, d1, d2, branch, head, label, direction):
    """Une écriture par facture (ou avoir) : tiers TTC / ventes ou achats par article (remises globales réparties),
    TVA, droit d'accise, précompte, transport."""
    sale = direction == "SALE"
    for d in _biz_docs(plan, d1, d2, branch, direction):
        sign = 1 if d.kind == "INVOICE" else -1
        key = (d.pk,)
        what = ("Facture" if d.kind == "INVOICE" else "Avoir") + (" client" if sale else " fournisseur")
        head_ = {"date": d.date, "branch": d.branch or head, "label": f"{what} {d.number} · {d.partner.name}"[:200],
                 "source_ref": f"BIZ:document:{d.pk.hex[:12]}:{d.version}"}
        partner = _partner_acc(plan, d.partner)
        ttc = d.total_ttc * sign
        # ventilation du net HT par compte d'article, au prorata des lignes (le dernier compte prend l'arrondi)
        by_acc, total_lines = {}, sum(l.line_total for l in d.lines.all()) or 1
        for l in d.lines.all():
            explicit = (l.article.account_sale if sale else l.article.account_purchase) if l.article_id else ""
            acc = plan.account(explicit, "BIZ.SALES" if sale else "BIZ.PURCHASES")
            if acc is not None:
                by_acc[acc.number] = (acc, by_acc.get(acc.number, (acc, 0))[1] + l.line_total)
        rest = d.net_ht
        items = list(by_acc.values())
        for i, (acc, lt) in enumerate(items):
            share = rest if i == len(items) - 1 else round(d.net_ht * lt / total_lines)
            rest -= share
            if sale:
                plan.add(key, head_, acc, "Ventes HT", credit=share * sign)
            else:
                plan.add(key, head_, acc, "Achats HT", debit=share * sign)
        taxes = [(d.vat_amount, "BIZ.VAT_COLLECTED" if sale else "BIZ.VAT_DEDUCTIBLE", "TVA"),
                 (d.excise_amount, "BIZ.EXCISE", "Droit d'accise"), (d.precompte_amount, "BIZ.PRECOMPTE", "Précompte"),
                 (d.transport_fee, "BIZ.TRANSPORT_SALE" if sale else "BIZ.TRANSPORT_PURCHASE", "Transport")]
        for amount, code, lab in taxes:
            if amount:
                acc = plan.account("", code)
                if sale:
                    plan.add(key, head_, acc, lab, credit=amount * sign)
                else:
                    plan.add(key, head_, acc, lab, debit=amount * sign)
        if sale:
            plan.add(key, head_, partner, d.partner.name, debit=ttc)
        else:
            plan.add(key, head_, partner, d.partner.name, credit=ttc)


def biz_settlements(plan, d1, d2, branch, head, label, direction):
    """Règlements encaissés et avances sur facture : trésorerie / tiers ; frais bancaires ; retenues à la source.
    Les chèques et effets en portefeuille sont comptabilisés à leur encaissement."""
    from apps.business.models import Document, Settlement
    sale = direction == "SALE"
    qs = Settlement.objects.filter(company=plan.company, direction=direction, status="CASHED", date__range=(d1, d2),
                                   is_deleted=False).exclude(kind="OFFSET").select_related("partner", "treasury", "branch")
    if branch:
        qs = qs.filter(branch=branch)
    for s in qs:
        key = (s.pk,)
        money_in = sale != (s.kind == "REFUND")
        head_ = {"date": s.date, "branch": s.branch or head, "label": f"{'Encaissement' if money_in else 'Paiement'} {s.number} · "
                 f"{s.partner.name}"[:200], "source_ref": f"BIZ:settlement:{s.pk.hex[:12]}"}
        t, p = _treasury_acc(plan, s.treasury), _partner_acc(plan, s.partner)
        if money_in:
            plan.add(key, head_, t, "Encaissement", debit=s.amount)
            plan.add(key, head_, p, s.partner.name, credit=s.amount)
        else:
            plan.add(key, head_, p, s.partner.name, debit=s.amount)
            plan.add(key, head_, t, "Paiement", credit=s.amount)
        if s.bank_fee:
            plan.add(key, head_, plan.account("", "BIZ.BANK_FEES"), "Frais bancaires", debit=s.bank_fee)
            plan.add(key, head_, t, "Frais bancaires", credit=s.bank_fee)
        if s.withholding:
            w = plan.account("", "BIZ.WITHHOLDING")
            if sale:
                plan.add(key, head_, w, "Retenue à la source", debit=s.withholding)
                plan.add(key, head_, p, "Retenue à la source", credit=s.withholding)
            else:
                plan.add(key, head_, p, "Retenue à la source", debit=s.withholding)
                plan.add(key, head_, w, "Retenue à la source", credit=s.withholding)
    advs = Document.objects.filter(company=plan.company, direction=direction, kind="INVOICE", advance__gt=0, date__range=(d1, d2),
                                   is_deleted=False).exclude(status="CANCELLED").select_related("partner", "advance_treasury")
    if branch:
        advs = advs.filter(branch=branch)
    for d in advs:
        key = ("adv", d.pk)
        head_ = {"date": d.date, "branch": d.branch or head, "label": f"Avance sur {d.number} · {d.partner.name}"[:200],
                 "source_ref": f"BIZ:advance:{d.pk.hex[:12]}"}
        t, p = _treasury_acc(plan, d.advance_treasury), _partner_acc(plan, d.partner)
        if sale:
            plan.add(key, head_, t, "Avance reçue", debit=d.advance)
            plan.add(key, head_, p, d.partner.name, credit=d.advance)
        else:
            plan.add(key, head_, p, d.partner.name, debit=d.advance)
            plan.add(key, head_, t, "Avance versée", credit=d.advance)


def biz_stock(plan, d1, d2, branch, head, label):
    """Variation des stocks de la période, par compte d'article : stock / variation."""
    from apps.business.models import StockMove
    by = {}
    moves = StockMove.objects.filter(company=plan.company, date__range=(d1, d2))
    if branch:
        moves = moves.filter(lot__warehouse__branch=branch)
    for m in moves.select_related("lot__article", "lot__packaging"):
        item = m.lot.article or m.lot.packaging
        acc_stock = plan.account(item.account_stock, "BIZ.STOCK")
        acc_var = plan.account(getattr(item, "account_variation", ""), "BIZ.VARIATION")
        if acc_stock is None or acc_var is None:
            continue
        k = (acc_stock.number, acc_var.number)
        v = round(m.qty * m.unit_cost) * (1 if m.direction == "IN" else -1)
        by[k] = (acc_stock, acc_var, by.get(k, (None, None, 0))[2] + v)
    key = ("stock",)
    head_ = {"date": d2, "branch": branch or head, "label": f"Variation des stocks · {label}", "source_ref": f"BIZ:stock:{d1:%Y%m%d}-{d2:%Y%m%d}"}
    for acc_stock, acc_var, v in by.values():
        if v > 0:
            plan.add(key, head_, acc_stock, "Stock", debit=v)
            plan.add(key, head_, acc_var, "Variation des stocks", credit=v)
        elif v < 0:
            plan.add(key, head_, acc_var, "Variation des stocks", debit=-v)
            plan.add(key, head_, acc_stock, "Stock", credit=-v)


def biz_misc(plan, d1, d2, branch, head, label):
    """Opérations diverses validées : dépenses, recettes, transferts, opérations sur comptes de tiers."""
    from apps.business.models import Operation
    qs = Operation.objects.filter(company=plan.company, status="VALIDATED", date__range=(d1, d2), is_deleted=False).select_related(
        "treasury", "counter_treasury", "nature", "partner", "branch")
    if branch:
        qs = qs.filter(branch=branch)
    for o in qs:
        key = (o.pk,)
        head_ = {"date": o.date, "branch": o.branch or head, "label": f"{o.number} · {o.label}"[:200],
                 "source_ref": f"BIZ:operation:{o.pk.hex[:12]}"}
        if o.kind in ("EXPENSE", "INCOME"):
            nat, t = plan.account(o.nature.account_code if o.nature_id else "", "BIZ.MISC"), _treasury_acc(plan, o.treasury)
            if o.kind == "EXPENSE":
                plan.add(key, head_, nat, o.label, debit=o.amount)
                plan.add(key, head_, t, o.label, credit=o.amount)
            else:
                plan.add(key, head_, t, o.label, debit=o.amount)
                plan.add(key, head_, nat, o.label, credit=o.amount)
        elif o.kind == "TRANSFER":
            plan.add(key, head_, _treasury_acc(plan, o.counter_treasury), o.label, debit=o.amount)
            plan.add(key, head_, _treasury_acc(plan, o.treasury), o.label, credit=o.amount)
        else:
            p = _partner_acc(plan, o.partner)
            other = _treasury_acc(plan, o.counter_treasury) if o.counter_treasury_id else plan.account("", "BIZ.MISC_PARTNER")
            debit_partner = (o.kind == "CUSTOMER") == (o.side == "INCREASE")
            plan.add(key, head_, p if debit_partner else other, o.label, debit=o.amount)
            plan.add(key, head_, other if debit_partner else p, o.label, credit=o.amount)


BIZ_ADAPTERS = {
    "SALES": lambda *a: biz_invoices(*a, "SALE"), "PURCHASES": lambda *a: biz_invoices(*a, "PURCHASE"),
    "CUSTOMERS": lambda *a: biz_settlements(*a, "SALE"), "SUPPLIERS": lambda *a: biz_settlements(*a, "PURCHASE"),
    "STOCK": biz_stock, "MISC": biz_misc}


# ─── Assemblage ─────────────────────────────────────────────────────────────
def source_hash(module, kind, branch, d1, d2):
    raw = f"{module}|{kind}|{branch.pk if branch else '*'}|{d1:%Y-%m-%d}|{d2:%Y-%m-%d}"
    return hashlib.sha256(raw.encode()).hexdigest()


def duplicate_of(company, module, kind, branch, d1, d2):
    """Idempotence : même source déjà importée, ou période qui en chevauche une autre (même module,
    même type, agence identique ou « toutes ») tant que la transaction existe."""
    qs = ImportBatch.objects.filter(company=company, module=module, kind=kind, period_from__lte=d2, period_to__gte=d1)
    if branch:
        qs = qs.filter(Q(branch=branch) | Q(branch__isnull=True))
    return qs.first()


def build(company, module, kind, d1, d2, branch=None):
    if kind not in dict(KINDS.get(module, [])):
        raise BusinessError("REQUIRED")
    if not module_installed(company, module):
        raise BusinessError("IMPORT_MODULE", m=dict(ImportBatch.MODULES)[module])
    from apps.ui.templatetags.ui import mois
    month_label = f"{mois(d1.month)} {d1.year}" if (d1.day == 1 and d2 == month_range(d1.year, d1.month)[1]) \
        else f"du {d1:%d/%m/%Y} au {d2:%d/%m/%Y}"
    plan = Plan(company)
    head = S._head_branch(company)
    if module == "G_BOOKING" and kind in ("TICKETS", "PARCELS"):
        booking_sales(plan, d1, d2, branch, kind, head, month_label)
    elif module == "G_BOOKING":
        booking_expenses(plan, d1, d2, branch, head, month_label)
    elif module == "G_BUSINESS":
        BIZ_ADAPTERS[kind](plan, d1, d2, branch, head, month_label)
    elif kind == "PAYROLL":
        hr_payroll(plan, d1, d2, branch, head, month_label)
    else:
        hr_payments(plan, d1, d2, branch, head, month_label)
    return {"entries": plan.result(), "missing": plan.missing, "warnings": plan.warnings, "label": month_label}


def check_period(company, d1, d2):
    if d2 < d1:
        raise BusinessError("YEAR_DURATION")
    y = S.year_of(company, d1)
    if y is None or not y.contains(d2):
        raise BusinessError("YEAR_NOT_OPEN")
    if y.status != "OPEN":
        raise BusinessError("YEAR_CLOSED")


def preview(company, module, kind, d1, d2, branch=None):
    check_period(company, d1, d2)
    dup = duplicate_of(company, module, kind, branch, d1, d2)
    if dup:
        raise BusinessError("DUPLICATE_IMPORT", n=dup.number)
    p = build(company, module, kind, d1, d2, branch)
    if p["missing"]:
        raise BusinessError("IMPORT_MAPPING", codes=", ".join(f"{k} ({v})" for k, v in p["missing"].items()))
    if not p["entries"]:
        raise BusinessError("IMPORT_EMPTY")
    return p


@transaction.atomic
def run(company, user, module, kind, d1, d2, journal, branch=None, label="", description=""):
    """Crée la transaction et ses écritures (brouillon, ou validées si le Paramétrage le prévoit)."""
    p = preview(company, module, kind, d1, d2, branch)
    st = S.settings_for(company)
    h = source_hash(module, kind, branch, d1, d2)
    batch = ImportBatch.objects.create(
        company=company, number=S.next_batch_number(company), module=module, kind=kind, branch=branch, journal=journal,
        period_from=d1, period_to=d2, source_hash=h,
        label=(label or f"{KIND_LABEL[kind]} · {p['label']}")[:200],
        description=description or f"Importé depuis {dict(ImportBatch.MODULES)[module]}")
    for e in p["entries"]:
        lines = [{"account": l["account"].number, "label": l["label"], "debit": l["debit"], "credit": l["credit"]}
                 for l in e["lines"]]
        header = {"date": e["date"], "journal": journal, "branch": e["branch"], "template": None, "label": e["label"],
                  "detail": ""}
        entry = S.save_entry(company, user, None, header, lines, validate=False, manual=False)
        entry.batch, entry.source_ref = batch, e["source_ref"][:80]
        entry.save(update_fields=["batch", "source_ref", "updated_at"])
    S.acc_emit("transactions", "create", obj=batch, label=f"Import {batch.number} · {len(p['entries'])} écriture(s) · "
               f"{dict(ImportBatch.MODULES)[module]} · {KIND_LABEL[kind]}")
    if st.auto_validate_imports:
        S.validate_batch(company, user, batch)
    return batch, p
