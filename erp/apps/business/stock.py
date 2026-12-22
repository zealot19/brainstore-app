"""G-Business — moteur de stock (§13.5) : le stock est un journal.

Les quantités ne changent qu'en ajoutant des mouvements (StockMove) ; la quantité d'un lot est mise
à jour dans la même transaction. Sorties FEFO : péremption la plus proche d'abord (sans date en
dernier), puis dépôt le plus ancien. Un mouvement ne se modifie jamais : on le contre-passe."""
from datetime import date
from decimal import Decimal

from apps.tenancy import db as transaction
from django.db.models import F, Q, Sum
from django.utils import timezone

from apps.business.models import Article, Document, DocumentLine, Packaging, StockCount, StockLot, StockMove, \
    Transformation, Warehouse
from apps.business.services import D, biz_emit, r0, settings_for
from apps.core.errors import BusinessError

ZERO = Decimal(0)


def _item_filter(item):
    return {"article": item} if isinstance(item, Article) else {"packaging": item}


def on_hand(company, item, warehouse=None):
    qs = StockLot.objects.filter(company=company, **_item_filter(item))
    if warehouse is not None:
        qs = qs.filter(warehouse=warehouse)
    return qs.aggregate(s=Sum("qty_on_hand"))["s"] or ZERO


def reserved(company, article, exclude_order=None):
    """Réservé = Σ (qté − qté livrée) des lignes de commandes clients ouvertes."""
    qs = DocumentLine.objects.filter(document__company=company, document__direction="SALE", document__kind="ORDER",
                                     document__status__in=["NOT_DELIVERED", "PARTIALLY_DELIVERED"],
                                     document__is_deleted=False, article=article)
    if exclude_order is not None:
        qs = qs.exclude(document=exclude_order)
    v = qs.aggregate(s=Sum(F("qty") - F("qty_delivered")))["s"]
    return max(ZERO, v or ZERO)


def available(company, item, warehouse=None, exclude_order=None):
    if isinstance(item, Packaging):
        return on_hand(company, item, warehouse)
    return on_hand(company, item, warehouse) - reserved(company, item, exclude_order)


def stock_map(company):
    """{article_id: (sur stock, réservé)} pour les listes."""
    hand = dict(StockLot.objects.filter(company=company, article__isnull=False).values("article")
                .annotate(s=Sum("qty_on_hand")).values_list("article", "s"))
    res = dict(DocumentLine.objects.filter(document__company=company, document__direction="SALE", document__kind="ORDER",
                                           document__status__in=["NOT_DELIVERED", "PARTIALLY_DELIVERED"],
                                           document__is_deleted=False, article__isnull=False)
               .values("article").annotate(s=Sum(F("qty") - F("qty_delivered"))).values_list("article", "s"))
    return {k: (hand.get(k) or ZERO, max(ZERO, res.get(k) or ZERO)) for k in set(hand) | set(res)}


def default_warehouse(company, branch=None):
    qs = Warehouse.objects.filter(company=company, active=True)
    return (qs.filter(branch=branch).first() if branch else None) or qs.order_by("created_at").first()


def _move(company, lot, direction, qty, origin, *, on=None, unit_cost=None, unit_price=None, document=None, reference="",
          reason="", user=None, reversal_of=None):
    from apps.agency.authority import require_branch_authority
    require_branch_authority(company, lot.warehouse.branch)
    item = lot.item
    before = on_hand(company, item)
    lot.qty_on_hand = lot.qty_on_hand + (qty if direction == "IN" else -qty)
    lot.save(update_fields=["qty_on_hand", "updated_at"])
    cost = lot.unit_cost if unit_cost is None else unit_cost
    margin = r0((D(unit_price) - D(cost)) * qty) if (unit_price is not None and direction == "OUT"
                                                    and origin in ("DELIVERY", "DIRECT_INVOICE", "POS")) else 0
    return StockMove.objects.create(
        company=company, lot=lot, date=on or timezone.localdate(), direction=direction, qty=qty, unit_cost=cost,
        unit_price=unit_price, margin=margin, origin=origin, document=document, reference=reference[:30], reason=reason[:200],
        stock_before=before, stock_after=before + (qty if direction == "IN" else -qty), user=user, reversal_of=reversal_of)


@transaction.atomic
def entry(company, item, warehouse, qty, unit_cost, origin, *, location=None, expiry=None, on=None, document=None,
          reference="", reason="", user=None, same_lot=None):
    """Entrée : nouveau lot, ou ajout au lot identique (même emplacement, coût et péremption)."""
    from apps.agency.authority import require_branch_authority
    require_branch_authority(company, warehouse.branch if warehouse else None)
    qty = D(qty)
    if qty <= 0:
        raise BusinessError("LINE_QTY")
    st = settings_for(company)
    location = (location or st.default_location or "A1").strip().upper()
    on = on or timezone.localdate()
    if isinstance(item, Article):
        if not item.stocked:
            return None
        if item.expires and expiry is None and item.shelf_life_months:
            m = on.month - 1 + item.shelf_life_months
            expiry = date(on.year + m // 12, m % 12 + 1, min(on.day, 28))
    lot = None
    if same_lot is not False:
        lot = StockLot.objects.select_for_update().filter(company=company, warehouse=warehouse, location=location,
                                                          unit_cost=D(unit_cost), expiry_date=expiry, **_item_filter(item)).first()
    if lot is None:
        lot = StockLot.objects.create(company=company, warehouse=warehouse, location=location, unit_cost=D(unit_cost),
                                      deposit_date=on, expiry_date=expiry, **_item_filter(item))
    return _move(company, lot, "IN", qty, origin, on=on, unit_cost=D(unit_cost), document=document, reference=reference,
                 reason=reason, user=user)


@transaction.atomic
def exit_(company, item, qty, origin, *, warehouse=None, on=None, unit_price=None, document=None, reference="", reason="",
          user=None, lot=None, exclude_order=None, allow_expired=False):
    """Sortie FEFO (ou d'un lot précis). Refusée si le stock disponible ne suffit pas, sauf stock négatif autorisé."""
    qty = D(qty)
    if qty <= 0:
        raise BusinessError("LINE_QTY")
    if isinstance(item, Article) and not item.stocked:
        return []
    st = settings_for(company)
    if lot is not None:
        current = StockLot.objects.select_for_update().filter(company=company, pk=lot.pk, **_item_filter(item)).first()
        if current is None or (warehouse is not None and current.warehouse_id != warehouse.pk):
            raise BusinessError("LINE_UNKNOWN_ITEM")
        lots = [current]
    else:
        qs = StockLot.objects.select_for_update().filter(company=company, qty_on_hand__gt=0, **_item_filter(item))
        if warehouse is not None:
            qs = qs.filter(warehouse=warehouse)
        if not allow_expired:
            qs = qs.filter(Q(expiry_date__isnull=True) | Q(expiry_date__gte=on or timezone.localdate()))
        lots = sorted(qs, key=lambda l: (l.expiry_date or date.max, l.deposit_date, l.created_at))
    from apps.agency.authority import require_branch_authority, agency_mode
    for owned_lot in lots:
        require_branch_authority(company, owned_lot.warehouse.branch)
    if not lots and warehouse is not None:
        require_branch_authority(company, warehouse.branch)
    have = sum((l.qty_on_hand for l in lots), ZERO)
    if isinstance(item, Article) and origin in ("DELIVERY", "DIRECT_INVOICE", "POS"):
        have = min(have, available(company, item, warehouse, exclude_order))
    if have < qty and (agency_mode() or not st.allow_negative_stock):
        name = item.name if hasattr(item, "name") else str(item)
        if lot is not None:
            raise BusinessError("STOCK_NEGATIVE", warehouse=lot.warehouse.code, available=_q(lot.qty_on_hand))
        raise BusinessError("STOCK_INSUFFICIENT", article=f"{item.ref} · {name}", available=_q(max(have, ZERO)), requested=_q(qty))
    moves, left = [], qty
    for l in lots:
        if left <= 0:
            break
        take = min(left, l.qty_on_hand)
        if take > 0:
            moves.append(_move(company, l, "OUT", take, origin, on=on, unit_price=unit_price, document=document,
                               reference=reference, reason=reason, user=user))
            left -= take
    if left > 0:  # stock négatif autorisé : le reste sur le lot le plus récent (ou un lot au prix d'achat)
        last = (lots[-1] if lots else StockLot.objects.filter(company=company, **_item_filter(item)).order_by("-created_at").first())
        if last is None:
            wh = warehouse or default_warehouse(company)
            if wh is None:
                raise BusinessError("NO_WAREHOUSE")
            cost = item.purchase_price if isinstance(item, Article) else item.deposit_price
            last = StockLot.objects.create(company=company, warehouse=wh, location=st.default_location, unit_cost=cost,
                                           **_item_filter(item))
        moves.append(_move(company, last, "OUT", left, origin, on=on, unit_price=unit_price, document=document,
                           reference=reference, reason=reason, user=user))
    return moves


def _q(v):
    v = D(v)
    return f"{v.normalize():f}".replace(".", ",") if v != v.to_integral_value() else f"{int(v)}"


def reverse_moves(company, document, user=None, reason="Annulation"):
    """Contre-passe tous les mouvements (non encore contre-passés) d'un document."""
    n = 0
    for m in StockMove.objects.filter(document=document, reversal_of__isnull=True).exclude(origin="REVERSAL"):
        if hasattr(m, "reversal"):
            continue
        _move(company, m.lot, "OUT" if m.direction == "IN" else "IN", m.qty, "REVERSAL", unit_cost=m.unit_cost,
              document=document, reference=m.reference, reason=reason, user=user, reversal_of=m)
        n += 1
    return n


@transaction.atomic
def manual_entry(company, user, item, warehouse, qty, unit_cost, location="", expiry=None, reason="", same_lot=None):
    ref = f"ENT-{timezone.localdate():%Y%m%d}"
    m = entry(company, item, warehouse, qty, unit_cost, "MANUAL_IN", location=location, expiry=expiry, reference=ref,
              reason=reason or "Entrée manuelle", user=user, same_lot=same_lot)
    biz_emit("inventaire", "entry", obj=m.lot, label=f"Entrée {_q(qty)} × {item} · {warehouse.code}")
    return m


@transaction.atomic
def manual_exit(company, user, item, qty, warehouse=None, lot=None, reason="", allow_expired=False):
    ref = f"SOR-{timezone.localdate():%Y%m%d}"
    moves = exit_(company, item, qty, "MANUAL_OUT", warehouse=warehouse, lot=lot, reference=ref, reason=reason or "Sortie manuelle",
                  user=user, allow_expired=allow_expired or lot is not None)
    biz_emit("inventaire", "exit", obj=moves[0].lot if moves else None, label=f"Sortie {_q(qty)} × {item} · {reason}")
    return moves


@transaction.atomic
def transform(company, user, warehouse, from_article, from_qty, to_article, to_qty, location=""):
    """Transformation : consomme A (FEFO, coût C), produit B au coût C / quantité produite."""
    if from_article == to_article or not D(to_qty) > 0 or not D(from_qty) > 0:
        raise BusinessError("TRANSFORM_SAME")
    ref = f"TRF-{timezone.now():%y%m%d%H%M%S}"
    outs = exit_(company, from_article, from_qty, "TRANSFORMATION", warehouse=warehouse, reference=ref,
                 reason=f"Transformation en {to_article.ref}", user=user)
    cost = sum((m.qty * m.unit_cost for m in outs), ZERO)
    entry(company, to_article, warehouse, to_qty, (cost / D(to_qty)).quantize(Decimal("0.01")), "TRANSFORMATION",
          location=location, reference=ref, reason=f"Produit depuis {from_article.ref}", user=user, same_lot=False)
    t = Transformation.objects.create(company=company, reference=ref, warehouse=warehouse, from_article=from_article,
                                      from_qty=D(from_qty), to_article=to_article, to_qty=D(to_qty), user=user)
    biz_emit("inventaire", "transform", label=f"Transformation {ref} : {from_article.ref} → {to_article.ref}")
    return t


@transaction.atomic
def post_count(company, user, counted, warehouse=None):
    """Inventaire physique : `counted` = {lot_id: quantité comptée} ; un mouvement COUNT par écart."""
    number = f"INV-{timezone.localdate():%Y%m%d}"
    lines, n = [], 0
    lots = StockLot.objects.select_for_update().filter(company=company, pk__in=list(counted))
    if warehouse is not None:
        lots = lots.filter(warehouse=warehouse)
    for lot in lots:
        c = D(counted[str(lot.pk)] if str(lot.pk) in counted else counted.get(lot.pk))
        if c < 0:
            raise BusinessError("LINE_QTY")
        gap = c - lot.qty_on_hand
        lines.append({"lot": str(lot.pk), "book": str(lot.qty_on_hand), "counted": str(c), "gap": str(gap)})
        if gap:
            _move(company, lot, "IN" if gap > 0 else "OUT", abs(gap), "COUNT", reference=number, reason="Écart d'inventaire",
                  user=user)
            n += 1
    StockCount.objects.create(company=company, number=number, warehouse=warehouse, lines=lines, user=user)
    biz_emit("inventaire", "count", label=f"Inventaire physique {number} · {n} écart(s) régularisé(s)")
    return number, n


def valuation(company, warehouse=None):
    qs = StockLot.objects.filter(company=company, qty_on_hand__gt=0)
    if warehouse is not None:
        qs = qs.filter(warehouse=warehouse)
    return r0(sum((l.qty_on_hand * l.unit_cost for l in qs), ZERO))


def consigned(company, packaging):
    """Emballages chez les clients : sorties en consigne − retours."""
    out = StockMove.objects.filter(company=company, lot__packaging=packaging, origin="DEPOSIT", direction="OUT") \
        .aggregate(s=Sum("qty"))["s"] or ZERO
    back = StockMove.objects.filter(company=company, lot__packaging=packaging, origin="RETURN", direction="IN") \
        .aggregate(s=Sum("qty"))["s"] or ZERO
    return max(ZERO, out - back)
