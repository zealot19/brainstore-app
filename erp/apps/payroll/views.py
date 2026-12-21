"""G-Payroll — Éléments de paie, Salaires (simulation → validation → clôture), bulletins."""
from urllib.parse import urlencode
from datetime import date

from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import Count, Q, Sum
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.hr import services as S
from apps.hr.forms import period_choices
from apps.hr.models import Allowance, Contract, ContractType
from apps.iam.decorators import require_priv
from apps.payroll import services as P
from apps.payroll.models import PayItemAssignment, PayPeriod, PayRun, Payslip
from apps.transport.scope import scope
from apps.ui.crud import done, fail, is_fetch, uid


def _key(request):
    k = request.GET.get("period") or request.POST.get("period") or P.current_key()
    try:
        date.fromisoformat(k + "-01")
    except (ValueError, TypeError):
        return P.current_key()
    return k if len(k) == 7 else P.current_key()


# ─── Éléments de paie ───────────────────────────────────────────────────────
@require_priv("HRPAYROLL.elements_de_paie.read")
def items(request):
    """Attribution : par personnel (un salarié, plusieurs rubriques) ou par élément (une rubrique, plusieurs salariés)."""
    c = request.company
    mode = "element" if request.GET.get("mode") == "element" else "personnel"
    kind = "PERMANENT" if request.GET.get("kind") == "PERMANENT" else "VARIABLE"
    key = _key(request)
    closed = kind == "VARIABLE" and S.is_closed(c, key)
    allowances = list(Allowance.objects.filter(company=c, attribution="MANUAL", active=True))
    contracts = list(scope(Contract.objects.filter(company=c, status__in=["ACTIVE", "SUSPENDED"]), request)
                     .select_related("person", "position").order_by("person__last_name"))
    can_edit = request.user.has_priv("HRPAYROLL.elements_de_paie.attrib") and not closed
    scope_q = PayItemAssignment.objects.filter(company=c, kind=kind, contract__in=contracts)
    if kind == "VARIABLE":
        scope_q = scope_q.filter(period=key)
    if mode == "personnel":
        sel = next((x for x in contracts if str(x.pk) == request.GET.get("contract")), contracts[0] if contracts else None)
        assigned = list(scope_q.filter(contract=sel).select_related("allowance")) if sel else []
        used = {a.allowance_id for a in assigned}
        left = [a for a in allowances if a.pk not in used]
        right = [{"id": a.pk, "code": a.allowance.code, "label": a.allowance.label, "amount": a.amount} for a in assigned]
        target = sel
    else:
        sel = next((a for a in allowances if str(a.pk) == request.GET.get("element")), allowances[0] if allowances else None)
        assigned = list(scope_q.filter(allowance=sel).select_related("contract__person")) if sel else []
        used = {a.contract_id for a in assigned}
        left = [x for x in contracts if x.pk not in used]
        right = [{"id": a.pk, "code": a.contract.person.matricule, "label": a.contract.person.full_name, "amount": a.amount}
                 for a in assigned]
        target = sel
    if request.method == "POST":
        if not can_edit:
            return fail(request, "Période clôturée ou droits insuffisants")
        try:
            rows = []
            ids, amounts = request.POST.getlist("row_id"), request.POST.getlist("row_amount")
            removes = set(request.POST.getlist("remove"))
            assigned_ids = {str(a.pk) for a in assigned}
            if not (set(ids) | removes) <= assigned_ids:
                return fail(request, "Sélection invalide")
            for rid, amt in zip(ids, amounts):  # lignes existantes modifiées
                if rid in removes:
                    continue
                it = scope_q.get(pk=uid(rid))
                rows.append((it.contract, it.allowance, int(amt.replace(" ", "").replace("\u00a0", ""))))
            for new_id, amt in zip(request.POST.getlist("add_id"), request.POST.getlist("add_amount")):
                if mode == "personnel":
                    rows.append((target, next(a for a in allowances if str(a.pk) == new_id), int(amt.replace(" ", ""))))
                else:
                    rows.append((next(x for x in contracts if str(x.pk) == new_id), target, int(amt.replace(" ", ""))))
            with transaction.atomic():
                n_del = P.remove_items(c, list(removes), kind, key) if removes else 0
                n = P.save_items(c, rows, kind, key, request.user)
        except BusinessError as e:
            return fail(request, e.message)
        except (PayItemAssignment.DoesNotExist, Allowance.DoesNotExist, Contract.DoesNotExist, ValueError, StopIteration):
            return fail(request, "Sélection invalide")
        S.hr_emit("elements_de_paie", "attrib", label=f"Éléments de paie {kind.lower()} · {n} enregistré(s), {n_del} retiré(s)")
        return done(request, request.get_full_path(), f"{n} élément(s) enregistré(s)" + (f" · {n_del} retiré(s)" if n_del else ""),
                    "check")

    def default_amount(contract, allowance):
        if allowance.code == "HS" and contract:  # 8 h à 120 % du taux horaire
            return S.scales.r0(contract.base_salary / contract.monthly_hours * 12 / 10 * 8)
        return 10000
    return render(request, "payroll/items.html", {
        "mode": mode, "kind": kind, "key": key, "periods": period_choices(), "closed": closed, "can_edit": can_edit,
        "contracts": contracts, "allowances": allowances, "sel": sel, "left": left, "right": right,
        "defaults": {x.pk: default_amount(sel if mode == "personnel" else x, x if mode == "personnel" else sel)
                     for x in left} if sel else {},
        "label": S.period_label(key)})


# ─── Salaires ───────────────────────────────────────────────────────────────
@require_priv("HRPAYROLL.salaires.read")
def salaries(request):
    c = request.company
    key = _key(request)
    period = P.get_period(c, key)
    if request.method == "POST":
        return _salaries_post(request, key)
    qs = scope(Payslip.objects.filter(period=period), request).select_related("person", "position", "branch", "contract_type")
    f = request.GET
    if f.get("branch"):
        qs = qs.filter(branch_id=f["branch"])
    if f.get("status"):
        qs = qs.filter(status=f["status"])
    if f.get("q"):
        q = f["q"]
        qs = qs.filter(Q(person__last_name__icontains=q) | Q(person__first_name__icontains=q) | Q(person__matricule__icontains=q))
    rows = list(qs.order_by("person__last_name"))
    all_ = qs
    agg = all_.aggregate(g=Sum("gross"), d=Sum("employee_deductions"), c=Sum("employer_charges"), n=Sum("net"), k=Count("pk"))
    counts = {s: all_.filter(status=s).count() for s in ("SIMULATED", "VALIDATED", "CLOSED")}
    run = PayRun.objects.filter(period=period).first()
    eligible = Contract.objects.filter(company=c, status="ACTIVE", start_date__lte=period.end_date).exclude(
        end_date__lt=period.start_date).count()
    return render(request, "payroll/salaries.html", {
        "key": key, "label": S.period_label(key), "period": period, "periods": period_choices(back=12, ahead=2), "rows": rows,
        "agg": agg, "counts": counts, "run": run, "eligible": eligible, "branches": Branch.objects.filter(company=c),
        "types": ContractType.objects.filter(company=c), "f": f, "steps": P.STEPS,
        "can": {p: request.user.has_priv(f"HRPAYROLL.salaires.{p}") for p in
                ("simulate", "validate", "invalidate", "close", "reopen", "delete", "payslip")}})


def _salaries_post(request, key):
    c, op = request.company, request.POST.get("op")
    ids = request.POST.getlist("ids") or None
    need = {"simulate": "simulate", "recompute": "simulate", "validate": "validate", "invalidate": "invalidate",
            "delete": "delete", "close": "close", "reopen": "reopen"}.get(op)
    if not need or not request.user.has_priv(f"HRPAYROLL.salaires.{need}"):
        return fail(request, "Vous n'avez pas le droit d'effectuer cette action")
    url = reverse("payroll:salaries") + f"?period={key}"
    period_slips = Payslip.objects.filter(company=c, period__period=key)
    allowed = scope(period_slips, request)
    allowed_ids = {str(pk) for pk in allowed.values_list("pk", flat=True)}
    if ids is not None and not set(ids) <= allowed_ids:
        return fail(request, "Sélection invalide")
    ids = ids if ids is not None else list(allowed_ids)
    if op in ("close", "reopen") and period_slips.exclude(pk__in=allowed_ids).exists():
        raise PermissionDenied
    try:
        if op == "simulate":
            filters = {"branch": request.POST.get("branch"), "contract_type": request.POST.get("contract_type")}
            from apps.transport.scope import all_branches
            only = None if all_branches(request.user) else list(scope(Contract.objects.filter(company=c), request)
                                                               .values_list("pk", flat=True))
            run = P.simulate(c, key, request.user, filters, only=only)
            text = f"Simulation réussie · {run.payslips_created} bulletin(s) calculé(s)"
            if run.warnings:
                text += f" · {len(run.warnings)} avertissement(s)"
            return done(request, url, text, "bolt")
        if op == "recompute":
            slip = get_object_or_404(allowed, pk=uid(request.POST.get("id")), status="SIMULATED")
            P.simulate(c, key, request.user, only=[slip.contract_id])
            return done(request, url, f"Bulletin recalculé · {slip.person.full_name}", "refresh")
        if op == "validate":
            n = P.validate_payslips(c, key, ids, request.user)
            return done(request, url, f"{n} bulletin(s) validé(s)", "check")
        if op == "invalidate":
            n = P.invalidate_payslips(c, key, ids, request.user)
            return done(request, url, f"{n} bulletin(s) invalidé(s)", "undo")
        if op == "delete":
            n = P.delete_payslips(c, key, ids, request.user)
            return done(request, url, f"{n} bulletin(s) simulé(s) supprimé(s)", "trash")
        if op == "close":
            P.close_period(c, key, request.user)
            return done(request, url, f"Paie de {S.period_label(key)} clôturée", "lock")
        if op == "reopen":
            P.reopen_period(c, key, request.user)
            return done(request, url, f"Clôture de {S.period_label(key)} annulée", "unlock")
    except BusinessError as e:
        return fail(request, e.message)


@require_priv("HRPAYROLL.salaires.read")
def simulate_sheet(request):
    if not is_fetch(request):
        return salaries(request)
    key = _key(request)
    return render(request, "payroll/simulate.html", {
        "key": key, "label": S.period_label(key), "branches": Branch.objects.filter(company=request.company),
        "types": ContractType.objects.filter(company=request.company), "steps": P.STEPS})


@require_priv("HRPAYROLL.salaires.read")
def run_report(request, pk):
    run = get_object_or_404(PayRun, pk=pk, period__company=request.company)
    if not is_fetch(request):  # ouvert hors dialogue : la liste des salaires, avec la feuille ouverte
        return redirect(reverse("payroll:salaries") + "?" + urlencode({"open": request.get_full_path()}))
    return render(request, "payroll/run.html", {"run": run})


def year_to_date(ps):
    """Cumuls de l'année : mois précédents validés ou clôturés + le bulletin lui-même (quel que soit son statut)."""
    prev = Payslip.objects.filter(contract__person=ps.person, period__year=ps.period.year, period__month__lt=ps.period.month,
                                  status__in=["VALIDATED", "CLOSED"]).aggregate(g=Sum("gross"), i=Sum("irpp"), n=Sum("net"))
    return {"g": (prev["g"] or 0) + ps.gross, "i": (prev["i"] or 0) + ps.irpp, "n": (prev["n"] or 0) + ps.net}


@require_priv("HRPAYROLL.salaires.read")
def payslip(request, pk):
    ps = get_object_or_404(scope(Payslip.objects.select_related("person", "contract", "position", "branch", "category", "grade",
                                                          "period", "contract_type"), request), company=request.company, pk=pk)
    if not request.user.has_priv("HRPAYROLL.salaires.payslip") and not request.user.has_priv("HRPAYROLL.salaires.validate"):
        raise PermissionDenied
    lines = list(ps.lines.all())
    gains = [l for l in lines if l.section == "GAIN"]
    deds = sorted((l for l in lines if l.section in ("DEDUCTION", "CHARGE")), key=lambda l: l.sort_order)
    ytd = year_to_date(ps)
    ctx = {"ps": ps, "gains": gains, "deds": deds, "company": request.company, "settings": S.settings_for(request.company),
           "ytd": ytd, "print_all": False}
    if not is_fetch(request) and not request.GET.get("print"):
        return salaries(request)
    return render(request, "payroll/payslip.html", ctx)


@require_priv("HRPAYROLL.salaires.payslip")
def payslips_print(request):
    """Tous les bulletins filtrés, un par page (impression navigateur / PDF)."""
    key = _key(request)
    qs = scope(Payslip.objects.filter(company=request.company, period__period=key), request).select_related(
        "person", "contract", "position", "branch", "category", "grade", "period", "contract_type").order_by("person__last_name")
    if request.GET.get("branch"):
        qs = qs.filter(branch_id=request.GET["branch"])
    st = S.settings_for(request.company)
    pages = []
    for ps in qs:
        lines = list(ps.lines.all())
        pages.append({"ps": ps, "ytd": year_to_date(ps), "gains": [l for l in lines if l.section == "GAIN"],
                      "deds": sorted((l for l in lines if l.section in ("DEDUCTION", "CHARGE")), key=lambda l: l.sort_order)})
    return render(request, "payroll/payslips_print.html", {"pages": pages, "company": request.company, "settings": st,
                                                           "label": S.period_label(key)})


# ─── Rapports ───────────────────────────────────────────────────────────────
def report(request, key):
    import csv
    from django.http import HttpResponse
    from apps.hr.models import Grade, Position, Department, ExpenseType
    from apps.payroll.reports import BUILDERS, REPORTS
    from apps.treasury.models import Treasury
    if key not in BUILDERS:
        raise Http404
    if not request.user.has_priv("HRPAYROLL.rapports.read"):
        raise PermissionDenied
    if key == "paie" and not request.user.has_priv("HRPAYROLL.rapports.payroll_book"):
        raise PermissionDenied
    if key == "dipe" and not request.user.has_priv("HRPAYROLL.rapports.tele_declaration"):
        raise PermissionDenied
    params = request.GET
    if key == "dipe" and params.get("fmt") == "txt":
        from django.utils import timezone as tz
        from apps.payroll.models import DipeDeclaration
        from apps.payroll.reports import dipe_text
        name, content, n, totals = dipe_text(request, params)
        y, m = (int(params.get("annee") or tz.localdate().year), int(params.get("mois") or tz.localdate().month))
        DipeDeclaration.objects.create(company=request.company, period=P.get_period(request.company, f"{y:04d}-{m:02d}"),
                                       params={k: v for k, v in params.items()}, line_count=n, totals=totals, content=content,
                                       generated_by=request.user)
        S.hr_emit("rapports", "export", label=f"DIPE générée · {n} ligne(s)")
        resp = HttpResponse(content, content_type="text/plain; charset=ascii")
        resp["Content-Disposition"] = f'attachment; filename="{name}"'
        return resp
    data = BUILDERS[key](request, params)
    if params.get("fmt") == "csv":
        if not request.user.has_priv("HRPAYROLL.rapports.export"):
            raise PermissionDenied
        S.hr_emit("rapports", "export", label=f"Export {key}")
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{key}.csv"'
        resp.write("﻿")
        w = csv.writer(resp, delimiter=";")
        w.writerow(data["columns"])
        for g in data["groups"]:
            for r in g["rows"]:
                w.writerow(r["cells"])
            if g.get("subtotal"):
                w.writerow(g["subtotal"])
        if data.get("total"):
            w.writerow(data["total"])
        return resp
    c = request.company
    today = timezone.localdate()
    filters = {
        "presence": [("typeContrat", "Type de contrat", [(x.pk, x.label) for x in ContractType.objects.filter(company=c)]),
                     ("agence", "Agence", [(x.pk, x.name) for x in Branch.objects.filter(company=c)]),
                     ("poste", "Poste", [(x.pk, x.label) for x in Position.objects.filter(company=c)]),
                     ("dep", "Service", [(x.pk, x.name) for x in Department.objects.filter(company=c)]),
                     ("affichage", "Affichage", [("DAY", "Par jour"), ("WEEK", "Par semaine")])],
        "paie": [("agence", "Agence", [(x.pk, x.name) for x in Branch.objects.filter(company=c)]),
                 ("poste", "Poste", [(x.pk, x.label) for x in Position.objects.filter(company=c)]),
                 ("grade", "Grade", [(x.pk, x.label) for x in Grade.objects.filter(company=c)]),
                 ("mode", "Mode", [("CASH", "Espèces"), ("TRANSFER", "Virement"), ("CHEQUE", "Chèque")]),
                 ("grouper", "Regroupement", [("agence", "Par agence"), ("poste", "Par poste"), ("mode", "Par mode de paiement")]),
                 ("statut", "Statut", [("VALIDATED", "Validé"), ("CLOSED", "Clôturé"), ("SIMULATED", "Simulé")])],
        "depenses": [("type", "Type", [(x.pk, x.label) for x in ExpenseType.objects.filter(company=c)]),
                     ("mode", "Mode", [("CASH", "Espèces"), ("TRANSFER", "Virement"), ("CHEQUE", "Chèque")]),
                     ("tresor", "Trésorerie", [(x.pk, x.code) for x in Treasury.objects.filter(company=c, kind__in=["BANK", "CASH"])]),
                     ("statut", "Statut", [("VALIDATED", "Validé"), ("DRAFT", "Brouillon")])],
        "personnel": [("liste", "Liste", [("ALL", "Liste du personnel"), ("EMPLOYEES", "Personnel employé"),
                                          ("EXTERNAL", "Personnel extérieur"), ("INTERNS", "Stagiaires")]),
                      ("sexe", "Sexe", [("M", "Masculin"), ("F", "Féminin")]),
                      ("civil", "Statut civil", [("SINGLE", "Célibataire"), ("MARRIED", "Marié(e)"), ("DIVORCED", "Divorcé(e)"),
                                                 ("WIDOWED", "Veuf(ve)")])],
        "dipe": [("regime", "Régime", [("GENERAL", "Régime général"), ("AGRICULTURAL", "Régime agricole"),
                                       ("DOMESTIC", "Personnel domestique")])],
    }[key]
    title = next(t for k, t, _d in REPORTS if k == key)
    return render(request, "payroll/report.html", {
        "key": key, "data": data, "filters": filters, "params": params, "title": title, "monthly": key in ("presence", "paie", "dipe"),
        "months": list(enumerate(__import__("apps.hr.models", fromlist=["MONTHS"]).MONTHS, 1)),
        "years": range(today.year - 2, today.year + 2), "cur_month": int(params.get("mois") or today.month),
        "cur_year": int(params.get("annee") or today.year), "today": today,
        "settings": S.settings_for(c)})
