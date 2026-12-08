"""Jeu d'essai G-Business pour les tests : module activé, un client, un fournisseur, deux articles stockés,
un service, une banque et une caisse, et du stock initial."""
from decimal import Decimal

from django.core.management import call_command

from apps.core.models import Branch
from apps.iam.models import User


def setup_business(company):
    from apps.business import stock as STK
    from apps.business.models import Article, Family, Partner, Unit, Warehouse
    from apps.treasury.models import Treasury
    call_command("enable_business", verbosity=0)
    admin = User.objects.get(company=company, username="admin")
    branch = Branch.objects.filter(company=company).first()
    wh = Warehouse.objects.get(company=company, code="MAG1")
    p = Unit.objects.get(company=company, code="p")
    fam = Family.objects.get(company=company, code="PIECES")
    cust = Partner.objects.create(company=company, role="CUSTOMER", code="CLT-001", name="SOCIETE CLIENTE", registered=True,
                                  credit_limit=5_000_000, payment_days=30, branch=branch)
    supp = Partner.objects.create(company=company, role="SUPPLIER", code="SUP-001", name="FOURNISSEUR PIECES", branch=branch)
    filt = Article.objects.create(company=company, ref="FH-YUT", name="Filtre à huile", family=fam, unit=p,
                                  purchase_price=Decimal("9000"), sale_price=Decimal("14500"), min_price=Decimal("12000"))
    loc = Article.objects.create(company=company, ref="LOC-70", name="Location bus 70 places (jour)", kind="SERVICE", unit=p,
                                 sale_price=Decimal("350000"), recurring=True, period="MONTH")
    oil = Article.objects.create(company=company, ref="HUI-15W", name="Huile moteur 15W40", family=fam, unit=p,
                                 purchase_price=Decimal("3000"), sale_price=Decimal("4500"), expires=True)
    bank = Treasury.objects.create(company=company, branch=branch, kind="BANK", code="BQ-BIZ", label="Banque commerciale",
                                   gl_account="521", opening_balance=10_000_000)
    desk = Treasury.objects.create(company=company, branch=branch, kind="CASH", code="BOUTIQUE", label="Caisse boutique",
                                   gl_account="571")
    desk.managers.add(admin)
    STK.entry(company, filt, wh, 10, Decimal("9000"), "OPENING", user=admin)
    from datetime import date, timedelta
    from django.utils import timezone
    t = timezone.localdate()
    STK.entry(company, oil, wh, 5, Decimal("3000"), "OPENING", expiry=t + timedelta(days=200), user=admin)
    STK.entry(company, oil, wh, 5, Decimal("3200"), "OPENING", expiry=t + timedelta(days=20), user=admin)
    return {"admin": admin, "branch": branch, "wh": wh, "customer": cust, "supplier": supp, "filter": filt, "rental": loc,
            "oil": oil, "bank": bank, "desk": desk}
