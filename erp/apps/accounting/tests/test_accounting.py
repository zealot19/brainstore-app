"""G-Accounting : plan comptable, saisie et validation, garanties d'immutabilité, contre-passation,
modèles, clôture et réouverture d'exercice, états SYSCOHADA, imports des modules, écrans."""
from datetime import date

import pytest
from django.urls import reverse

from apps.accounting import reports as R
from apps.accounting import services as S
from apps.accounting.models import Account, Entry, EntryLine, EntryTemplate, FiscalYear, ImportBatch, Journal
from apps.core.errors import BusinessError
from conftest import H
from tests_support.accounting import post, setup_accounting


@pytest.fixture
def acc(seeded):
    return setup_accounting(seeded)


def C(acc):
    return acc["admin"].company


def test_enable_seeds_reference_data_idempotently(acc):
    from django.core.management import call_command
    c = C(acc)
    n = Account.objects.filter(company=c).count()
    call_command("enable_accounting", verbosity=0)
    assert Account.objects.filter(company=c).count() == n > 200
    a = Account.objects.get(company=c, number="5711")
    assert a.is_leaf and a.parent.number == "571" and not a.parent.is_leaf
    assert set(Journal.objects.filter(company=c).values_list("code", flat=True)) >= {"AN", "CLO", "OD", "ACH", "BKG", "PAIE"}
    assert acc["year"].status == "OPEN" and S.settings_for(c).current_year == acc["year"]
    assert EntryTemplate.objects.get(company=c, code="CARBU").lines.count() == 3
    # aucune donnée propre à une société n'est semée
    assert not Account.objects.filter(company=c, label__icontains="Afriland").exists()


def test_validate_numbers_and_balance_rules(acc):
    e = post(acc, [("5711", 100000, 0), ("1013", 0, 100000)], validate=False)
    assert e.status == "DRAFT" and e.number.endswith(f"/{acc['year'].year}") and not e.journal_number
    S.validate_entry(C(acc), acc["admin"], e)
    assert e.status == "VALIDATED" and e.journal_number == f"OD-0001/{acc['year'].year % 100:02d}"
    with pytest.raises(S.EntryInvalid) as x:
        post(acc, [("5711", 100000, 0), ("1013", 0, 99000)])
    assert "Écriture déséquilibrée : écart de 1 000 XAF au débit." in x.value.errors
    with pytest.raises(S.EntryInvalid) as x:
        post(acc, [("571", 1000, 0), ("1013", 0, 1000)])  # compte non final
    assert x.value.line_errors[0] == "Compte non final (utilisez un sous-compte)"
    Account.objects.filter(company=C(acc), number="57").update(status="CLOSED")  # fermer un parent bloque les enfants
    with pytest.raises(S.EntryInvalid) as x:
        post(acc, [("5711", 1000, 0), ("1013", 0, 1000)])
    assert x.value.line_errors[0] == "Compte fermé"


def test_database_guarantees(acc):
    e = post(acc, [("5711", 5000, 0), ("7061", 0, 5000)])
    line = e.lines.first()
    line.debit = 6000
    with pytest.raises(BusinessError):  # ligne d'une écriture validée : immuable
        line.save()
    d = post(acc, [("5711", 5000, 0), ("7061", 0, 5000)], validate=False)
    EntryLine.objects.filter(entry=d, debit__gt=0).update(debit=7000)  # déséquilibre « en douce »
    d.status = "VALIDATED"
    with pytest.raises(BusinessError):  # le modèle refuse une écriture validée déséquilibrée
        d.save()


def test_posted_entry_keeps_number_and_reverses_without_invalidation(acc):
    c, u = C(acc), acc["admin"]
    e = post(acc, [("6053", 20000, 0), ("5711", 0, 20000)])
    no = e.journal_number
    with pytest.raises(BusinessError):
        S.invalidate_entry(c, u, e, "erreur de compte")
    e.refresh_from_db()
    assert e.status == "VALIDATED"
    S.validate_entry(c, u, e)
    assert e.journal_number == no  # numérotation sans trou
    rev = S.reverse_entry(c, u, e, on=date(acc["year"].year, 3, 20), reason="Erreur de compte")
    assert rev.status == "DRAFT" and rev.reversal_of == e
    assert [(l.account.number, l.debit, l.credit) for l in rev.lines.all()] == [("6053", 0, 20000), ("5711", 20000, 0)]
    with pytest.raises(BusinessError):
        S.reverse_entry(c, u, e, reason="Repeated request")


def test_account_tree_and_series(acc):
    c, u = C(acc), acc["admin"]
    a = Account(company=c, number="99", label="x")
    with pytest.raises(BusinessError) as x:
        S.check_account(c, a, True)
    assert x.value.code == "ACCOUNT_NO_PARENT"
    post(acc, [("4011", 1000, 0), ("5711", 0, 1000)])
    with pytest.raises(BusinessError) as x:
        S.check_account(c, Account(company=c, number="40111", label="y"), True)
    assert x.value.code == "ACCOUNT_POSTED"
    base = Account.objects.get(company=c, number="4111")
    assert S.create_series(c, u, base, 3, 1) == 3
    base.refresh_from_db()
    assert not base.is_leaf
    assert list(Account.objects.filter(company=c, number__startswith="4111").values_list("number", flat=True)) == \
        ["4111", "4111001", "4111002", "4111003"]
    assert S.resolve_account(c, "4111").number == "4111001"


def test_controlled_template_and_journal_prefixes(acc):
    c = C(acc)
    t = EntryTemplate.objects.get(company=c, code="VERS")
    lines = S.template_lines_for_entry(c, t)
    assert [l["account"] for l in lines] == ["5211" if Account.objects.filter(company=c, number="5211").exists() else "521", "5711"]
    header = {"date": date(acc["year"].year, 4, 1), "journal": Journal.objects.get(company=c, code="OD"), "branch": acc["branch"],
              "template": t, "label": "Versement", "detail": ""}
    with pytest.raises(S.EntryInvalid) as x:  # compte hors modèle
        S.save_entry(c, acc["admin"], None, header, [{"account": "5711", "label": "", "debit": 10, "credit": 0},
                                                      {"account": "6053", "label": "", "debit": 0, "credit": 10}])
    assert "Compte hors modèle" in x.value.line_errors[1]
    with pytest.raises(S.EntryInvalid) as x:  # journal Banque : doit mouvementer un compte 52
        post(acc, [("6053", 10, 0), ("5711", 0, 10)], journal="BQ")
    assert any("doit mouvementer un compte 52" in m for m in x.value.errors)


def _year_with_activity(acc):
    post(acc, [("5711", 1_000_000, 0), ("1013", 0, 1_000_000)], label="Apport en capital")
    post(acc, [("5711", 500_000, 0), ("7061", 0, 500_000)], label="Billetterie")
    post(acc, [("6053", 200_000, 0), ("5711", 0, 200_000)], label="Carburant")


def test_statements_balance(acc):
    c = C(acc)
    _year_with_activity(acc)
    y = acc["year"]
    p = {"year": y, "du": y.start_date, "au": y.end_date, "branch": None}
    b = R.bilan(c, p)
    assert b["ok"] and b["result"] == 300_000 and b["net"] == 1_300_000
    v = R.resultat(c, p)["values"]
    assert v["XB"] == 500_000 and v["XI"] == 300_000
    bal = R.balance(c, dict(p, mode="final"))
    foot = bal["tables"][0]["foot"]
    assert foot[4] == foot[5] == 1_700_000 and foot[6] == foot[7]
    rel = R.releve(c, dict(p, account=Account.objects.get(company=c, number="5711")))
    assert rel["meta"][3] == ("Solde final", "1 300 000 D")


def test_close_and_reopen_year(acc):
    c, u, y = C(acc), acc["admin"], acc["year"]
    _year_with_activity(acc)
    draft = post(acc, [("5711", 1, 0), ("7061", 0, 1)], validate=False)
    assert not S.closing_preview(c, y)["ok"]
    with pytest.raises(BusinessError):
        S.close_year(c, u, y)
    draft.soft_delete()
    with pytest.raises(BusinessError) as x:  # exercice pas encore terminé : clôture anticipée à confirmer
        S.close_year(c, u, y)
    assert x.value.code == "YEAR_NOT_ENDED"
    out = S.close_year(c, u, y, early_ok=True)
    y.refresh_from_db()
    nxt = out["next"]
    assert y.status == "CLOSED" and y.result_amount == 300_000 and nxt.year == y.year + 1
    assert S.settings_for(c).current_year == nxt
    an = {l.account.number: (l.debit, l.credit) for l in out["opening"].lines.all()}
    assert an == {"5711": (1_300_000, 0), "1013": (0, 1_000_000), "131": (0, 300_000)}
    with pytest.raises(BusinessError):  # exercice clôturé : plus d'invalidation
        S.invalidate_entry(c, u, Entry.objects.filter(fiscal_year=y, system_kind="").first(), "x")
    b = R.bilan(c, {"year": nxt, "du": nxt.start_date, "au": nxt.start_date, "branch": None})
    assert b["ok"] and b["net"] == 1_300_000 and b["result"] == 0
    S.reopen_year(c, u, y, "correction")
    y.refresh_from_db()
    assert y.status == "OPEN" and S.settings_for(c).current_year == y
    for original in (out['closing'],out['opening']):
        original.refresh_from_db()
        assert original.status=='VALIDATED' and not original.is_deleted
        assert Entry.objects.get(reversal_of=original).status=='VALIDATED'


def test_import_booking_idempotent_and_batch_lifecycle(acc):
    from apps.treasury.models import Payment
    from tests_support.booking import setup_booking
    c, u = C(acc), acc["admin"]
    bk = setup_booking(c)
    y = acc["year"].year
    when = __import__("datetime").datetime(y, 11, 10, 10, tzinfo=__import__("datetime").timezone.utc)
    Payment.objects.create(company=c, source="TICKET", treasury=bk["desk"], session=bk["session"], amount=6000, mode="CASH", at=when)
    Payment.objects.create(company=c, source="TICKET", treasury=bk["desk"], session=bk["session"], amount=3000, mode="MOMO", at=when)
    Payment.objects.create(company=c, source="PARCEL", treasury=bk["desk"], session=bk["session"], amount=11925, mode="CASH", at=when)
    journal = Journal.objects.get(company=c, code="BKG")
    d1, d2 = date(y, 11, 1), date(y, 11, 30)
    batch, p = __import__("apps.accounting.imports", fromlist=["run"]).run(c, u, "G_BOOKING", "TICKETS", d1, d2, journal)
    e = batch.entries.get()
    got = {(l.account.number, l.debit, l.credit) for l in e.lines.all()}
    assert got == {("5711", 6000, 0), ("5531", 3000, 0), ("7061", 0, 9000)} and e.status == "DRAFT"
    from apps.accounting import imports as I
    with pytest.raises(BusinessError) as x:
        I.preview(c, "G_BOOKING", "TICKETS", d1, d2)
    assert x.value.code == "DUPLICATE_IMPORT"
    batch2, _ = I.run(c, u, "G_BOOKING", "PARCELS", d1, d2, journal)
    got = {(l.account.number, l.debit, l.credit) for l in batch2.entries.get().lines.all()}
    assert got == {("5711", 11925, 0), ("7063", 0, 10000), ("4431", 0, 1925)}
    S.validate_batch(c, u, batch)
    batch.refresh_from_db()
    assert batch.status == "VALIDATED" and batch.entries.get().status == "VALIDATED"
    assert not S.can_delete_batch(batch)[0]
    with pytest.raises(BusinessError):S.invalidate_batch(c,u,batch,"reprise")
    with pytest.raises(BusinessError):S.delete_batch(c,u,batch)
    assert S.reverse_batch(c,u,batch,"reprise") == 1
    assert S.reverse_batch(c,u,batch,"reprise") == 0
    S.validate_batch(c,u,batch)
    e.refresh_from_db()
    assert e.status=='VALIDATED' and not e.is_deleted
    assert batch.entries.get(reversal_of=e).status=='VALIDATED'
    with pytest.raises(BusinessError) as replay:I.preview(c,"G_BOOKING","TICKETS",d1,d2)
    assert replay.value.code=='DUPLICATE_IMPORT' # preserved evidence never becomes a fresh import


def test_import_payroll_matches_payslip(acc):
    from apps.accounting import imports as I
    from apps.payroll import services as P
    from tests_support.hr import setup_hr
    c, u = C(acc), acc["admin"]
    hr = setup_hr(c)
    P.simulate(c, "2026-11", u)
    P.validate_payslips(c, "2026-11", None, u)
    batch, p = I.run(c, u, "G_HR", "PAYROLL", date(2026, 11, 1), date(2026, 11, 30), Journal.objects.get(company=c, code="PAIE"))
    e = batch.entries.get()
    assert e.total_debit == e.total_credit == 738_760 + 112_196
    net = sum(l.credit for l in e.lines.all() if l.account.number == "4221")
    assert net == 603_915 and not p["warnings"]
    S.validate_batch(c, u, batch)
    assert batch.status == "VALIDATED"


def test_screens_and_permissions(acc, admin_client):
    from apps.iam.models import User
    c = C(acc)
    e = post(acc, [("5711", 1000, 0), ("7061", 0, 1000)])
    urls = [reverse("accounting:dashboard"), reverse("accounting:settings"), reverse("acc-exercices-list"),
            reverse("acc-plan-list") + "?filter=5", reverse("acc-journaux-list"), reverse("acc-modeles-list"),
            reverse("acc-operations-list"), reverse("acc-transactions-list")]
    urls += [reverse("accounting:report", args=[k]) + "?go=1&compte=5711" for k, _, _ in R.REPORTS]
    for u in urls:
        r = admin_client.get(u)
        assert r.status_code == 200, (u, r.status_code)
    for u in (reverse("acc-operations-new"), reverse("acc-operations-detail", args=[e.pk]),
              reverse("acc-operations-edit", args=[e.pk]), reverse("acc-exercices-close", args=[acc["year"].pk]),
              reverse("acc-transactions-import"), reverse("acc-plan-new"),
              reverse("acc-modeles-lines", args=[EntryTemplate.objects.get(company=c, code="CARBU").pk]),
              reverse("acc-operations-new") + f"?template={EntryTemplate.objects.get(company=c, code='CARBU').pk}"):
        r = admin_client.get(u, **H)
        assert r.status_code == 200, (u, r.status_code)
    r = admin_client.get(reverse("accounting:report", args=["balance"]) + "?go=1&fmt=csv")
    assert r.status_code == 200 and r["Content-Type"].startswith("text/csv")
    from django.test import Client
    from conftest import login
    other = User.objects.get(company=c, username="nourouddine")  # chef d'agence : aucun droit comptable
    cl = Client()
    assert login(cl, other.username).status_code == 302
    assert cl.get(reverse("acc-operations-list")).status_code == 403
    assert cl.get(reverse("accounting:report", args=["bilan"])).status_code == 403


def test_editor_post_creates_and_validates(acc, admin_client):
    c = C(acc)
    url = reverse("acc-operations-new")
    data = {"date": f"{acc['year'].year}-05-02", "journal": str(Journal.objects.get(company=c, code="OD").pk),
            "branch": str(acc["branch"].pk), "label": "Achat fournitures", "detail": "",
            "acc": ["6055", "5711"], "lbl": ["", ""], "deb": ["15 000", ""], "cre": ["", "15 000"], "_action": "validate"}
    r = admin_client.post(url, data, **H)
    assert r.status_code == 200 and "redirect" in r.json(), r.content[:400]
    e = Entry.objects.get(company=c, label="Achat fournitures")
    assert e.status == "VALIDATED" and e.total_debit == 15000
    data.update(cre=["", "14 000"], label="Déséquilibrée")
    r = admin_client.post(url, data, **H)
    assert r.status_code == 422 and "Écriture déséquilibrée" in r.content.decode()


# ─── Rapport QA comptabilité (ACC-01, C-01 à C-03) ───────────────────────────
def test_dashboard_uses_its_cutoff_and_net_treasury(acc, admin_client):
    """ACC-01 : une écriture validée postérieure à l'arrêté n'entre pas dans le tableau de bord.
    C-01 : la trésorerie affichée est nette (découverts déduits) et le découvert est signalé."""
    from datetime import timedelta
    from django.utils import timezone
    y = acc["year"]
    today = timezone.localdate()
    if not (y.start_date <= today < y.end_date):
        pytest.skip("l'exercice courant doit contenir aujourd'hui et le lendemain")
    post(acc, [("5711", 50_000, 0), ("7061", 0, 50_000)], on=today)
    post(acc, [("6053", 70_000, 0), ("5711", 0, 70_000)], on=today)          # caisse créditrice : découvert de 20 000
    post(acc, [("6611", 354_902, 0), ("4221", 0, 354_902)], on=today + timedelta(days=1))  # postérieure à l'arrêté
    r = admin_client.get(reverse("accounting:dashboard"))
    ctx = r.context
    assert ctx["cutoff"] == today and ctx["n_future"] == 1
    assert ctx["result"] == -20_000  # = compte de résultat au même arrêté
    v = R.result_values(C(acc), y, today)
    assert v["XI"] == ctx["result"]
    assert ctx["cash"] == -20_000 and ctx["overdraft"] == 20_000
    import re
    html = r.content.decode()
    assert "Trésorerie nette" in html and re.search(r"dont découverts 20\D000 XAF", html) and "postérieure(s) non comprise(s)" in html


def test_negative_amount_is_rejected_not_normalised(acc, admin_client):
    """C-02 : « -100 » n'est plus converti en 100 : la ligne est refusée avec une explication."""
    c = C(acc)
    data = {"date": f"{acc['year'].year}-05-02", "journal": str(Journal.objects.get(company=c, code="OD").pk),
            "branch": str(acc["branch"].pk), "label": "Montants signés", "detail": "",
            "acc": ["6055", "5711"], "lbl": ["", ""], "deb": ["-100", ""], "cre": ["", "-100"], "_action": "draft"}
    r = admin_client.post(reverse("acc-operations-new"), data, **H)
    assert r.status_code == 422 and "Montant négatif" in r.content.decode()
    assert not Entry.objects.filter(company=c, label="Montants signés").exists()
    assert S.parse_amount("-100") == 100 and S.parse_amount("−100", signed=True) == -100


def test_closing_respects_chronology(acc):
    """C-03 : on ne clôture pas un exercice tant qu'un exercice antérieur est ouvert ; une clôture
    anticipée (avant la date de fin) doit être confirmée."""
    c, u, y = C(acc), acc["admin"], acc["year"]
    nxt = FiscalYear.objects.create(company=c, year=y.year + 1, start_date=date(y.year + 1, 1, 1), end_date=date(y.year + 1, 12, 31))
    p = S.closing_preview(c, nxt)
    assert not p["ok"] and any(ch["label"] == "Chronologie" and not ch["ok"] for ch in p["checks"])
    with pytest.raises(BusinessError) as x:
        S.close_year(c, u, nxt, early_ok=True)
    assert "encore ouvert" in x.value.message
    assert S.closing_preview(c, y)["ok"]
