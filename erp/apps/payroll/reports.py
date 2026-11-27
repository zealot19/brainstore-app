"""G-HR › Rapports : fiche de présence, livre de paie, dépenses, registre du personnel, DIPE (§11.13, §12.7)."""
import calendar
from collections import OrderedDict
from datetime import date, timedelta

from django.db.models import Q, Sum

from apps.hr import models as M
from apps.hr import services as S
from apps.payroll.models import Payment, Payslip, PayslipLine
from apps.transport.scope import scope

REPORTS = [("presence", "Fiche de présence", "Grille de présence par jour ou par semaine : présences, absences, congés, missions, fériés."),
           ("paie", "Fiche de paie", "Livre de paie : bulletins regroupés par mois, agence, poste, mode de paiement…"),
           ("depenses", "Fiche des dépenses", "Toutes les dépenses salariales sur une période, par type et par trésorerie."),
           ("personnel", "Liste du personnel", "Registre de l'employeur : employés, extérieurs ou stagiaires."),
           ("dipe", "Télé-déclaration", "DIPE : Déclaration des Impôts et Prestations des Employés (CNPS / DGI).")]
LEGEND = [("P", "présent"), ("A", "absence non justifiée"), ("J", "absence justifiée"), ("C", "congé"), ("M", "mission"),
          ("F", "formation"), ("S", "suspension"), ("•", "non ouvrable / dimanche")]


def _month(params):
    today = date.today()
    try:
        y, m = int(params.get("annee") or today.year), int(params.get("mois") or today.month)
    except ValueError:
        y, m = today.year, today.month
    return y, m


def presence(request, params):
    company, st = request.company, S.settings_for(request.company)
    y, m = _month(params)
    first, last = date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])
    today = date.today()
    qs = scope(M.Contract.objects.filter(company=company, start_date__lte=last).exclude(end_date__lt=first)
               .exclude(status="STOPPED", stopped_on__lt=first), request).select_related("person", "position")
    for k, f in (("typeContrat", "contract_type_id"), ("agence", "branch_id"), ("poste", "position_id"), ("dep", "department_id")):
        if params.get(k):
            qs = qs.filter(**{f: params[k]})
    off = S.holidays_between(company, first, last) if st.report_holidays else set()
    days = [first + timedelta(days=i) for i in range((last - first).days + 1)]
    weekly = params.get("affichage") == "WEEK"
    rows = []
    for c in qs.order_by("person__last_name"):
        marks = {}

        def mark(s, e, code):
            d = max(s, first)
            while d <= min(e, last):
                marks.setdefault(d, code)
                d += timedelta(days=1)
        if st.report_leaves:
            for l in c.leaves.filter(status__in=["APPROVED", "PAID"], start_date__lte=last, end_date__gte=first):
                mark(l.start_date, l.end_date, "C")
        if st.report_absences:
            for a in c.absences.filter(start_date__lte=last, end_date__gte=first):
                mark(a.start_date, a.end_date, "J" if a.justified else "A")
        if st.report_missions:
            for mi in c.missions.filter(status__in=["VALIDATED", "PAID"], start_date__lte=last, end_date__gte=first):
                mark(mi.start_date, mi.end_date, "M")
        if st.report_trainings:
            for t in c.trainings.filter(status__in=["IN_PROGRESS", "DONE"], start_date__lte=last, end_date__gte=first):
                mark(t.start_date, t.end_date, "F")
        for s in c.suspensions.filter(status="ACTIVE", suspension_date__lte=last):
            mark(s.suspension_date, s.suspension_date + timedelta(days=s.days - 1), "S")
        cells, pres, abs_ = [], 0, 0
        for d in days:
            if d > today or d < c.start_date or (c.end_date and d > c.end_date):
                code = ""
            elif d.isoweekday() == 7 or d in off:
                code = "•"
            else:
                code = marks.get(d, "P")
            pres += code == "P"
            abs_ += code in ("A", "J")
            cells.append(code)
        if weekly:
            cells = [str(sum(1 for x in cells[i:i + 7] if x == "P")) for i in range(0, len(cells), 7)]
        rows.append({"cells": [c.person.matricule, c.person.full_name] + cells + [pres, abs_]})
    heads = [f"S{i + 1}" for i in range((len(days) + 6) // 7)] if weekly else [str(d.day) for d in days]
    return {"title": f"Fiche de présence · {M.MONTHS[m - 1]} {y}", "columns": ["Matricule", "Nom"] + heads + ["Prés.", "Abs."],
            "groups": [{"label": "", "rows": rows}], "legend": LEGEND, "compact": True}


def paie(request, params):
    company = request.company
    y, m = _month(params)
    qs = scope(Payslip.objects.filter(company=company, period__period=f"{y:04d}-{m:02d}"), request).select_related(
        "person", "branch", "position")
    for k, f in (("agence", "branch_id"), ("poste", "position_id"), ("grade", "grade_id"), ("mode", "pay_mode"),
                 ("statut", "status")):
        if params.get(k):
            qs = qs.filter(**{f: params[k]})
    lines = {}
    for l in PayslipLine.objects.filter(payslip__in=qs, code__in=["CNPS", "IRPP", "CAC"]).values("payslip_id", "code", "employee_amount"):
        lines.setdefault(l["payslip_id"], {})[l["code"]] = l["employee_amount"]
    group = params.get("grouper", "")
    keyf = {"agence": lambda p: p.branch.name if p.branch_id else "—", "poste": lambda p: p.position.label if p.position_id else "—",
            "mode": lambda p: p.get_pay_mode_display()}.get(group, lambda p: "")
    groups = OrderedDict()
    for p in sorted(qs, key=lambda p: (keyf(p), p.person.last_name)):
        x = lines.get(p.pk, {})
        cnps, ir = x.get("CNPS", 0), x.get("IRPP", 0) + x.get("CAC", 0)
        groups.setdefault(keyf(p), []).append([p.person.matricule, p.person.full_name, p.gross, cnps, ir,
                                               p.employee_deductions - cnps - ir, p.net, p.employer_charges])
    out, total = [], [0] * 6
    for label, rows in groups.items():
        sub = [sum(r[i] for r in rows) for i in range(2, 8)]
        total = [a + b for a, b in zip(total, sub)]
        out.append({"label": label, "rows": [{"cells": r} for r in rows], "subtotal": ["", f"Sous-total {label}"] + sub if label else None})
    return {"title": f"Livre de paie · {M.MONTHS[m - 1]} {y}",
            "columns": ["Matricule", "Nom", "Brut", "CNPS", "IRPP + CAC", "Autres retenues", "Net", "Charges patronales"],
            "money_from": 2, "groups": out, "total": ["", "Total général"] + total}


def depenses(request, params):
    company = request.company
    today = date.today()
    try:
        d1 = date.fromisoformat(params.get("du") or "")
    except ValueError:
        d1 = today.replace(day=1)
    try:
        d2 = date.fromisoformat(params.get("au") or "")
    except ValueError:
        d2 = today
    qs = scope(Payment.objects.filter(company=company, payment_date__range=(d1, d2)), request, "treasury_account__branch") \
        .exclude(status="CANCELLED").select_related("expense_type", "treasury_account", "person", "partner")
    for k, f in (("type", "expense_type_id"), ("mode", "pay_mode"), ("tresor", "treasury_account_id"), ("statut", "status")):
        if params.get(k):
            qs = qs.filter(**{f: params[k]})
    groups = OrderedDict()
    for p in qs.order_by("expense_type__label", "payment_date"):
        groups.setdefault(p.expense_type.label, []).append(
            [p.payment_date.strftime("%d/%m/%Y"), p.reference or "—", p.treasury_account.code, p.beneficiary_name,
             p.get_status_display(), p.amount])
    out, total = [], 0
    for label, rows in groups.items():
        s = sum(r[5] for r in rows)
        total += s
        out.append({"label": label, "rows": [{"cells": r} for r in rows], "subtotal": ["", "", "", f"Sous-total {label}", "", s]})
    return {"title": f"Fiche des dépenses · du {d1:%d/%m/%Y} au {d2:%d/%m/%Y}",
            "columns": ["Date", "N° pièce", "Trésorerie", "Bénéficiaire", "Statut", "Montant"], "money_from": 5,
            "groups": out, "total": ["", "", "", "Total général", "", total]}


def personnel(request, params):
    company = request.company
    kind = params.get("liste", "ALL")
    rows = []
    if kind in ("ALL", "EMPLOYEES"):
        qs = scope(M.Contract.objects.filter(company=company, status__in=["ACTIVE", "SUSPENDED"]), request).select_related(
            "person", "position", "branch", "contract_type")
        for k, f in (("pays", "person__birth_country"), ("sexe", "person__sex"), ("civil", "person__marital_status")):
            if params.get(k):
                qs = qs.filter(**{f: params[k]})
        for c in qs.order_by("person__last_name"):
            p = c.person
            rows.append([p.matricule, p.full_name, p.get_sex_display(), p.birth_date.strftime("%d/%m/%Y"), p.cnps_no or "—",
                         c.position.label, c.contract_type.code, c.hired_on.strftime("%d/%m/%Y"), c.branch.name])
    if kind in ("ALL", "EXTERNAL"):
        for x in M.ExternalStaff.objects.filter(company=company).exclude(status="ENDED"):
            rows.append([x.matricule, x.display_name, "—", "—", "—", x.qualification or x.get_kind_display(), "EXT",
                         x.start_date.strftime("%d/%m/%Y"), x.branch.name if x.branch_id else "—"])
    if kind in ("ALL", "INTERNS"):
        for x in M.Internship.objects.filter(company=company).exclude(status="ENDED"):
            rows.append([x.matricule, x.full_name, "—", "—", "—", x.topic or "Stagiaire", "STG", x.start_date.strftime("%d/%m/%Y"),
                         x.branch.name if x.branch_id else "—"])
    titles = {"ALL": "Liste du personnel", "EMPLOYEES": "Personnel employé", "EXTERNAL": "Personnel extérieur", "INTERNS": "Stagiaires"}
    return {"title": f"{titles.get(kind, 'Liste du personnel')} · {len(rows)} personne(s)",
            "columns": ["Matricule", "Nom", "Sexe", "Naissance", "N° CNPS", "Poste / qualification", "Type", "Entrée", "Agence"],
            "groups": [{"label": "", "rows": [{"cells": r} for r in rows]}]}


def dipe_lines(request, params):
    """Lignes de la DIPE à partir des bulletins Clôturés (ou Validés) du mois."""
    company = request.company
    y, m = _month(params)
    key = f"{y:04d}-{m:02d}"
    slips = Payslip.objects.filter(company=company, period__period=key, status__in=["CLOSED", "VALIDATED"]).select_related("person")
    codes = {}
    for l in PayslipLine.objects.filter(payslip__in=slips, code__in=["IRPP", "CAC", "RAV", "TDL", "CFC"]).values(
            "payslip_id", "code", "employee_amount"):
        codes.setdefault(l["payslip_id"], {})[l["code"]] = l["employee_amount"]
    out = []
    for ps in slips.order_by("person__last_name"):
        x = codes.get(ps.pk, {})
        out.append({"cnps": ps.person.cnps_no, "matricule": ps.person.matricule, "name": ps.person.full_name,
                    "days": int(ps.paid_days), "gross": ps.gross, "cnps_base": ps.cnps_base, "taxable": ps.taxable_base,
                    "irpp": x.get("IRPP", 0), "cac": x.get("CAC", 0), "rav": x.get("RAV", 0), "tdl": x.get("TDL", 0),
                    "cfc": x.get("CFC", 0)})
    return key, out


def dipe(request, params):
    st = S.settings_for(request.company)
    key, lines = dipe_lines(request, params)
    cols = ["N° CNPS", "Matricule", "Nom", "Jours", "Brut", "Base cotisable", "Base imposable", "IRPP", "CAC", "RAV", "TDL", "CFC"]
    rows = [{"cells": [l["cnps"] or "⚠ manquant", l["matricule"], l["name"], l["days"], l["gross"], l["cnps_base"], l["taxable"],
                       l["irpp"], l["cac"], l["rav"], l["tdl"], l["cfc"]]} for l in lines]
    total = ["", "", f"{len(lines)} salarié(s)", ""] + [sum(l[k] for l in lines) for k in
                                                       ("gross", "cnps_base", "taxable", "irpp", "cac", "rav", "tdl", "cfc")]
    missing = sum(1 for l in lines if not l["cnps"])
    return {"title": f"Télé-déclaration DIPE · {S.period_label(key)}", "columns": cols, "money_from": 4,
            "groups": [{"label": "", "rows": rows}], "total": total, "dipe": True,
            "note": (f"{missing} salarié(s) sans n° CNPS : à compléter avant dépôt. " if missing else "") +
                    f"Employeur CNPS {st.employer_cnps_no or '—'} · source : bulletins clôturés ou validés."}


def dipe_text(request, params):
    """Fichier à largeur fixe (format de travail, à aligner sur la spécification DGI/CNPS de l'année)."""
    st = S.settings_for(request.company)
    key, lines = dipe_lines(request, params)
    y, m = key.split("-")
    emp = (params.get("numEmp") or st.employer_cnps_no or "").replace("-", "")
    head = "".join([(params.get("codeEnr") or "C04").ljust(5), (params.get("numDipe") or "").rjust(10, "0"),
                    (params.get("cle1") or "").rjust(2, "0"), (params.get("niu") or request.company.settings.niu or "").ljust(20),
                    emp.ljust(20), (params.get("cle2") or "").rjust(2, "0"), {"GENERAL": "1", "AGRICULTURAL": "2", "DOMESTIC": "3"}
                    .get(params.get("regime", "GENERAL"), "1"), y, m, str(params.get("jours") or 30).rjust(2, "0")])
    out = [head]
    for i, l in enumerate(lines, 1):
        out.append("".join([str(i).rjust(5, "0"), (l["cnps"] or "").replace("-", "").ljust(14), l["matricule"].ljust(12),
                            l["name"][:40].ljust(40), str(l["days"]).rjust(2, "0")] +
                           [str(int(l[k])).rjust(12, "0") for k in ("gross", "cnps_base", "taxable", "irpp", "cac", "rav", "tdl", "cfc")]))
    tot = [sum(l[k] for l in lines) for k in ("gross", "cnps_base", "taxable", "irpp", "cac", "rav", "tdl", "cfc")]
    out.append("TOTAL" + str(len(lines)).rjust(6, "0") + "".join(str(int(t)).rjust(14, "0") for t in tot))
    name = f"{(params.get('codeEnr') or 'C04')}{(params.get('numDipe') or '0').rjust(10, '0')}.txt"
    return name, "\r\n".join(out) + "\r\n", len(lines), dict(zip(("brut", "salCnps", "salImp", "IRPP", "CAC", "RAV", "TDL", "CFC"), tot))


BUILDERS = {"presence": presence, "paie": paie, "depenses": depenses, "personnel": personnel, "dipe": dipe}
