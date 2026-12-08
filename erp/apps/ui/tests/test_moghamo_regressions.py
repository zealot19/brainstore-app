"""Régressions de la simulation MOGHAMO du 06–07/12/2026 (MOG-01 à MOG-07)."""
from datetime import timedelta
from decimal import Decimal

import pytest
from django.urls import reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from conftest import H, PWD, login
from tests_support.booking import setup_booking
from tests_support.business import setup_business
from tests_support.hr import setup_hr


def _user(company, username, profiles=(), branches=(), **kw):
    from apps.iam.models import User
    from apps.iam.services.passwords import set_password
    u = User.objects.create(company=company, username=username, last_name=username.upper(), work_email=f"{username}@test.cm",
                            default_branch=branches[0] if branches else None, **kw)
    set_password(u, PWD)
    u.profiles.set(profiles)
    u.branches.set(branches)
    return u


def _template(company, code, actor):
    from apps.iam.models import Profile
    from apps.iam.services.role_templates import create_from_templates
    create_from_templates(company, [code], actor)
    return Profile.objects.get(company=company, name=code)


# ─── MOG-01 : modèles de profils ─────────────────────────────────────────────
def test_mog01_role_templates_grant_operational_rights(seeded, admin_client):
    from apps.iam.models import Profile
    from apps.iam.services.privileges import effective
    from apps.iam.services.role_templates import TEMPLATES, create_from_templates
    b = setup_booking(seeded)
    r = admin_client.get(reverse("sec-profils-templates"), **H)
    assert r.status_code == 200 and "Agent colis" in r.content.decode()
    codes = [t[0] for t in TEMPLATES]
    r = admin_client.post(reverse("sec-profils-templates"), {"tpl": codes}, **H)
    assert r.status_code == 200, r.content
    for code in ("GUICHETIER", "AGENT COLIS", "CAISSIER CENTRAL", "ACHETEUR", "RESPONSABLE FINANCIER"):
        assert Profile.objects.get(company=seeded, name=code).privilege_grants.exists(), code
    assert create_from_templates(seeded, codes, b["admin"]) == []  # déjà créés : rien n'est écrasé
    clerk = _user(seeded, "colis.test", [Profile.objects.get(company=seeded, name="AGENT COLIS")], [b["branch"]])
    assert {"BOOKING.colis.receive", "BOOKING.colis.deliver", "BOOKING.macaisse.open"} <= effective(clerk)
    buyer = _user(seeded, "achats.test", [Profile.objects.get(company=seeded, name="ACHETEUR")], [b["branch"]])
    assert "BUSINESS.reglements.create" not in effective(buyer)


def test_mog01_existing_profile_completed_without_losing_custom_rights(seeded, admin_client):
    from apps.iam.models import Profile
    from apps.iam.services.privileges import effective, profile_tree, save_profile_tree, tree_codes
    from apps.iam.services.profiles import save_profile
    b = setup_booking(seeded)
    # Profil COMPTABLE préexistant (retest du 07/12) : quelques droits du plan comptable + un droit personnalisé
    p = (Profile.objects.filter(company=seeded, name="COMPTABLE").first()
         or save_profile(Profile(company=seeded, name="COMPTABLE"), True))
    save_profile_tree(p, {"modules": ["ACCOUNTING", "BOOKING"],
                          "functions": {"ACCOUNTING": ["plan_comptable"], "BOOKING": ["statistique"]},
                          "privileges": {"ACCOUNTING/plan_comptable": ["read"], "BOOKING/statistique": ["read"]}}, b["admin"])
    accountant = _user(seeded, "compta.test", [p], [b["branch"]])
    assert "ACCOUNTING.ecritures.create" not in effective(accountant)
    html = admin_client.get(reverse("sec-profils-templates"), **H).content.decode()
    assert "Droits manquants" in html and 'name="fill" value="COMPTABLE"' in html
    r = admin_client.post(reverse("sec-profils-templates"), {"fill": ["COMPTABLE"]}, **H)
    assert r.status_code == 200, r.content
    codes = tree_codes(profile_tree(p))
    assert "BOOKING.statistique.read" in codes  # droit personnalisé conservé
    assert {"ACCOUNTING.ecritures.create", "ACCOUNTING.transactions.read", "HRPAYROLL.paiements.create"} <= effective(accountant)
    assert Profile.objects.filter(company=seeded, name="COMPTABLE").count() == 1
    r = admin_client.post(reverse("sec-profils-templates"), {"fill": ["COMPTABLE"]}, **H)
    assert r.status_code != 200  # déjà à jour : rien à faire


# ─── MOG-03 : chauffeur obligatoire au départ ───────────────────────────────
def test_mog03_departure_requires_a_driver(seeded):
    from apps.transport.services import settings_for
    from apps.trips import services as T
    b = setup_booking(seeded)
    trip = b["trip"]
    st = settings_for(seeded)
    st.predeparture_check_required = False
    st.save()
    trip.crew.clear()
    with pytest.raises(BusinessError) as e:
        T.start(trip, "", b["admin"])
    assert e.value.code == "NO_DRIVER"
    trip.crew.set([b["driver"]])
    T.start(trip, "", b["admin"])
    trip.refresh_from_db()
    assert trip.status == "DEPARTED"


# ─── MOG-04 : réception d'un colis par l'agence de destination ───────────────
def test_mog04_destination_branch_receives_and_delivers_parcel(seeded, admin_client, client):
    from apps.core.models import Branch
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    from apps.transport.services import settings_for
    from apps.treasury.models import Treasury
    from apps.treasury.services import open_cash_session
    from apps.trips import services as T
    b = setup_booking(seeded)
    yde = Branch.objects.create(company=seeded, code="YDE2", name="Agence Yaoundé", city="Yaoundé")
    b["stations"]["YDE"].branch = yde
    b["stations"]["YDE"].save()
    data = {"route": b["route"].pk, "to_station": b["stations"]["YDE"].pk, "type": ParcelType.objects.get(code="STD").pk,
            "sender_phone": "677000000", "sender_name": "MBALLA", "recipient_phone": "690000000", "recipient_name": "NGO",
            "count": 1, "declared_value": 50000, "weight": 5, "weight_unit": "kg", "description": "Pièces",
            "payment_mode": "ON_ARRIVAL", "treasury": b["desk"].pk}
    assert admin_client.post(reverse("bk-colis-new"), data, **H).status_code == 200
    p = Parcel.objects.get()
    assert p.branch_id != yde.pk  # colis enregistré par une autre agence
    admin_client.post(reverse("courier:ship") + f"?trip={b['trip'].pk}", {"op": "ship", "parcels": [p.pk]}, **H)
    st = settings_for(seeded)
    st.predeparture_check_required = False
    st.save()
    T.start(b["trip"], "", b["admin"])
    T.arrive(b["trip"], "", b["admin"])
    clerk = _user(seeded, "colis.yaounde", [_template(seeded, "AGENT COLIS", b["admin"])], [yde])
    desk = Treasury.objects.create(company=seeded, branch=yde, code="GY1", label="Guichet colis Yaoundé", nature="COUNTER")
    desk.managers.add(clerk)
    open_cash_session(desk, clerk, 0)
    assert login(client, "colis.yaounde").status_code == 302
    assert p.number in client.get(reverse("courier:receive")).content.decode()
    r = client.post(reverse("courier:receive"), {"parcel": p.pk, "received": 1, "lost": 0, "damaged": 0}, **H)
    assert r.status_code == 200, r.content
    r = client.post(reverse("courier:deliver"), {"parcel": p.pk, "id_number": "CNI9", "desk": desk.pk}, **H)
    assert r.status_code == 200, r.content
    p.refresh_from_db()
    assert p.status == "DELIVERED" and p.payments.filter(amount=p.price).exists()


def test_mog04_other_branch_still_cannot_see_parcel(seeded, client):
    from apps.core.models import Branch
    from apps.courier.models import Parcel
    from apps.transport.models import ParcelType
    b = setup_booking(seeded)
    other = Branch.objects.create(company=seeded, code="GAR", name="Agence Garoua", city="Garoua")
    p = Parcel.objects.create(company=seeded, branch=b["branch"], route=b["route"], to_station=b["stations"]["YDE"],
                              type=ParcelType.objects.get(code="STD"), sender_name="A", sender_phone="677000000",
                              recipient_name="B", recipient_phone="690000000", number="X1", price=500)
    _user(seeded, "colis.garoua", [_template(seeded, "AGENT COLIS", b["admin"])], [other])
    login(client, "colis.garoua")
    assert client.post(reverse("courier:receive"), {"parcel": p.pk, "received": 1}, **H).status_code == 404


# ─── MOG-05 : une avance sur facture est un règlement ───────────────────────
def test_mog05_invoice_advance_needs_settlement_right(seeded):
    from apps.business import documents as DOC
    from apps.business.models import Document
    b = setup_business(seeded)
    buyer = _user(seeded, "achats.test", [_template(seeded, "ACHETEUR", b["admin"])], [b["branch"]])
    h = DOC.defaults(seeded, "PURCHASE", "INVOICE", b["supplier"])
    h.update(branch=b["branch"], partner=b["supplier"])
    rows = [{"ref": b["filter"].ref, "qty": 5, "unit_price": 9000, "rate": 0}]
    with pytest.raises(DOC.DocInvalid) as e:
        DOC.save_document(seeded, buyer, None, "PURCHASE", "INVOICE", dict(h, advance=500, advance_treasury=b["bank"]), rows)
    assert any("Règlements" in x for x in e.value.errors)
    doc = DOC.save_document(seeded, buyer, None, "PURCHASE", "INVOICE", h, rows)  # sans avance : permis
    assert doc.advance == 0 and doc.advance_operation_id is None
    doc = DOC.save_document(seeded, b["admin"], None, "PURCHASE", "INVOICE", dict(h, advance=500, advance_treasury=b["bank"]),
                            rows)
    assert Document.objects.get(pk=doc.pk).advance_operation_id


# ─── MOG-06 : la paie ne décaisse pas au-delà des fonds disponibles ──────────
def test_mog06_payroll_payment_refused_when_funds_insufficient(seeded):
    from apps.payroll import services as P
    from apps.treasury.services import balance
    hr = setup_hr(seeded)
    pay = P.draft_payment(seeded, "LEAVE_ALLOWANCE", 241463, "CASH", hr["cash"], person=hr["person"])
    with pytest.raises(BusinessError) as e:
        P.validate_payment(pay, hr["admin"])
    assert e.value.code == "TREASURY_MIN_BALANCE"
    pay.refresh_from_db()
    assert pay.status == "DRAFT" and balance(hr["cash"]) == 0
    hr["cash"].opening_balance = 300000
    hr["cash"].save()
    P.validate_payment(pay, hr["admin"])
    assert balance(hr["cash"]) == 300000 - 241463


# ─── MOG-07 : libre-service RH de l'employé ─────────────────────────────────
def test_mog07_employee_sees_own_payslips_and_requests_leave(seeded, client):
    from apps.hr.models import LeaveRequest
    from apps.payroll import services as P
    from apps.payroll.models import Payslip
    hr = setup_hr(seeded)
    key = P.current_key()
    P.simulate(seeded, key, hr["admin"])
    P.validate_payslips(seeded, key, None, hr["admin"])
    mine = Payslip.objects.get(person=hr["person"], period__period=key)
    _user(seeded, "employe", branches=[hr["branch"]], employee_no=hr["person"].matricule)
    assert login(client, "employe").status_code == 302
    html = client.get(reverse("espace:my_payslips")).content.decode()
    assert reverse("espace:my_payslip", args=[mine.pk]) in html
    assert client.get(reverse("espace:my_payslip", args=[mine.pk]), **H).status_code == 200
    other = Payslip.objects.exclude(person=hr["person"]).first()
    if other:
        assert client.get(reverse("espace:my_payslip", args=[other.pk]), **H).status_code == 404
    assert client.get(reverse("payroll:salaries")).status_code == 403  # pas d'accès large à la paie
    start = timezone.localdate() + timedelta(days=30)
    r = client.post(reverse("espace:my_leaves"), {"leave_type": "ANNUAL", "start_date": start.isoformat(),
                                                   "end_date": (start + timedelta(days=3)).isoformat()}, **H)
    assert r.status_code == 200, r.content
    leave = LeaveRequest.objects.get(contract=hr["contract"])
    assert leave.status == "PENDING" and leave.days > Decimal(0)


def test_mog07_unlinked_employee_sees_guidance(seeded, client):
    setup_hr(seeded)
    _user(seeded, "inconnu", employee_no="ZZZ999")
    login(client, "inconnu")
    assert "Aucune fiche du personnel" in client.get(reverse("espace:my_payslips")).content.decode()
    assert "Aucun contrat actif" in client.get(reverse("espace:my_leaves")).content.decode()
