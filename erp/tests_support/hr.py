"""Jeu d'essai G-HR pour les tests : configuration réglementaire + un DRH (exemple chiffré du §11.3)."""
from datetime import date

from django.core.management import call_command

from apps.core.models import Branch
from apps.iam.models import User


def setup_hr(company):
    from apps.hr.models import Allowance, Contract, ContractAllowance, ContractType, Department, Grade, Person, Position, \
        SalaryCategory
    from apps.treasury.models import Treasury
    call_command("enable_hr", verbosity=0)
    admin = User.objects.get(company=company, username="admin")
    branch = Branch.objects.filter(company=company).first()
    bank = Treasury.objects.create(company=company, branch=branch, kind="BANK", code="BQ01", label="Afriland First Bank",
                                   gl_account="521", rib="10005 00001 12345678901 11", nature="MAIN",
                                   opening_balance=10_000_000)
    cash = Treasury.objects.create(company=company, branch=branch, kind="CASH", code="CS01", label="Caisse siège",
                                   gl_account="571", nature="MAIN", is_main=True)
    dept = Department.objects.create(company=company, code="RH", name="Ressources humaines")
    pos = Position.objects.create(company=company, code="DRH", label="Directeur des ressources humaines",
                                  category=SalaryCategory.objects.get(company=company, code="X-A"), department=dept)
    p = Person.objects.create(company=company, matricule="MAT0001", last_name="NGONO", first_name="Herodia",
                              birth_date=date(1985, 4, 12), sex="F", phone1="+237690000001", cnps_no="123456789")
    c = Contract.objects.create(company=company, person=p, contract_type=ContractType.objects.get(company=company, code="CDI"),
                                grade=Grade.objects.get(company=company, sort_order=10), hired_on=date(2024, 6, 1),
                                start_date=date(2024, 6, 1), branch=branch, department=dept, position=pos,
                                category=pos.category, base_salary=544000, pay_mode="TRANSFER", bank=bank)
    for code, amt in (("INDTRANS", 15000), ("PRISQ", 8000), ("INDLOG", 150000)):
        ContractAllowance.objects.create(contract=c, allowance=Allowance.objects.get(company=company, code=code), amount=amt)
    return {"admin": admin, "branch": branch, "bank": bank, "cash": cash, "dept": dept, "position": pos, "person": p,
            "contract": c}
