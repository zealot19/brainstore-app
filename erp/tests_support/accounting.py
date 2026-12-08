"""Jeu d'essai G-Accounting pour les tests : module activé (plan SYSCOHADA, journaux, modèles, exercice en cours)
et un utilitaire de saisie d'écritures validées."""
from datetime import date

from django.core.management import call_command

from apps.core.models import Branch
from apps.iam.models import User


def setup_accounting(company):
    from apps.accounting import services as S
    call_command("enable_accounting", verbosity=0)
    admin = User.objects.get(company=company, username="admin")
    return {"admin": admin, "branch": Branch.objects.filter(company=company).first(), "year": S.current_year(company)}


def post(ctx, lines, label="Écriture de test", on=None, journal="OD", validate=True):
    """lines = [(compte, débit, crédit)] → écriture (validée par défaut)."""
    from apps.accounting import services as S
    from apps.accounting.models import Journal
    company = ctx["admin"].company
    header = {"date": on or date(ctx["year"].year, 3, 15), "journal": Journal.objects.get(company=company, code=journal),
              "branch": ctx["branch"], "template": None, "label": label, "detail": ""}
    rows = [{"account": a, "label": "", "debit": d, "credit": c} for a, d, c in lines]
    return S.save_entry(company, ctx["admin"], None, header, rows, validate=validate)
