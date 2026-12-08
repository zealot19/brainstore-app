"""G-Business — moteurs : montants (annexe C), chaîne de vente, stock FEFO, règlements, point de vente, abonnements."""
from datetime import date, timedelta
from decimal import Decimal

import pytest
from django.utils import timezone

from apps.business import documents as DOC
from apps.business import payments as PAY
from apps.business import stock as STK
from apps.business import subscriptions as SUB
from apps.business.models import Document
from apps.business.services import totals
from apps.core.errors import BusinessError
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


def C(b):
    return b["admin"].company


def hdr(b, **kw):
    h = DOC.defaults(C(b), "SALE", kw.pop("kind", "INVOICE"), b["customer"])
    h.update(branch=b["branch"], partner=b["customer"])
    h.update(kw)
    return h


def test_appendix_c_examples():
    class H:
        discount_type, discount, rebate_rate, cash_discount_rate = "PERCENT", 0, 0, 0
        vat_rate, precompte_rate, excise_rate, abatement_rate, transport_fee = Decimal("19.25"), 1, 0, 10, 0
    t = totals([(2, 14500, 0), (1, 350000, 0)], H)
    assert (t["net_ht"], t["vat_amount"], t["precompte_amount"], t["total_ttc"]) == (379000, 72958, 3790, 455748)
    H.discount, H.rebate_rate, H.cash_discount_rate, H.excise_rate, H.precompte_rate, H.transport_fee = 5, 2, 1, 25, 5, 10000
    t = totals([(1, 1000000, 0)], H)
    assert (t["net_ht"], t["excise_amount"], t["vat_amount"], t["precompte_amount"], t["total_ttc"]) == \
        (921690, 207380, 217346, 46085, 1402501)


def test_full_sales_chain(biz):
    c, u = C(biz), biz["admin"]
    q = DOC.save_document(c, u, None, "SALE", "QUOTE", hdr(biz, kind="QUOTE"),
                          [{"ref": "FH-YUT", "qty": 4, "unit_price": 14500, "rate": 0}])
    h, rows = DOC.conversion_preset(c, q, "ORDER")
    order = DOC.save_document(c, u, None, "SALE", "ORDER", h, rows, source=q)
    q.refresh_from_db()
    assert q.status == "VALIDATED" and order.status == "NOT_DELIVERED"
    assert STK.reserved(c, biz["filter"]) == 4 and STK.available(c, biz["filter"]) == 6
    h, rows = DOC.conversion_preset(c, order, "DELIVERY")
    rows[0]["qty"] = 5
    with pytest.raises(DOC.DocInvalid):  # plus que le reste à livrer
        DOC.save_document(c, u, None, "SALE", "DELIVERY", h, rows, source=order)
    rows[0]["qty"] = 3
    d1 = DOC.save_document(c, u, None, "SALE", "DELIVERY", h, rows, source=order)
    DOC.deliver(c, u, d1)
    order.refresh_from_db()
    assert order.status == "PARTIALLY_DELIVERED" and STK.on_hand(c, biz["filter"]) == 7 and STK.reserved(c, biz["filter"]) == 1
    h, rows = DOC.conversion_preset(c, d1, "INVOICE")
    inv = DOC.save_document(c, u, None, "SALE", "INVOICE", h, rows, source=d1)
    assert inv.total_ttc == 3 * 14500 + round(3 * 14500 * Decimal("0.1925")) + round(3 * 14500 * Decimal("0.01"))
    assert not inv.stock_moved and STK.on_hand(c, biz["filter"]) == 7  # la livraison a déjà sorti le stock
    with pytest.raises(BusinessError):
        DOC.conversion_preset(c, d1, "INVOICE")  # déjà facturée
    bal0 = DOC.partner_balance(biz["customer"])
    s = PAY.create_settlement(c, u, "SALE", {"partner": biz["customer"], "mode": "TRANSFER", "treasury": biz["bank"],
                                             "amount": 20000, "date": timezone.localdate()}, [(inv, 20000)])
    inv.refresh_from_db()
    assert inv.status == "PARTIALLY_PAID" and inv.rest == inv.total_ttc - 20000
    assert DOC.partner_balance(biz["customer"]) == bal0 - 20000
    PAY.cancel_settlement(c, u, s, "chèque rejeté")
    inv.refresh_from_db()
    assert inv.status == "UNPAID"
    # retour d'une pièce puis avoir
    h, rows = DOC.conversion_preset(c, d1, "RETURN")
    rows[0]["qty"] = 1
    ret = DOC.save_document(c, u, None, "SALE", "RETURN", h, rows, source=d1)
    DOC.do_return(c, u, ret)
    assert STK.on_hand(c, biz["filter"]) == 8
    h, rows = DOC.conversion_preset(c, ret, "CREDIT_NOTE")
    cn = DOC.save_document(c, u, None, "SALE", "CREDIT_NOTE", h, rows, source=ret)
    assert DOC.partner_balance(biz["customer"]) == inv.total_ttc - cn.total_ttc


def test_direct_invoice_fefo_credit_limit_and_cancel(biz):
    c, u = C(biz), biz["admin"]
    inv = DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "HUI-15W", "qty": 6, "unit_price": 4500, "rate": 0}])
    assert inv.stock_moved
    outs = list(inv.stock_moves.order_by("created_at"))
    assert [(m.qty, m.unit_cost) for m in outs] == [(5, Decimal("3200")), (1, Decimal("3000"))]  # péremption la plus proche d'abord
    with pytest.raises(BusinessError) as x:
        DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "HUI-15W", "qty": 10, "unit_price": 4500, "rate": 0}])
    assert x.value.code == "STOCK_INSUFFICIENT"
    with pytest.raises(BusinessError) as x:
        DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "LOC-70", "qty": 15, "unit_price": 350000, "rate": 0}])
    assert x.value.code == "CREDIT_LIMIT"
    with pytest.raises(DOC.DocInvalid) as x:  # sous le prix minimal
        DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "FH-YUT", "qty": 1, "unit_price": 10000, "rate": 0}])
    assert "minimum" in x.value.line_errors[0]
    DOC.cancel(c, u, inv, "erreur")
    assert STK.on_hand(c, biz["oil"]) == 10


def test_purchase_delivery_enters_stock_and_supplier_payment_checks_balance(biz):
    c, u = C(biz), biz["admin"]
    h = DOC.defaults(c, "PURCHASE", "ORDER", biz["supplier"])
    h.update(branch=biz["branch"], partner=biz["supplier"])
    order = DOC.save_document(c, u, None, "PURCHASE", "ORDER", h, [{"ref": "FH-YUT", "qty": 20, "unit_price": 8500, "rate": 0}])
    h2, rows = DOC.conversion_preset(c, order, "DELIVERY")
    dl = DOC.save_document(c, u, None, "PURCHASE", "DELIVERY", h2, rows, source=order)
    DOC.deliver(c, u, dl)
    assert STK.on_hand(c, biz["filter"]) == 30
    h3, rows = DOC.conversion_preset(c, dl, "INVOICE")
    inv = DOC.save_document(c, u, None, "PURCHASE", "INVOICE", h3, rows, source=dl)
    assert DOC.partner_balance(biz["supplier"]) == inv.total_ttc
    biz["desk"].min_balance = 0
    biz["desk"].save()
    with pytest.raises(BusinessError) as x:  # caisse vide : solde minimal
        PAY.create_settlement(c, u, "PURCHASE", {"partner": biz["supplier"], "mode": "CASH", "treasury": biz["desk"],
                                                 "amount": 1000}, [(inv, 1000)])
    assert x.value.code == "TREASURY_MIN_BALANCE"
    PAY.create_settlement(c, u, "PURCHASE", {"partner": biz["supplier"], "mode": "TRANSFER", "treasury": biz["bank"],
                                             "amount": inv.total_ttc}, [(inv, inv.total_ttc)])
    inv.refresh_from_db()
    from apps.treasury.services import balance
    assert inv.status == "PAID" and balance(biz["bank"]) == 10_000_000 - inv.total_ttc


def test_auto_split_and_deposit(biz):
    c, u = C(biz), biz["admin"]
    a = DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz, date=timezone.localdate() - timedelta(days=10)),
                          [{"ref": "LOC-70", "qty": 1, "unit_price": 100000, "rate": 0}])
    b = DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "LOC-70", "qty": 1, "unit_price": 100000, "rate": 0}])
    docs = PAY.open_documents(biz["customer"], "SALE")
    split = PAY.auto_split(300000, docs)
    assert [d.pk for d, _ in split] == [a.pk, b.pk] and sum(x for _, x in split) == a.total_ttc + b.total_ttc
    s = PAY.create_settlement(c, u, "SALE", {"partner": biz["customer"], "mode": "CASH", "treasury": biz["desk"], "amount": 300000},
                              split)
    a.refresh_from_db(), b.refresh_from_db()
    assert a.status == b.status == "PAID"
    assert DOC.partner_balance(biz["customer"]) == -(300000 - a.total_ttc - b.total_ttc)  # dépôt sur compte
    assert s.status == "CASHED"


def test_cheque_portfolio_and_remit(biz):
    c, u = C(biz), biz["admin"]
    inv = DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "LOC-70", "qty": 1, "unit_price": 100000, "rate": 0}])
    s = PAY.create_settlement(c, u, "SALE", {"partner": biz["customer"], "mode": "CHEQUE", "treasury": biz["bank"],
                                             "amount": inv.total_ttc}, [(inv, inv.total_ttc)])
    from apps.treasury.services import balance
    assert s.status == "PORTFOLIO" and balance(biz["bank"]) == 10_000_000
    inv.refresh_from_db()
    assert inv.status == "PAID"  # un chèque en portefeuille règle la facture
    PAY.remit(c, u, s)
    PAY.cash(c, u, s)
    assert balance(biz["bank"]) == 10_000_000 + inv.total_ttc


def test_pos_cash_partial_credit(biz):
    c, u = C(biz), biz["admin"]
    from apps.business.services import counter_customer
    from apps.treasury.services import balance
    doc, change = SUB.pos_sale(c, u, biz["desk"], counter_customer(c), [("FH-YUT", 2)], "CASH", received=40000)
    assert doc.status == "PAID" and change == 40000 - doc.total_ttc and doc.precompte_amount == 0
    assert STK.on_hand(c, biz["filter"]) == 8 and balance(biz["desk"]) == doc.total_ttc
    assert doc.stock_moves.first().origin == "POS"
    with pytest.raises(BusinessError) as x:
        SUB.pos_sale(c, u, biz["desk"], counter_customer(c), [("FH-YUT", 1)], "CREDIT")
    assert x.value.code == "POS_NEEDS_CUSTOMER"
    d2, _ = SUB.pos_sale(c, u, biz["desk"], biz["customer"], [("FH-YUT", 1)], "PARTIAL", received=5000)
    assert d2.status == "PARTIALLY_PAID" and d2.rest == d2.total_ttc - 5000
    PAY.set_desk(c, u, biz["desk"], True)
    with pytest.raises(BusinessError) as x:
        SUB.pos_sale(c, u, biz["desk"], counter_customer(c), [("FH-YUT", 1)], "CASH")
    assert x.value.code == "CASH_DESK_CLOSED"


def test_subscription_generation_suspension_and_finalize(biz):
    c, u = C(biz), biz["admin"]
    start = date(2026, 1, 1)
    h = hdr(biz, kind="CONTRACT", period_start=start, period_end=date(2026, 12, 31), reference_date=start, periodicity="MONTH")
    ct = DOC.save_document(c, u, None, "SALE", "CONTRACT", h, [{"ref": "LOC-70", "qty": 1, "unit_price": 350000, "rate": 0}])
    with pytest.raises(DOC.DocInvalid):  # article non récurrent
        DOC.save_document(c, u, None, "SALE", "CONTRACT", h, [{"ref": "FH-YUT", "qty": 1, "unit_price": 14500, "rate": 0}])
    SUB.contract_event(c, u, ct, "SUSPENDED", "SUSPENDED", "travaux")
    from apps.business.models import ContractEvent
    ContractEvent.objects.filter(contract=ct, event="SUSPENDED").update(date=date(2026, 3, 1))
    SUB.contract_event(c, u, ct, "RESUMED", "ACTIVE", "reprise")
    ContractEvent.objects.filter(contract=ct, event="RESUMED").update(date=date(2026, 5, 1))
    made = SUB.generate(c, u, until=date(2026, 6, 1))
    starts = sorted(d.period_start for d in made)
    assert starts == [date(2026, 1, 1), date(2026, 2, 1), date(2026, 5, 1), date(2026, 6, 1)]  # mars-avril suspendus
    assert SUB.generate(c, u, until=date(2026, 6, 1)) == []  # idempotent
    f = SUB.finalize(c, u, made[0])
    assert f.kind == "INVOICE" and f.number.startswith("INV-") and f.status == "UNPAID" and f.contract_id == ct.pk


def test_stock_count_transform_and_manual_moves(biz):
    c, u = C(biz), biz["admin"]
    lot = biz["filter"].lots.first()
    number, n = STK.post_count(c, u, {str(lot.pk): Decimal("8")})
    assert n == 1 and STK.on_hand(c, biz["filter"]) == 8
    STK.transform(c, u, biz["wh"], biz["oil"], 2, biz["filter"], 1)
    assert STK.on_hand(c, biz["filter"]) == 9
    with pytest.raises(BusinessError):
        STK.manual_exit(c, u, biz["filter"], 50, reason="casse")
    assert STK.valuation(c) > 0


def test_accounting_import_of_business(biz):
    """G-Accounting importe les ventes, achats, règlements et opérations de G-Business en écritures équilibrées."""
    from django.core.management import call_command
    from apps.accounting import imports as I
    from apps.accounting.models import Journal
    c, u = C(biz), biz["admin"]
    call_command("enable_accounting", verbosity=0)
    today = timezone.localdate()
    inv = DOC.save_document(c, u, None, "SALE", "INVOICE", hdr(biz), [{"ref": "FH-YUT", "qty": 2, "unit_price": 14500, "rate": 0},
                                                                    {"ref": "LOC-70", "qty": 1, "unit_price": 350000, "rate": 0}])
    PAY.create_settlement(c, u, "SALE", {"partner": biz["customer"], "mode": "TRANSFER", "treasury": biz["bank"],
                                         "amount": 100000, "bank_fee": 1500, "date": today}, [(inv, 100000)])
    d1, d2 = today.replace(day=1), today
    batch, p = I.run(c, u, "G_BUSINESS", "SALES", d1, d2, Journal.objects.get(company=c, code="VTE"))
    e = batch.entries.get()
    lines = {(l.account.number, l.debit, l.credit) for l in e.lines.all()}
    assert ("4111", inv.total_ttc, 0) in lines and ("4431", 0, inv.vat_amount) in lines and ("4478", 0, inv.precompte_amount) in lines
    assert e.total_debit == e.total_credit == 455748
    b2, _ = I.run(c, u, "G_BUSINESS", "CUSTOMERS", d1, d2, Journal.objects.get(company=c, code="OD"))
    e2 = b2.entries.get()
    assert e2.total_debit == e2.total_credit == 101500
    from apps.accounting import services as S
    S.validate_batch(c, u, batch)
    S.validate_batch(c, u, b2)
    batch.refresh_from_db(), b2.refresh_from_db()
    assert batch.status == b2.status == "VALIDATED"
