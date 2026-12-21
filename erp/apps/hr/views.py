"""Talencia — Paramétrage, Dossier salarié, Tableau de bord."""
from datetime import date

from django.contrib import messages
from django.core.exceptions import PermissionDenied
from apps.tenancy import db as transaction
from django.db.models import Count, Q, Sum
from django.forms.models import model_to_dict
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from apps.audit.models import AuditEvent
from apps.core.errors import BusinessError
from apps.hr import models as M
from apps.hr import services as S
from apps.hr.forms import HrSettingsForm
from apps.iam.decorators import require_priv
from apps.ui.crud import done, fail

MAX_UPLOAD = 10 * 1024 * 1024
ALLOWED = (".pdf", ".jpg", ".jpeg", ".png")


@require_priv("HRPAYROLL.parametrage.read")
def settings_view(request):
    s = S.settings_for(request.company)
    can_edit = request.user.has_priv("HRPAYROLL.parametrage.edit")
    if request.method == "POST" and can_edit:
        form = HrSettingsForm(request.POST, instance=s)
        if form.is_valid():
            with transaction.atomic():
                obj = form.save()
                M.HrSettingsVersion.objects.create(settings=obj, user=request.user,
                                                   data={k: str(v) for k, v in model_to_dict(obj).items()})
                base = M.SalaryBase.objects.filter(company=request.company, code="SALCNPS").first()
                if base and base.ceiling != obj.cnps_ceiling:  # plafond CNPS synchronisé avec l'assiette
                    base.ceiling = obj.cnps_ceiling
                    base.save(update_fields=["ceiling", "updated_at", "version"])
                S.hr_emit("parametrage", "edit", obj=obj, label="Paramétrage Talencia modifié",
                          diff={k: str(form.cleaned_data.get(k)) for k in form.changed_data})
            messages.success(request, "Paramètres enregistrés", extra_tags="check")
            return redirect("hr:settings")
        messages.error(request, "Vérifiez les champs signalés", extra_tags="x")
    else:
        form = HrSettingsForm(instance=s)
    return render(request, "transport/settings.html", {"form": form, "can_edit": can_edit, "branch": None,
        "statutory_review_required": request.company.settings.country_profile_data.get("statutory_review") == "REQUIRED"})


# ─── Dossier salarié ────────────────────────────────────────────────────────
TABS = [("apercu", "Aperçu"), ("experiences", "Expériences"), ("etudes", "Études"), ("enfants", "Enfants"),
        ("documents", "Documents"), ("historique", "Historique")]


def _timeline(person):
    ids = {str(person.pk): "hr.person"}
    for model in (M.Contract,):
        for pk in model.objects.filter(person=person).values_list("pk", flat=True):
            ids[str(pk)] = "contract"
    for model in (M.LeaveRequest, M.Absence, M.Suspension, M.CareerMove, M.Transfer, M.Mission, M.Training):
        for pk in model.objects.filter(contract__person=person).values_list("pk", flat=True):
            ids[str(pk)] = model._meta.model_name
    from apps.payroll.models import Loan
    for pk in Loan.objects.filter(contract__person=person).values_list("pk", flat=True):
        ids[str(pk)] = "loan"
    return AuditEvent.objects.filter(object_id__in=list(ids)).select_related("user").order_by("-at")[:80]


@require_priv("HRPAYROLL.personnel.read")
def dossier(request, pk=None):
    if pk is None:
        q = request.GET.get("q", "").strip()
        people = M.Person.objects.filter(company=request.company)
        if q:
            people = people.filter(Q(last_name__icontains=q) | Q(first_name__icontains=q) | Q(matricule__icontains=q))
        first = people.order_by("last_name").first()
        if first and not q:
            return redirect("hr:dossier", pk=first.pk)
        return render(request, "hr/dossier.html", {"people": people[:40], "q": q, "p": None})
    p = get_object_or_404(M.Person, company=request.company, pk=pk)
    tab = request.GET.get("tab", "apercu")
    can_edit = request.user.has_priv("HRPAYROLL.personnel.edit")
    if request.method == "POST":
        if not can_edit:
            raise PermissionDenied
        try:
            return _dossier_post(request, p)
        except BusinessError as e:
            return fail(request, e.message)
    c = p.contracts.exclude(status="STOPPED").select_related("contract_type", "position", "branch", "department", "grade",
                                                             "category").first()
    ctx = {"p": p, "tab": tab, "tabs": TABS, "c": c, "can_edit": can_edit, "contracts": p.contracts.select_related(
        "contract_type", "position").order_by("-start_date"),
           "people": M.Person.objects.filter(company=request.company).order_by("last_name")[:300],
           "show_salary": request.user.has_priv("HRPAYROLL.personnel_employe.view_salary")}
    if tab == "apercu" and c:
        ctx["balance"] = S.leave_balance(c)
        ctx["allowances"] = c.allowances.select_related("allowance")
        from apps.payroll.models import Loan, Payslip
        ctx["last_slip"] = Payslip.objects.filter(contract=c).order_by("-period__period").first()
        ctx["loans"] = [l for l in Loan.objects.filter(contract=c, status="APPROVED")]
    elif tab == "documents":
        ctx["docs"] = p.documents.all()
        ctx["doc_types"] = M.DOC_TYPES
    elif tab == "historique":
        ctx["events"] = _timeline(p)
    return render(request, "hr/dossier.html", ctx)


def _date(v, month=False):
    if not v:
        return None
    try:
        return date.fromisoformat(v + "-01" if month and len(v) == 7 else v)
    except ValueError:
        raise BusinessError("REQUIRED")


@transaction.atomic
def _dossier_post(request, p):
    op, P = request.POST.get("op"), request.POST
    url = reverse("hr:dossier", args=[p.pk]) + f"?tab={request.POST.get('tab', 'apercu')}"
    if op == "exp_add":
        if not P.get("employer") or not P.get("start_month"):
            raise BusinessError("REQUIRED")
        M.PersonExperience.objects.create(person=p, employer=P["employer"], position=P.get("position", ""),
                                          start_month=_date(P["start_month"], True), end_month=_date(P.get("end_month"), True))
        S.hr_emit("personnel", "edit", obj=p, label=f"Expérience ajoutée · {P['employer']}")
    elif op == "edu_add":
        if not P.get("diploma") or not P.get("year", "").isdigit():
            raise BusinessError("REQUIRED")
        M.PersonEducation.objects.create(person=p, diploma=P["diploma"], school=P.get("school", ""), year=int(P["year"]))
        S.hr_emit("personnel", "edit", obj=p, label=f"Diplôme ajouté · {P['diploma']}")
    elif op == "child_add":
        if not P.get("full_name") or not P.get("birth_date"):
            raise BusinessError("REQUIRED")
        M.PersonChild.objects.create(person=p, full_name=P["full_name"].upper(), birth_date=_date(P["birth_date"]),
                                     sex=P.get("sex", "M"), is_dependent=P.get("is_dependent") == "on")
        S.sync_children(p)
        S.hr_emit("personnel", "edit", obj=p, label=f"Enfant ajouté · {P['full_name'].upper()}")
    elif op == "doc_add":
        f = request.FILES.get("file")
        if not f:
            raise BusinessError("REQUIRED")
        if f.size > MAX_UPLOAD:
            return fail(request, "Fichier trop volumineux (10 Mo maximum)")
        if not f.name.lower().endswith(ALLOWED):
            return fail(request, "Formats acceptés : PDF, JPEG, PNG")
        d = M.PersonDocument(person=p, doc_type=P.get("doc_type", "OTHER"), file_name=f.name[:200], size=f.size,
                             expires_on=_date(P.get("expires_on")), uploaded_by=request.user)
        d.file.save(f.name, f, save=True)
        S.hr_emit("personnel", "edit", obj=p, label=f"Document joint · {f.name}")
    elif op in ("exp_del", "edu_del", "child_del", "doc_del"):
        model = {"exp_del": M.PersonExperience, "edu_del": M.PersonEducation, "child_del": M.PersonChild,
                 "doc_del": M.PersonDocument}[op]
        obj = get_object_or_404(model, person=p, pk=P.get("id"))
        obj.delete()
        if op == "child_del":
            S.sync_children(p)
        S.hr_emit("personnel", "edit", obj=p, label="Élément du dossier supprimé")
    else:
        return fail(request, "Action inconnue")
    return done(request, url, "Dossier mis à jour", "check")


@require_priv("HRPAYROLL.personnel.read")
def document(request, pk):
    from django.http import FileResponse
    d = get_object_or_404(M.PersonDocument, pk=pk, person__company=request.company)
    from apps.hr.screens import PersonScreen
    PersonScreen().get_object(request, d.person_id)
    try:
        stream = d.file.open("rb")
    except OSError:
        raise Http404 from None
    response = FileResponse(stream, as_attachment=True, filename=d.file_name)
    response["Cache-Control"] = "private, no-store"
    return response


# ─── Tableau de bord ────────────────────────────────────────────────────────
@require_priv("HRPAYROLL.tableau_de_bord.read")
def dashboard(request):
    from apps.payroll.models import PayPeriod, Payment, Payslip
    from apps.payroll.services import current_key
    c, today = request.company, timezone.localdate()
    key = request.GET.get("period") or current_key()
    live = M.Contract.objects.filter(company=c, status="ACTIVE")
    period = PayPeriod.objects.filter(company=c, period=key).first()
    slips = Payslip.objects.filter(company=c, period__period=key)
    year = key[:4]
    series = []
    for m in range(1, int(key[5:]) + 1):
        k = f"{year}-{m:02d}"
        q = Payslip.objects.filter(company=c, period__period=k)
        agg = q.aggregate(g=Sum("gross"), n=Sum("net"))
        series.append({"k": k, "m": M.MONTHS_SHORT[m - 1], "gross": agg["g"] or 0, "net": agg["n"] or 0,
                       "sim": q.filter(status="SIMULATED").exists()})
    vmax = max([1] + [x["gross"] for x in series])
    bw = 590 / max(1, len(series))
    for i, x in enumerate(series):
        x["x"], x["w"] = 44 + i * bw + bw * .18, bw * .3
        x["h"] = 165 * x["gross"] / vmax
        x["y"] = 190 - x["h"]
        x["hn"] = 165 * x["net"] / vmax
        x["yn"] = 190 - x["hn"]
        x["xn"] = x["x"] + x["w"] + 2
        x["cx"] = 44 + i * bw + bw / 2
    branches = list(live.values("branch__name").annotate(n=Count("pk")).order_by("-n")[:8])
    bmax = max([1] + [b["n"] for b in branches])
    for b in branches:
        b["pct"] = round(100 * b["n"] / bmax)
    alerts = S.alerts(c, today)
    agg = slips.aggregate(n=Sum("net"), k=Count("pk"), v=Count("pk", filter=Q(status__in=["VALIDATED", "CLOSED"])),
                          p=Count("pk", filter=Q(settlement_status="PAID")), np=Sum("net", filter=Q(settlement_status="PAID")))
    from apps.hr.models import ExternalStaff, Internship
    ctx = {"key": key, "label": S.period_label(key), "period": period, "today": today,
           "permanents": live.filter(contract_type__kind="PERMANENT").count(),
           "temporaries": live.filter(contract_type__kind="TEMPORARY").count(),
           "interns": Internship.objects.filter(company=c, status="ACTIVE").count(),
           "externals": ExternalStaff.objects.filter(company=c, status="ACTIVE").count(),
           "mass": Payslip.objects.filter(company=c, period__year=int(year), status__in=["VALIDATED", "CLOSED"])
           .aggregate(s=Sum("gross"))["s"] or 0,
           "net": (agg["n"] or 0) - (agg["np"] or 0), "n_slips": agg["k"] or 0, "n_validated": agg["v"] or 0,
           "n_paid": agg["p"] or 0, "series": series, "vmax": vmax, "branches": branches,
           "vmax_label": f"{vmax / 1e6:.1f} M".replace(".", ",") if vmax >= 1e6 else f"{vmax / 1e3:.0f} k",
           "payments": Payment.objects.filter(company=c).select_related("expense_type", "person", "partner")[:7],
           "alerts": alerts[:8], "n_alerts": len(alerts), "n_live": live.count()}
    return render(request, "hr/dashboard.html", ctx)
