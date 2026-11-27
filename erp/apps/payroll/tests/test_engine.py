"""Moteur de paie : l'exemple chiffré de la spécification (§11.3) est la référence."""
import pytest

from apps.hr import scales
from apps.hr.rules import evaluate
from tests_support.hr import setup_hr


@pytest.fixture
def hr(seeded):
    return setup_hr(seeded)


def test_worked_example(hr):
    from apps.payroll.services import simulate
    from apps.payroll.models import Payslip
    run = simulate(hr["admin"].company, "2026-11", hr["admin"])
    ps = Payslip.objects.get(contract=hr["contract"], period__period="2026-11")
    lines = {l.code: l for l in ps.lines.all()}
    assert lines["PRMANC"].employee_amount == 21760
    assert ps.gross == 738760
    assert ps.cnps_base == 723760
    assert {k: lines[k].employee_amount for k in ("CNPS", "IRPP", "CAC", "CFC", "RAV", "TDL")} == \
        {"CNPS": 30398, "IRPP": 77099, "CAC": 7710, "CFC": 7388, "RAV": 9750, "TDL": 2500}
    assert ps.employee_deductions == 134845
    assert ps.net == 603915
    assert ps.employer_charges == 112196
    assert run.status == "DONE"


def test_scale_boundaries():
    irpp = [{"low": 0, "high": 2000000, "rate": 10, "fixed": 0}, {"low": 2000001, "high": 3000000, "rate": 15, "fixed": 0},
            {"low": 3000001, "high": 5000000, "rate": 25, "fixed": 0}, {"low": 5000001, "high": 999999999, "rate": 35, "fixed": 0}]
    assert scales.apply(irpp, 2000000) == 200000
    assert scales.apply(irpp, 3000000) == 350000
    assert scales.apply(irpp, 0) == 0
    tdl = [{"low": 0, "high": 62000, "rate": 0, "fixed": 0}, {"low": 62001, "high": 75000, "rate": 0, "fixed": 250}]
    assert scales.apply(tdl, 62000) == 0 and scales.apply(tdl, 62001) == 250


def test_rule_language_and_sandbox():
    from apps.core.errors import BusinessError
    src = "// x\nif (ANCIENNETE < p.seuil) return 0;\nconst taux = p.taux + Math.floor((ANCIENNETE - p.seuil) / 2) * p.pas;\nreturn SALBASE * taux / 100;"
    assert evaluate(src, {"ANCIENNETE": 6.1, "SALBASE": 100000}, "seuil=2;taux=4;pas=2") == 8000
    assert evaluate(src, {"ANCIENNETE": 1, "SALBASE": 100000}, "seuil=2;taux=4;pas=2") == 0
    assert evaluate("return x > 3 ? 1 : 2;", {"x": 5}) == 1
    for bad in ("return __import__('os');", "return SALBASE.__class__;", "while (1) {}", "return (1;"):
        with pytest.raises(BusinessError):
            evaluate(bad, {"SALBASE": 1})
