"""G-Accounting — Tableau de bord, Paramétrage et États comptables."""
import csv
from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import Count, F as DF, Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import redirect, render
from django.utils import timezone

from apps.accounting import models as M
from apps.accounting import reports as R
from apps.accounting import services as S
from apps.accounting.forms import AccSettingsForm
from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.iam.decorators import require_priv
from apps.transport.scope import all_branches
from apps.ui.crud import uid

MONTHS = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]
NATURES = [("60", "Achats"), ("61", "Transports"), ("62", "Services extérieurs A"), ("63", "Services extérieurs B"),
           ("64", "Impôts et taxes"), ("65", "Autres charges"), ("66", "Personnel"), ("67", "Frais financiers"),
           ("68", "Dotations")]


def _mx(v):
    """Montant en millions, pour les tuiles."""
    if abs(v) >= 1e9:
        return f"{v / 1e9:.2f}".replace(".", ","), "Md XAF"
    if abs(v) >= 1e6:
        return f"{v / 1e6:.1f}".replace(".", ","), "M XAF"
    return S.money(v), "XAF"


@require_priv("ACCOUNTING.tableau_de_bord.read")
def dashboard(request):
    c = request.company
    st = S.settings_for(c)
    y = S.current_year(c)
    today = timezone.localdate()
    branch=report_branch(request)
    ctx = {"y": y, "today": today,"branch":branch}
    if y is None:
        return render(request, "accounting/dashboard.html", ctx)
    # Un seul arrêté pour toute la page (tuiles, graphique, alertes) : aujourd'hui, borné à l'exercice.
    cutoff = max(min(today, y.end_date), y.start_date)
    bal = S.full_balances(c, y, date_to=cutoff, branch=branch,exclude_closing=True)
    ca = -S.solde(bal, "70")
    result = -S.solde(bal, ("6", "7", "8"))
    treasury = []
    for n, (d, cr) in sorted(bal.items()):
        if n.startswith("5") and not n.startswith(("58", "59")) and d != cr:
            treasury.append({"number": n, "s": d - cr})
    labels = dict(M.Account.objects.filter(company=c, number__in=[t["number"] for t in treasury]).values_list("number", "label"))
    for t in treasury:
        t["label"] = labels.get(t["number"], "")
        t["icon"] = "cash" if t["number"].startswith("57") else "bank"
    cash = sum(t["s"] for t in treasury)  # trésorerie nette : soldes débiteurs − découverts (soldes créditeurs)
    overdraft = -sum(t["s"] for t in treasury if t["s"] < 0)
    entries = M.Entry.objects.filter(company=c, fiscal_year=y)
    if branch is not None:entries=entries.filter(branch=branch)
    n_valid = entries.filter(status="VALIDATED", date__lte=cutoff).count()
    future = entries.filter(status="VALIDATED", date__gt=cutoff)
    drafts = entries.filter(status="DRAFT")
    unbalanced = drafts.exclude(total_debit=DF("total_credit"))
    # produits et charges par mois (écritures validées, hors détermination du résultat)
    rows = M.EntryLine.objects.filter(entry__company=c, entry__fiscal_year=y, entry__status="VALIDATED", entry__is_deleted=False,
                                         entry__date__lte=cutoff) \
        .exclude(entry__system_kind="CLOSING").filter(Q(account__class_digit="6") | Q(account__class_digit="7"))
    if branch is not None:rows=rows.filter(entry__branch=branch)
    rows=rows.values("entry__date__month", "account__class_digit").annotate(d=Sum("debit"),cr=Sum("credit"))
    per = {m: [0, 0] for m in range(1, 13)}
    for r in rows:
        m = r["entry__date__month"]
        if r["account__class_digit"] == "7":
            per[m][0] += (r["cr"] or 0) - (r["d"] or 0)
        else:
            per[m][1] += (r["d"] or 0) - (r["cr"] or 0)
    months = []
    m0 = y.start_date.month
    order = [((m0 - 1 + i) % 12) + 1 for i in range(12)]
    vmax = max([1] + [max(per[m]) for m in order])
    bw = 590 / 12
    for i, m in enumerate(order):
        p, ch = per[m]
        hp, hc = max(p, 0) / vmax * 165, max(ch, 0) / vmax * 165
        w2 = (bw - 10) / 2
        x = 44 + i * bw
        months.append({"m": MONTHS[m - 1], "p": p, "c": ch, "x": x, "y": 190 - hp, "h": hp, "xc": x + w2, "yc": 190 - hc, "hc": hc,
                       "w": w2, "cx": x + w2})
    natures = [{"k": k, "label": lab, "v": S.solde(bal, k)} for k, lab in NATURES]
    natures = sorted([n for n in natures if n["v"] > 0], key=lambda n: -n["v"])
    nmax = max([1] + [n["v"] for n in natures])
    for n in natures:
        n["pct"] = round(n["v"] / nmax * 100)
    alerts = []
    nd = drafts.count()
    if nd:
        alerts.append({"icon": "edit", "title": f"{nd} écriture(s) à valider", "text": f"Brouillons de l'exercice {y.year}",
                       "url": "acc-operations-list", "q": "filter=DRAFT"})
    for e in unbalanced[:5]:
        alerts.append({"icon": "scale", "title": f"Écriture déséquilibrée · {e.number}",
                       "text": f"{e.label} · écart {S.money(abs(e.gap))} XAF", "url": "acc-operations-list", "q": f"q={e.number}"})
    pend = M.ImportBatch.objects.filter(company=c).exclude(status="VALIDATED")
    if branch is not None:pend=pend.filter(branch=branch)
    if pend.exists():
        alerts.append({"icon": "down", "title": f"{pend.count()} transaction(s) importée(s) non validée(s)",
                       "text": ", ".join(sorted({b.get_module_display() for b in pend})), "url": "acc-transactions-list", "q": ""})
    for n, (d, cr) in sorted(bal.items()):
        if n.startswith("40") and d > cr:
            alerts.append({"icon": "scale", "title": f"Solde anormal · {n}", "text": f"Fournisseur débiteur de {S.money(d - cr)} XAF",
                           "url": "acc-plan-list", "q": f"q={n}"})
    s47 = S.solde(bal, "47")
    if s47:
        alerts.append({"icon": "scale", "title": "Compte d'attente non soldé",
                       "text": f"47 : {S.money(abs(s47))} XAF à régulariser avant la clôture", "url": "acc-plan-list", "q": "q=47"})
    if overdraft:
        alerts.append({"icon": "bank", "title": "Compte de trésorerie créditeur",
                       "text": f"Découvert de {S.money(overdraft)} XAF (classé en trésorerie-passif au bilan)",
                       "url": "acc-plan-list", "q": "filter=5"})
    if cash < st.cash_alert_threshold:
        alerts.append({"icon": "bank", "title": "Trésorerie nette sous le seuil",
                       "text": f"Trésorerie nette {S.money(cash)} XAF (seuil {S.money(st.cash_alert_threshold)})",
                       "url": "acc-plan-list", "q": "filter=5"})
    nf = future.count()
    if nf:
        alerts.append({"icon": "cal", "title": f"{nf} écriture(s) datée(s) après le {cutoff:%d/%m/%Y}",
                       "text": "Validées mais postérieures à l'arrêté : non comprises dans ce tableau de bord",
                       "url": "acc-operations-list", "q": "filter=VALIDATED"})
    span = (y.end_date - y.start_date).days or 1
    pct = round(min(1, max(0, (today - y.start_date).days / span)) * 100) if y.status == "OPEN" else 100
    usable = len(S.postable_accounts(c))
    ctx.update(cutoff=cutoff, overdraft=overdraft, n_future=nf,
               ca=_mx(ca), result=result, result_mx=_mx(result), cash=cash, cash_mx=_mx(cash), treasury=treasury,
               n_valid=n_valid, n_draft=nd, n_unbalanced=unbalanced.count(), usable=usable,
               n_accounts=M.Account.objects.filter(company=c).count(), months=months, vmax=f"{vmax / 1e6:.0f}M" if vmax >= 1e6 else S.money(vmax),
               natures=natures, alerts=alerts[:8], n_alerts=len(alerts), pct=pct,
               margin=round(result / ca * 100) if ca else 0,
               n_journals=entries.filter(status="VALIDATED", date__lte=cutoff).values("journal").distinct().count())
    return render(request, "accounting/dashboard.html", ctx)


@require_priv("ACCOUNTING.parametrage.read")
def settings_view(request):
    c = request.company
    s = S.settings_for(c)
    can_edit = request.user.has_priv("ACCOUNTING.parametrage.edit")
    if request.method == "POST" and can_edit:
        form = AccSettingsForm(request.POST, instance=s, company=c)
        if form.is_valid():
            try:
                with transaction.atomic():
                    S.save_settings(c, request.user, form)
            except BusinessError as e:
                form.add_error(e.field if e.field in form.fields else None, e.message)
            else:
                messages.success(request, "Paramètres enregistrés", extra_tags="check")
                return redirect("accounting:settings")
        messages.error(request, "Vérifiez les champs signalés", extra_tags="x")
    else:
        form = AccSettingsForm(instance=s, company=c)
    return render(request, "transport/settings.html", {"form": form, "can_edit": can_edit, "branch": None})


# ─── États ──────────────────────────────────────────────────────────────────
def _d(v, default):
    try:
        return date.fromisoformat(v) if v else default
    except ValueError:
        return default


def report_branches(request):
    if request.user.company_id!=request.company.pk:raise PermissionDenied
    branches=Branch.objects.filter(company=request.company)
    return branches if all_branches(request.user) else branches.filter(pk__in=request.user.branches.all())


def report_branch(request):
    branches=report_branches(request)
    raw=request.GET.get('agence')
    if raw:
        branch=branches.filter(pk=uid(raw)).first()
        if branch is None:raise PermissionDenied
        return branch
    if all_branches(request.user):return None
    branch=branches.filter(pk=getattr(getattr(request,'branch',None),'pk',None)).first() or branches.first()
    if branch is None:raise PermissionDenied
    return branch


def report_params(request, key):
    """Paramètres d'un état ; période par défaut = exercice courant jusqu'à aujourd'hui."""
    c, G = request.company, request.GET
    cur = S.current_year(c)
    today = timezone.localdate()
    default_to = min(today, cur.end_date) if cur else today
    default_from = cur.start_date if cur else date(today.year, 1, 1)
    p = {"du": _d(G.get("du"), default_from), "au": _d(G.get("au"), default_to),
         "branch": report_branch(request),
         "mode": G.get("mode") or "final", "classe": G.get("classe", ""), "prefixe": G.get("prefixe", "")}
    if key in ("bilan", "resultat"):
        p["year"] = S.year_of(c, p["au"]) or cur
        if p["year"]:
            p["du"] = p["year"].start_date
    else:
        p["year"] = S.year_of(c, p["du"]) or cur
        if p["year"] and p["au"] > p["year"].end_date:  # un état porte sur un seul exercice
            p["au"] = p["year"].end_date
    if G.get("journal"):
        p["journal"] = M.Journal.objects.filter(company=c, code=G["journal"]).first()
    if G.get("compte"):
        p["account"] = M.Account.objects.filter(company=c, number=G["compte"].split(" ")[0]).first()
    return p


@login_required  # droits vérifiés par état, dans la vue
def report(request, key):
    titles = {k: (t, d) for k, t, d in R.REPORTS}
    if key not in titles:
        raise Http404
    u = request.user
    if not (u.has_priv("ACCOUNTING.etats_financiers.read") and u.has_priv(f"ACCOUNTING.etats_financiers.{key}")):
        raise PermissionDenied("Vous n'avez pas le droit d'accéder à cet état.")
    c = request.company
    p = report_params(request, key)
    data = None
    error = ""
    if request.GET.get("go") or request.GET.get("fmt"):
        if p["year"] is None:
            error = "Aucun exercice : créez-en un dans Configurations › Exercices."
        elif key == "releve" and p.get("account") is None:
            error = "Choisissez un compte."
        elif p["au"] < p["du"]:
            error = "La date de fin précède la date de début."
        else:
            data = R.BUILDERS[key](c, p)
    if data and request.GET.get("fmt") == "csv":
        if not u.has_priv("ACCOUNTING.etats_financiers.export"):
            raise PermissionDenied
        S.acc_emit("etats_financiers", "export", label=f"Export {titles[key][0]} · {R.period_text(p)}")
        resp = HttpResponse(content_type="text/csv; charset=utf-8")
        resp["Content-Disposition"] = f'attachment; filename="{key}-{p["du"]:%Y%m%d}-{p["au"]:%Y%m%d}.csv"'
        resp.write("﻿")
        w = csv.writer(resp, delimiter=";")
        head, rows = data["csv"]
        w.writerow(head)
        w.writerows(rows)
        return resp
    accounts = [(a.number, f"{a.number} · {a.label}") for a in M.Account.objects.filter(company=c, is_leaf=True).order_by("number")] \
        if key == "releve" else []
    ctx = {"key": key, "title": titles[key][0], "p": p, "data": data, "error": error, "today": timezone.localdate(),
           "branches": report_branches(request).order_by("code"), "accounts": accounts,
           "all_branches":all_branches(request.user),
           "journals": M.Journal.objects.filter(company=c).order_by("code"), "classes": sorted(R.CLASSES.items()),
           "years": M.FiscalYear.objects.filter(company=c).exclude(status="CANCELLED").order_by("-year"),
           "modes": [("final", "Comptes finaux"), ("all", "Tous les comptes"), ("2", "Comptes principaux (2 chiffres)"),
                     ("3", "Comptes divisionnaires (3 chiffres)"), ("4", "Sous-comptes (4 chiffres)")],
           "q": request.GET}
    return render(request, "accounting/report.html", ctx)
