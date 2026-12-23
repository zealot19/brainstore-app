"""G-Business — socle : paramétrage, numérotation (§5.2), prix (§13.2) et calcul des montants (§13.4, annexe C)."""
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

from apps.tenancy import db as transaction
from django.utils import timezone

from apps.audit.services import emit
from apps.business.models import (NUMBERING_KEYS, Article, BizSettings, Numbering, Partner)
from apps.core.errors import BusinessError
from apps.core.models import NumberSequence


def biz_emit(function, verb, obj=None, label="", **kw):
    """Trace G-Business : chaque création, modification, changement d'état ou mouvement (§16)."""
    return emit("BUSINESS", function, verb, obj=obj, label=label, force=True, **kw)


def money(v):
    return f"{int(round(v or 0)):,}".replace(",", " ")


def r0(x):
    """Arrondi au franc, demi vers le haut (annexe C)."""
    return int(Decimal(x).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def D(x):
    try:
        value = x if isinstance(x, Decimal) else Decimal(str(x or 0).replace(" ", "").replace(" ", "").replace(",", "."))
        if not value.is_finite() or abs(value) > Decimal("9999999999999999.99"):
            raise InvalidOperation
        return value
    except (InvalidOperation, ValueError, TypeError):
        raise BusinessError("LINE_PRICE") from None


def settings_for(company) -> BizSettings:
    s, _ = BizSettings.objects.get_or_create(company=company)
    return s


# ─── Numérotation ───────────────────────────────────────────────────────────
def numbering(company, key):
    n = Numbering.objects.filter(company=company, key=key).first()
    if n is None:
        spec = next((x for x in NUMBERING_KEYS if x[0] == key), None)
        if spec is None:
            raise KeyError(key)
        n = Numbering.objects.create(company=company, key=key, format=spec[2], size=spec[3], mode=spec[4])
    return n


def _seq_key(n, when, branch=None, direction=""):
    yearly = "%Y" in n.format or "%y" in n.format
    parts = ["BIZ", n.key, direction or "-", str(when.year) if yearly else "*", (branch.code if branch and "%a" in n.format else "*")]
    return ":".join(parts)


def fmt(n, value, when, branch=None):
    out = n.format
    for k, v in (("%Y", f"{when.year:04d}"), ("%y", f"{when.year % 100:02d}"), ("%m", f"{when.month:02d}"),
                 ("%d", f"{when.day:02d}"), ("%a", branch.code if branch else "")):
        out = out.replace(k, v)
    return out.replace("%n", str(value).zfill(n.size))


def last_number(company, key, when=None, direction=""):
    n = numbering(company, key)
    seq = NumberSequence.objects.filter(company=company, key=_seq_key(n, when or timezone.localdate(), None, direction)).first()
    return (seq.next_value - 1) if seq else 0


def set_last_number(company, key, value, when=None, direction=""):
    n = numbering(company, key)
    seq, _ = NumberSequence.objects.get_or_create(company=company, key=_seq_key(n, when or timezone.localdate(), None, direction),
                                                  defaults={"prefix": "", "padding": n.size})
    seq.next_value = max(0, int(value)) + 1
    seq.save(update_fields=["next_value", "updated_at"])


def preview_number(company, key, when=None, branch=None, direction=""):
    n = numbering(company, key)
    when = when or timezone.localdate()
    seq = NumberSequence.objects.filter(company=company, key=_seq_key(n, when, branch, direction)).first()
    return fmt(n, seq.next_value if seq else 1, when, branch)


@transaction.atomic
def next_number(company, key, when=None, branch=None, direction="", exists=None):
    """Numéro suivant (verrou sur la séquence) ; `exists(code)` saute un numéro déjà pris."""
    n = numbering(company, key)
    when = when or timezone.localdate()
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key=_seq_key(n, when, branch, direction), defaults={"prefix": "", "padding": n.size})
    while True:
        code = fmt(n, seq.next_value, when, branch)
        seq.next_value += 1
        if not exists or not exists(code):
            break
    seq.save(update_fields=["next_value", "updated_at"])
    return code


def assign_code(company, key, obj, field, typed, exists, when=None, branch=None, direction=""):
    """Applique le mode de numérotation : MANUAL = saisi obligatoire ; AUTO = attribué ; SEMI = proposé, modifiable."""
    n = numbering(company, key)
    typed = (typed or "").strip().upper() if field in ("code", "ref") else (typed or "").strip()
    if n.mode == "MANUAL" and not typed:
        raise BusinessError("REQUIRED", field=field)
    if typed and n.mode != "AUTO":
        if exists(typed):
            raise BusinessError("CODE_EXISTS" if field in ("code", "ref") else "NUMBER_EXISTS", field=field)
        setattr(obj, field, typed)
        return typed
    if typed and n.mode == "AUTO" and getattr(obj, field) == typed:
        if exists(typed):
            raise BusinessError("CODE_EXISTS" if field in ("code", "ref") else "NUMBER_EXISTS", field=field)
        return typed
    code = next_number(company, key, when, branch, direction, exists=exists)
    setattr(obj, field, code)
    return code


# ─── Prix (§13.2) ───────────────────────────────────────────────────────────
@dataclass
class Price:
    unit_price: Decimal
    discount: Decimal
    promotion: object = None


def unit_price(article: Article, qty, direction, on=None):
    """Prix proposé : vente = prix de vente, gamme de prix (prix fixe ou remise), promotion active si plus
    favorable ; achat = prix d'achat."""
    if article is None:
        return Price(Decimal(0), Decimal(0))
    if direction == "PURCHASE":
        return Price(article.purchase_price or Decimal(0), Decimal(0))
    on = on or timezone.localdate()
    qty = D(qty) or Decimal(1)
    price, disc, promo = article.sale_price or Decimal(0), Decimal(0), None
    for r in article.price_ranges.all():
        if r.min_qty <= qty <= r.max_qty:
            if r.kind == "FIXED_PRICE" and r.price is not None:
                price = r.price
            else:
                disc = r.rate
            break
    p = article.promotion
    if p is not None and p.start_date <= on <= p.end_date and p.rate > disc:
        disc, promo = p.rate, p
    return Price(price, disc, promo)


def line_total(qty, price, rate):
    return r0(D(qty) * D(price) * (1 - D(rate) / 100))


def totals(lines, doc):
    """Annexe C — montants d'un document. `lines` = [(qty, unit_price, rate)], `doc` porte les taux d'en-tête."""
    gross = sum(line_total(q, p, r) for q, p, r in lines)
    disc = r0(D(doc.discount)) if doc.discount_type == "AMOUNT" else r0(gross * D(doc.discount) / 100)
    rebate = r0((gross - disc) * D(doc.rebate_rate) / 100)
    cash_disc = r0((gross - disc - rebate) * D(doc.cash_discount_rate) / 100)
    net = gross - disc - rebate - cash_disc
    excise = r0(net * (1 - D(doc.abatement_rate) / 100) * D(doc.excise_rate) / 100) if D(doc.excise_rate) else 0
    vat = r0((net + excise) * D(doc.vat_rate) / 100)
    prec = r0(net * D(doc.precompte_rate) / 100)
    ttc = net + excise + vat + prec + int(doc.transport_fee or 0)
    return {"gross": gross, "discount_amount": disc, "rebate_amount": rebate, "cash_discount_amount": cash_disc,
            "net_ht": net, "excise_amount": excise, "vat_amount": vat, "precompte_amount": prec, "total_ttc": ttc}


def precompte_for(company, partner: Partner):
    st = settings_for(company)
    return st.precompte_registered if partner.registered else st.precompte_unregistered


def counter_customer(company):
    """« CLIENT COMPTOIR » (code CPT) : unique, sans crédit ni précompte, non supprimable."""
    p = Partner.objects.filter(company=company, role=Partner.CUSTOMER, counter_customer=True).first()
    if p is None:
        p = Partner.objects.create(company=company, role=Partner.CUSTOMER, code="CPT", name="CLIENT COMPTOIR",
                                   person_type="NATURAL", registered=False, credit_limit=0, payment_days=0,
                                   counter_customer=True)
    return p
