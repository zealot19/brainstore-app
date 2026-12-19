"""Règles métier G-HR & Payroll : matricules, contrats, congés, absences, verrou de période, prêts,
mouvements de carrière, paiements (trésorerie, séparation des tâches), solde de tout compte."""
from datetime import date

import pytest
from django.urls import reverse

from apps.core.errors import BusinessError
from conftest import H
from tests_support.hr import setup_hr

KEY = "2026-11"


@pytest.fixture
def hr(seeded):
    return setup_hr(seeded)


def slip(contract, key=KEY):
    from apps.payroll.models import Payslip
    return Payslip.objects.get(contract=contract, period__period=key)


def sim(hr, key=KEY):
    from apps.payroll.services import simulate
    return simulate(hr["admin"].company, key, hr["admin"])


def test_matricule_auto_and_manual(hr, admin_client):
    from apps.hr.models import Person
    from apps.hr.services import settings_for
    st = settings_for(hr["admin"].company)
    st.matricule_last = 662
    st.save()
    data = {"last_name": "essomba", "first_name": "Paul", "birth_country": "CM", "birth_date": "1990-01-01", "sex": "M",
            "marital_status": "SINGLE", "children_count": 0, "phone1": "699000002"}
    assert admin_client.post(reverse("hr-personnel-new"), data, **H).status_code == 200
    p = Person.objects.get(first_name="Paul")
    assert p.matricule == "MAT0663" and p.last_name == "ESSOMBA"
    st.matricule_mode = "MANUAL"
    st.save()
    r = admin_client.post(reverse("hr-personnel-new"), dict(data, first_name="Jean"), **H)
    assert r.status_code == 422  # matricule obligatoire en mode manuel
    r = admin_client.post(reverse("hr-personnel-new"), dict(data, first_name="Jean", matricule="MAT0663"), **H)
    assert r.status_code == 422  # déjà attribué


def test_contract_rules_and_allowance_lines(hr, admin_client):
    from apps.hr.models import Contract, ContractType, Person, SalaryCategory
    c0 = hr["contract"]
    base = {"person": hr["person"].pk, "contract_type": c0.contract_type_id, "hired_on": "2026-01-01", "start_date": "2026-01-01",
            "leave_days_per_month": "1.5", "leave_allowance_pct": "100", "branch": hr["branch"].pk, "department": hr["dept"].pk,
            "position": hr["position"].pk, "pay_kind": "MONTHLY", "base_salary": "400000", "monthly_hours": "173.33",
            "pay_mode": "TRANSFER", "bank": hr["bank"].pk}
    r = admin_client.post(reverse("hr-contrats-new"), base, **H)
    assert r.status_code == 422 and "déjà un contrat".encode() in r.content
    p2 = Person.objects.create(company=c0.company, matricule="MAT0002", last_name="FOTSO", first_name="Clarisse",
                               birth_date=date(1995, 2, 2), phone1="1")
    cat = SalaryCategory.objects.get(company=c0.company, code="X-A")
    r = admin_client.post(reverse("hr-contrats-new"), dict(base, person=p2.pk, category=cat.pk, base_salary="100000"), **H)
    assert r.status_code == 422 and b"minimum" in r.content  # grille salariale bloquante
    cdd = ContractType.objects.get(company=c0.company, code="CDD")
    r = admin_client.post(reverse("hr-contrats-new"), dict(base, person=p2.pk, contract_type=cdd.pk,
                                                           al_code=["PRISQ", "INDLOG"], al_amount=["5 000", "20000"]), **H)
    assert r.status_code == 200, r.content
    c2 = Contract.objects.get(person=p2)
    assert c2.end_date == date(2026, 12, 31)  # CDD 12 mois : fin proposée = début + 12 mois − 1 jour
    assert sorted((a.allowance.code, a.amount) for a in c2.allowances.all()) == [("INDLOG", 20000), ("PRISQ", 5000)]


def test_unpaid_absence_and_suspension_reduce_paid_days(hr):
    from apps.hr.models import Absence, Suspension
    c = hr["contract"]
    Absence.objects.create(company=c.company, contract=c, start_date=date(2026, 11, 3), end_date=date(2026, 11, 4), days=2,
                           paid=False, reason="Injustifiée", status="VALIDATED")
    Suspension.objects.create(company=c.company, contract=c, suspension_date=date(2026, 11, 10), pay_period=KEY, days=3,
                              reason="Retard répété")
    sim(hr)
    ps = slip(c)
    assert ps.paid_days == 25
    assert ps.base_amount == round(544000 * 25 / 30)


def test_leave_working_days_balance_and_payroll_allowance(hr):
    from apps.hr import services as S
    from apps.hr.models import LeaveRequest
    c = hr["contract"]
    # 2026-12-21 (lundi) → 2026-12-27 (dimanche) : 7 jours − dimanche − Noël = 5 ouvrables
    assert S.working_days(c.company, date(2026, 12, 21), date(2026, 12, 27)) == 5
    lv = LeaveRequest(company=c.company, contract=c, leave_type="ANNUAL", start_date=date(2026, 11, 16),
                      end_date=date(2026, 11, 20), days=5, pay_mode="PAYROLL", pay_period=KEY)
    lv.allowance = S.leave_allowance(c, 5)
    assert lv.allowance == round((544000 + 8000 + 150000) / 26 * 5)  # SALCONGE actuel : base + PRISQ + INDLOG
    lv.save()
    S.approve_leave(lv)
    sim(hr)
    assert slip(c).lines.get(code="CONGE").employee_amount == lv.allowance
    big = LeaveRequest(company=c.company, contract=c, leave_type="ANNUAL", start_date=date(2026, 12, 1),
                       end_date=date(2026, 12, 31), days=40, pay_mode="PAYROLL", pay_period="2026-12")
    assert any("Solde insuffisant" in w for w in S.check_leave(big))


def test_validate_close_lock_and_reopen(hr, admin_client):
    from apps.hr.models import Absence
    from apps.payroll import services as P
    c = hr["contract"]
    sim(hr)
    with pytest.raises(BusinessError):
        P.close_period(c.company, KEY, hr["admin"])  # bulletins encore simulés
    P.validate_payslips(c.company, KEY, None, hr["admin"])
    P.close_period(c.company, KEY, hr["admin"])
    assert slip(c).status == "CLOSED"
    ab = Absence(company=c.company, contract=c, start_date=date(2026, 11, 5), end_date=date(2026, 11, 5), days=1, reason="x")
    with pytest.raises(BusinessError):
        from apps.hr.services import check_absence
        check_absence(ab)  # période clôturée : lecture seule
    with pytest.raises(BusinessError):
        P.simulate(c.company, KEY, hr["admin"])
    P.reopen_period(c.company, KEY, hr["admin"])
    assert slip(c).status == "VALIDATED"


def test_loan_schedule_retention_and_reopen(hr):
    from apps.payroll import services as P
    from apps.payroll.models import Loan, Payment
    c = hr["contract"]
    ln = Loan.objects.create(company=c.company, contract=c, reason="ACPTE", amount=100000, months=3, start_period=KEY,
                             pay_mode="CASH", cash=hr["cash"])
    sched = P.loan_schedule(ln)
    assert [a for _s, _p, a in sched] == [33333, 33333, 33334]  # la dernière échéance absorbe l'arrondi
    P.approve_loan(ln)
    assert ln.installments.count() == 3
    assert Payment.objects.filter(source_type="loan", source_id=ln.pk, status="DRAFT").exists()
    sim(hr)
    ps = slip(c)
    assert ps.lines.get(code="PRET").employee_amount == 33333
    assert ps.net == 603915 - 33333
    P.validate_payslips(c.company, KEY, None, hr["admin"])
    P.close_period(c.company, KEY, hr["admin"])
    ln.refresh_from_db()
    assert ln.repaid_amount == 33333 and ln.installments.get(seq=1).status == "RETAINED"
    with pytest.raises(BusinessError):
        P.reset_loan(ln)  # mensualité déjà retenue
    P.reopen_period(c.company, KEY, hr["admin"])
    ln.refresh_from_db()
    assert ln.repaid_amount == 0


def test_career_move_apply_and_restore(hr):
    from apps.hr import services as S
    from apps.hr.models import CareerMove, Contract, Grade, Position
    c = hr["contract"]
    pos = Position.objects.create(company=c.company, code="DG", label="Directeur général")
    m = CareerMove.objects.create(company=c.company, contract=c, kind="PROMOTION", effective_date=date(2026, 11, 1),
                                  position=pos, grade=Grade.objects.get(company=c.company, sort_order=11),
                                  category=c.category, base_salary=700000)
    S.apply_move(m)
    c.refresh_from_db()
    assert c.position_id == pos.pk and c.base_salary == 700000
    demo = CareerMove(company=c.company, contract=c, kind="DEMOTION", effective_date=date(2026, 11, 2), position=pos,
                      grade=Grade.objects.get(company=c.company, sort_order=11), base_salary=700000)
    with pytest.raises(BusinessError):
        S.check_move(demo)  # rétrogradation : grade d'ordre inférieur exigé
    S.reset_move(m)
    c = Contract.objects.get(pk=c.pk)
    assert c.position_id == hr["position"].pk and c.base_salary == 544000


def test_payment_generation_validation_and_sod(hr, admin_client):
    from apps.iam.models import User
    from apps.payroll import services as P
    from apps.payroll.models import Payment
    from apps.treasury.services import balance
    c = hr["contract"]
    sim(hr)
    P.validate_payslips(c.company, KEY, None, hr["admin"])
    created = P.generate_from_payroll(c.company, KEY, hr["admin"])
    sal = next(p for p in created if p.source_type == "payroll")
    assert sal.amount == 603915 and slip(c).settlement_status == "IN_PROGRESS"
    partners = {p.partner.code: p.amount for p in created if p.partner_id}
    assert partners["CNPS"] == 30398 + 30398 + 50663 + 12666
    other = User.objects.exclude(pk=hr["admin"].pk).filter(company=c.company).first()
    other.is_superuser = False
    hr["admin"].is_superuser = False
    with pytest.raises(BusinessError):
        P.validate_payment(sal, hr["admin"])  # a validé les bulletins
    before = balance(hr["bank"])
    P.validate_payment(sal, other)
    sal.refresh_from_db()
    assert sal.status == "VALIDATED" and sal.reference.startswith("VIR-")
    assert balance(hr["bank"]) == before - 603915 and slip(c).settlement_status == "PAID"
    with pytest.raises(BusinessError):
        P.invalidate_payslips(c.company, KEY, None, hr["admin"])  # bulletin réglé
    P.invalidate_payment(sal, other, "erreur")
    assert balance(hr["bank"]) == before and slip(c).settlement_status == "IN_PROGRESS"


def test_final_settlement_on_dismissal(hr):
    from apps.hr import services as S
    c = hr["contract"]
    c.hired_on = date(2018, 1, 1)
    c.save()
    fs = S.stop_contract(c, "DISMISSAL", date(2026, 11, 15))
    labels = [l[0] for l in fs["lines"]]
    assert "Salaire au prorata" in labels and "Indemnité de licenciement" in labels
    sim(hr)
    ps = slip(c)
    assert ps.paid_days == 15 and ps.lines.filter(code="INDLIC").exists()
    with pytest.raises(BusinessError):
        S.check_contract(type(c)(company=c.company, person=c.person, contract_type=c.contract_type, hired_on=date(2026, 12, 1),
                                 start_date=date(2026, 12, 1), branch=c.branch, department=c.department, position=c.position,
                                 base_salary=10, pay_mode="TRANSFER", bank=hr["bank"], category=c.category))


def test_rule_versioning_and_schedule_validation(hr, admin_client):
    from apps.hr.models import Rule, WorkSchedule
    r = Rule.objects.get(company=hr["admin"].company, code="PRMANC")
    data = {"code": "PRMANC", "label": r.label, "active": "on", "params": "seuil=2;taux=5;pas=2", "source": r.source}
    original_params=r.params
    scheduled=dict(data,effective_from="2040-01-01",effective_until="",reason="Approved future change")
    assert admin_client.post(reverse("hr-reglementations-schedules", args=[r.pk]), scheduled, **H).status_code == 200
    r.refresh_from_db()
    assert r.current_version == 1 and r.versions.count() == 2 and r.params==original_params
    assert r.schedules.get().version.params=="seuil=2;taux=5;pas=2"
    bad = admin_client.post(reverse("hr-reglementations-schedules", args=[r.pk]),
                            dict(scheduled, source="return (1;"), **H)
    assert bad.status_code == 422
    sc = WorkSchedule.objects.get(company=hr["admin"].company, code="DEFAUT")
    r = admin_client.post(reverse("hr-emploidutemps-slots", args=[sc.pk]), {"d1_1": "08h00-12h00", "d1_2": "11h00-13h00"}, **H)
    assert r.status_code == 400  # chevauchement


def test_department_cycle_rejected(hr, admin_client):
    from apps.hr.models import Department
    a = hr["dept"]
    b = Department.objects.create(company=a.company, code="PAIE", name="Paie", parent=a)
    r = admin_client.post(reverse("hr-departements-edit", args=[a.pk]), {"code": "RH", "name": a.name, "parent": b.pk,
                                                                          "_version": a.version}, **H)
    assert r.status_code == 422
