"""QA-LOCAL-20261223-B · DEF-LOCAL-B-008 : une société sans table de correspondance (créée en ligne) importe
quand même ses recettes Transvia, avec les comptes du Paramétrage Transvia ; l'écran des correspondances
initialise et contrôle la table."""
from datetime import date, datetime, timezone as tz

import pytest
from django.urls import reverse

from apps.accounting import imports as I
from apps.accounting.models import Account, ImportSource, Journal
from apps.core.errors import BusinessError
from conftest import H
from tests_support.accounting import setup_accounting


@pytest.fixture
def acc(seeded):
    return setup_accounting(seeded)


def _sales(acc):
    from apps.treasury.models import Payment
    from tests_support.booking import setup_booking
    c = acc["admin"].company
    bk = setup_booking(c)
    when = datetime(acc["year"].year, 11, 10, 10, tzinfo=tz.utc)
    Payment.objects.create(company=c, source="TICKET", treasury=bk["desk"], session=bk["session"], amount=6000, mode="CASH", at=when)
    Payment.objects.create(company=c, source="BAGGAGE", treasury=bk["desk"], session=bk["session"], amount=1500, mode="CASH", at=when)
    return c, date(acc["year"].year, 11, 1), date(acc["year"].year, 11, 30)


def test_import_works_without_mapping_rows_and_uses_transvia_accounts(acc):
    from apps.transport.services import settings_for
    c, d1, d2 = _sales(acc)
    ImportSource.objects.filter(company=c).delete()
    Account.objects.create(company=c, number="70615", label="Billets grandes lignes", class_digit="7")
    __import__("apps.accounting.services", fromlist=["x"]).rebuild_tree(c)
    st = settings_for(c)
    st.gl_ticket = "70615"
    st.save()
    p = I.preview(c, "G_BOOKING", "TICKETS", d1, d2)
    got = {(l["account"].number, l["debit"], l["credit"]) for e in p["entries"] for l in e["lines"]}
    assert ("70615", 0, 6000) in got and ("7062", 0, 1500) in got


def test_missing_account_message_says_what_to_do(acc):
    c, d1, d2 = _sales(acc)
    Account.objects.filter(company=c, number__startswith="7062").delete()
    with pytest.raises(BusinessError) as x:
        I.preview(c, "G_BOOKING", "TICKETS", d1, d2)
    assert x.value.code == "IMPORT_MAPPING" and "BOOKING.BAGGAGE" in x.value.message
    assert "Correspondances d'import" in x.value.message


def test_mapping_screen_seeds_and_refuses_unknown_account(acc, admin_client):
    client = admin_client
    c = acc["admin"].company
    ImportSource.objects.filter(company=c).delete()
    r = client.get(reverse("acc-correspondances-list"))
    assert r.status_code == 200 and ImportSource.objects.filter(company=c).count() == len(I.DEFAULT_SOURCES)
    row = ImportSource.objects.get(company=c, source_code="BOOKING.TICKETS")
    r = client.post(reverse("acc-correspondances-edit", args=[row.pk]), {"account": "7999"}, **H)
    assert r.status_code in (200, 422)
    row.refresh_from_db()
    assert row.account == "7061"
    r = client.post(reverse("acc-correspondances-edit", args=[row.pk]), {"account": "7062"}, **H)
    assert r.status_code in (200, 302)
    row.refresh_from_db()
    assert row.account == "7062"
