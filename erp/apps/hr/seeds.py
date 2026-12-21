"""Données de référence G-HR (§15) : configuration réglementaire camerounaise par défaut
(à valider avec la loi de finances en vigueur). Aucune donnée fictive : ni personnel,
ni départements, ni postes — ce sont les choix de chaque société. Idempotent."""
from datetime import date

from django.utils import timezone

from apps.hr.models import (Allowance, ContractType, Deduction, ExpenseType, Grade, Holiday, LeavePermission, Partner,
                            Rule, RuleVersion, SalaryBase, SalaryCategory, Scale, WorkSchedule)
from apps.hr.services import settings_for

INF = 999999999

CATEGORIES = [("I-A", 32746), ("I-B", 34276), ("I-C", 35805), ("I-D", 39606), ("II-A", 41840), ("II-B", 44613),
              ("III-A", 52140), ("IV-A", 61200), ("V-A", 78350), ("VI-A", 96500), ("VII-A", 128400), ("VIII-A", 176900),
              ("IX-A", 245000), ("X-A", 352000)]
GRADES = ["Apprentis", "Manœuvres", "Employés", "Ouvriers", "Ouvriers qualifiés", "Agents de maîtrise", "Techniciens",
          "Cadres moyens", "Cadres supérieurs 1", "Cadres supérieurs 2", "Cadres supérieurs 3"]
CONTRACT_TYPES = [("CDI", "Contrat à durée indéterminée", "PERMANENT", None, "NONE", None),
                  ("CDD", "Contrat à durée déterminée", "TEMPORARY", 12, "ONCE", 24),
                  ("TEMP", "Travail temporaire", "TEMPORARY", 3, "TWICE", None),
                  ("OCCAS", "Travail occasionnel", "TEMPORARY", None, "ONCE", None),
                  ("SAISON", "Travail saisonnier", "TEMPORARY", 6, "NONE", None)]
EXPENSES = [("SALARIES", "Rémunération des salaires", "661"), ("LEAVE_ALLOWANCE", "Allocation congé", "6612"),
            ("MISSION_FEES", "Frais de mission", "6251"), ("TRAINING_FEES", "Frais de formation du personnel", "633"),
            ("LOANS", "Prêts / avances sur salaire", "421"), ("CNPS", "Cotisations CNPS", "664"),
            ("TAXES", "Impôts et taxes sur salaires", "641"), ("END_OF_CONTRACT", "Indemnités de fin de contrat", "6613"),
            ("EXTERNAL", "Rémunération du personnel extérieur", "637")]
PARTNERS = [("CNPS", "Caisse Nationale de Prévoyance Sociale", "TRANSFER"), ("IMPOTS", "Receveur du Centre des Impôts", "TRANSFER"),
            ("MAD", "Mise à disposition de personnel", "CHEQUE"), ("SYND", "Mutuelle Solidarité", "CASH")]
PERMISSIONS = [("Mariage de l'employé", 4), ("Naissance d'un enfant", 3), ("Décès conjoint / enfant", 5), ("Déménagement", 1)]
H = ["08h00-12h00", "14h30-18h00"]
SCHEDULES = [("DEFAUT", "Planning par défaut", 40, False, {1: H, 2: H, 3: H, 4: H, 5: H, 6: ["09h30-12h00"], 7: []}),
             ("ROUL", "Roulement chauffeurs", 48, True, {1: ["05h00-13h00"], 2: ["05h00-13h00"], 3: ["13h00-21h00"],
                                                          4: ["13h00-21h00"], 5: ["21h00-05h00"], 6: ["21h00-05h00"], 7: []})]


def _b(rows):
    return [{"low": a, "high": b, "rate": r, "fixed": f} for a, b, r, f in rows]


SCALES = [
    ("IRPP", "Impôt sur le revenu des personnes physiques (annuel)",
     _b([(0, 2000000, 10, 0), (2000001, 3000000, 15, 200000), (3000001, 5000000, 25, 350000), (5000001, INF, 35, 850000)])),
    ("RAV", "Redevance audiovisuelle (mensuel, montant fixe)",
     _b([(0, 50000, 0, 0), (50001, 100000, 0, 750), (100001, 200000, 0, 1950), (200001, 300000, 0, 3250),
         (300001, 400000, 0, 4550), (400001, 500000, 0, 5850), (500001, 600000, 0, 7150), (600001, 700000, 0, 8450),
         (700001, 800000, 0, 9750), (800001, 900000, 0, 11050), (900001, 1000000, 0, 12350), (1000001, INF, 0, 13000)])),
    ("TDL", "Taxe de développement local (mensuel, montant fixe)",
     _b([(0, 62000, 0, 0), (62001, 75000, 0, 250), (75001, 100000, 0, 500), (100001, 125000, 0, 750),
         (125001, 150000, 0, 1000), (150001, 200000, 0, 1250), (200001, 250000, 0, 1500), (250001, 300000, 0, 2000),
         (300001, 500000, 0, 2250), (500001, INF, 0, 2500)])),
    ("INDLIC", "Indemnité de licenciement (% par année d'ancienneté)",
     _b([(2, 5, 30, 0), (6, 10, 35, 0), (11, 15, 40, 0), (16, 99, 45, 0)])),
    ("CONGE", "Majoration congé annuel (jours par ancienneté)", _b([(5, 9, 0, 2), (10, 14, 0, 4), (15, 99, 0, 6)])),
    ("MUTUELLE", "Mutuelle solidarité", _b([(0, INF, 2, 0)])),
]
RULES = [
    ("IRPP", "Impôt sur le revenu des personnes physiques", "IRPP", "abattement=0.30;forfait=500000;seuil=62000",
     "// Base annuelle nette catégorielle\nconst brutAnnuel = SALIMP * 12;\n"
     "const net = brutAnnuel * (1 - p.abattement) - CNPS_SAL * 12 - p.forfait;\n"
     "if (SALBRUT < p.seuil) return 0;\nreturn bareme('IRPP', Math.max(0, net)) / 12;"),
    ("AVTGNAT", "Avantage en nature", "", "logement=0.15;vehicule=0.10",
     "// Valorisation forfaitaire en % du salaire de base\nreturn SALBASE * p.vehicule;"),
    ("PRMANC", "Prime d'ancienneté", "", "seuil=2;taux=4;pas=2",
     "// 4 % après 2 ans, +2 % par tranche de 2 ans supplémentaires\nif (ANCIENNETE < p.seuil) return 0;\n"
     "const taux = p.taux + Math.floor((ANCIENNETE - p.seuil) / 2) * p.pas;\nreturn SALBASE * taux / 100;"),
]
# kind, attribution, code, label, unit, permanent, variable, prorata, rule, taxable
ALLOWANCES = [
    ("BASE_SALARY", "AUTO", "SALBASE", "Salaire de base", "MONTH", True, False, True, "", True),
    ("OVERTIME", "MANUAL", "HS", "Heures supplémentaires", "HOUR", False, True, False, "", True),
    ("BONUS", "AUTO", "PRMANC", "Prime d'ancienneté", "MONTH", True, False, True, "PRMANC", True),
    ("BONUS", "MANUAL", "PASSID", "Prime d'assiduité", "MONTH", True, True, True, "", True),
    ("BONUS", "MANUAL", "PCAISSE", "Prime de caisse", "MONTH", True, False, True, "", True),
    ("BONUS", "MANUAL", "POUTIL", "Prime d'outillage", "MONTH", True, False, False, "", True),
    ("BONUS", "MANUAL", "PRISQ", "Prime de risque", "MONTH", True, False, True, "", True),
    ("BONUS", "MANUAL", "PREND", "Prime de rendement", "MONTH", False, True, False, "", True),
    ("INDEMNITY", "MANUAL", "INDTRANS", "Indemnité de transport", "MONTH", True, False, True, "", False),
    ("INDEMNITY", "MANUAL", "INDLOG", "Indemnité de logement", "MONTH", True, False, True, "", True),
    ("IN_KIND", "MANUAL", "INDVOIT", "Avantage véhicule", "MONTH", True, False, False, "", True),
    ("EXCEPTIONAL", "MANUAL", "MISSION", "Frais de mission", "MONTH", False, True, False, "", False),
    ("EXCEPTIONAL", "AUTO", "CONGE", "Allocation congé payé", "MONTH", False, True, False, "", True),
    ("BONUS", "MANUAL", "MOIS13", "Allocation 13e mois", "MONTH", False, True, False, "", True),
    ("EXCEPTIONAL", "AUTO", "INDCONGE", "Indemnité compensatrice de congés", "MONTH", False, True, False, "", True),
    ("EXCEPTIONAL", "AUTO", "INDLIC", "Indemnité de licenciement", "MONTH", False, True, False, "", False),
]
BASES = [("SALBASE", "Salaire de base", None, ["SALBASE"]),
         ("SALBRUT", "Salaire brut", None, ["SALBASE", "PRMANC", "PASSID", "PCAISSE", "POUTIL", "PRISQ", "PREND", "INDTRANS",
                                            "INDLOG", "INDVOIT", "HS", "CONGE", "MOIS13", "INDCONGE"]),
         ("SALCNPS", "Base cotisable CNPS", 750000, ["SALBASE", "PRMANC", "PASSID", "PCAISSE", "PRISQ", "PREND", "INDLOG", "HS",
                                                     "CONGE", "INDCONGE"]),
         ("SALIMP", "Base imposable IRPP", None, ["SALBASE", "PRMANC", "PASSID", "PCAISSE", "POUTIL", "PRISQ", "PREND", "INDLOG",
                                                   "INDVOIT", "HS", "CONGE", "MOIS13", "INDCONGE"]),
         ("SALRET", "Base indemnité de retraite", None, ["SALBASE", "PRMANC"]),
         ("SALCONGE", "Base allocation congé", None, ["SALBASE", "PRMANC", "PASSID", "PRISQ", "INDLOG"])]
# kind, attribution, code, label, partner, base, depends, scale, rule, emp, pat, gl_third, order
DEDUCTIONS = [
    ("SOCIAL", "AUTO", "CNPS", "CNPS — Pension vieillesse (PVID)", "CNPS", "SALCNPS", "", "", "", 4.2, 4.2, "431", 10),
    ("SOCIAL", "AUTO", "CNPSPF", "CNPS — Prestations familiales", "CNPS", "SALCNPS", "", "", "", 0, 7, "431", 11),
    ("SOCIAL", "AUTO", "CNPSAT", "CNPS — Accidents du travail (groupe A)", "CNPS", "SALCNPS", "", "", "", 0, 1.75, "431", 12),
    ("TAX", "AUTO", "IRPP", "Impôt sur le revenu des personnes physiques", "IMPOTS", "SALIMP", "", "", "IRPP", 0, 0, "447", 20),
    ("TAX", "AUTO", "CAC", "Centimes additionnels communaux (10 % IRPP)", "IMPOTS", "", "IRPP", "", "", 10, 0, "447", 21),
    ("LEVY", "AUTO", "CFC", "Crédit foncier", "IMPOTS", "SALBRUT", "", "", "", 1, 1.5, "447", 30),
    ("LEVY", "AUTO", "FNE", "Fonds national de l'emploi", "IMPOTS", "SALBRUT", "", "", "", 0, 1, "447", 31),
    ("LEVY", "AUTO", "RAV", "Redevance audiovisuelle", "IMPOTS", "SALBRUT", "", "RAV", "", 0, 0, "447", 32),
    ("LEVY", "AUTO", "TDL", "Taxe de développement local", "IMPOTS", "SALBASE", "", "TDL", "", 0, 0, "447", 33),
    ("LOAN", "AUTO", "PRET", "Remboursement prêt / avance", "", "", "", "", "", 0, 0, "421", 90),
    ("LOAN", "AUTO", "LOYER", "Retenue loyer", "", "", "", "", "", 0, 0, "421", 91),
    ("SOCIAL", "MANUAL", "MUTUELLE", "Mutuelle solidarité", "SYND", "SALBASE", "", "MUTUELLE", "", 0, 0, "438", 40),
]
# Part patronale : charges sociales (664) ; impôts et taxes assis sur les salaires — Crédit foncier, FNE… (6413)
CHARGE_ACCOUNT = {"SOCIAL": "664", "TAX": "6413", "LEVY": "6413"}
LEGAL_HOLIDAYS = [((1, 1), "Jour de l'An"), ((2, 11), "Fête de la Jeunesse"), ((5, 1), "Fête du Travail"),
                  ((5, 20), "Fête nationale"), ((8, 15), "Assomption"), ((12, 25), "Noël")]


def seed_expense_types(company):
    for code, label, gl in EXPENSES:
        ExpenseType.objects.get_or_create(company=company, system_code=code, defaults={"label": label, "gl_account": gl})


def seed_holidays(company, year):
    for (m, d), label in LEGAL_HOLIDAYS:
        day = date(year, m, d)
        Holiday.objects.get_or_create(company=company, start_date=day, defaults={"end_date": day, "reason": label})


def seed_company(company):
    from apps.core.models import CompanySettings
    country_pack = bool(CompanySettings.objects.filter(company=company).values_list("country_profile_version", flat=True).first())
    settings_for(company)
    for i, (code, mn) in enumerate(CATEGORIES):
        SalaryCategory.objects.get_or_create(company=company, code=code, defaults={"min_salary": mn, "sort_order": i + 1})
    for i, label in enumerate(GRADES):
        Grade.objects.get_or_create(company=company, sort_order=i + 1, defaults={"label": label})
    for code, label, kind, months, ren, mx in CONTRACT_TYPES:
        ContractType.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "kind": kind, "months": months, "renewals": ren, "max_total_months": mx})
    seed_expense_types(company)
    partners = {}
    for code, label, mode in PARTNERS:
        if country_pack and code == "SYND":
            continue  # A company solidarity scheme requires an explicit choice.
        partners[code], _ = Partner.objects.get_or_create(company=company, code=code, defaults={"label": label, "pay_mode": mode})
    for label, days in PERMISSIONS:
        LeavePermission.objects.get_or_create(company=company, label=label, defaults={"days": days})
    for code, label, hours, night, slots in SCHEDULES:
        if country_pack and code == "ROUL":
            continue  # A driver rotation is a transport-sector/company choice.
        WorkSchedule.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "weekly_hours": hours, "night_work": night, "slots": {str(k): v for k, v in slots.items()},
            "is_system": code == "DEFAUT"})
    scales = {}
    for code, label, brackets in SCALES:
        scales[code], _ = Scale.objects.get_or_create(company=company, code=code, defaults={"label": label, "brackets": brackets})
    rules = {}
    for code, label, scale, params, source in RULES:
        r, created = Rule.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "scale": scales.get(scale), "params": params, "source": source})
        if created:
            RuleVersion.objects.create(rule=r, version=1, source=source, params=params)
        rules[code] = r
    allow = {}
    for i, (kind, attr, code, label, unit, perm, var, prorata, rule, taxable) in enumerate(ALLOWANCES):
        allow[code], _ = Allowance.objects.get_or_create(company=company, code=code, defaults={
            "kind": kind, "attribution": attr, "label": label, "period_unit": unit, "is_permanent": perm, "is_variable": var,
            "prorata": prorata, "rule": rules.get(rule), "taxable": taxable, "sort_order": (i + 1) * 10, "is_system": True,
            "gl_third": "422", "gl_charge1": "661"})
    bases = {}
    for code, label, ceiling, members in BASES:
        b, created = SalaryBase.objects.get_or_create(company=company, code=code, defaults={
            "label": label, "ceiling": ceiling, "is_system": True})
        if created:
            b.allowances.set([allow[m] for m in members if m in allow])
        bases[code] = b
    for kind, attr, code, label, partner, base, dep, scale, rule, emp, pat, gl, order in DEDUCTIONS:
        if country_pack and code == "MUTUELLE":
            continue
        Deduction.objects.get_or_create(company=company, code=code, defaults={
            "kind": kind, "attribution": attr, "label": label, "beneficiary": partners.get(partner), "base": bases.get(base),
            "depends_on": dep, "scale": scales.get(scale), "rule": rules.get(rule), "rate_employee": emp,
            "rate_employer": pat, "gl_third": gl, "gl_charge1": CHARGE_ACCOUNT.get(kind, "664"), "sort_order": order,
            "is_system": True})
    y = timezone.localdate().year
    seed_holidays(company, y)
    seed_holidays(company, y + 1)
