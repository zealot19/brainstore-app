"""G-HR — écrans : configuration, personnel, contrats et événements RH."""
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.shortcuts import render
from django.urls import path, reverse
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.hr import forms as F
from apps.hr import models as M
from apps.hr import services as S
from apps.transport.scope import scope
from apps.treasury.models import Treasury
from apps.ui.crud import Action, Col, CrudScreen, Transition, done, fail, is_fetch, uid

PERSON = lambda o: o.contract.person.full_name  # noqa: E731
MAT = lambda o: o.contract.person.matricule  # noqa: E731


class HrScreen(CrudScreen):
    """Écran G-HR : privilèges HRPAYROLL.<fonction>.*, chaque écriture tracée."""
    module = "HRPAYROLL"
    status_field = None
    code_field = None
    upper_fields = ()

    def perform_save(self, request, form, is_new):
        obj = form.save(commit=False)
        for f in self.upper_fields:
            setattr(obj, f, (getattr(obj, f) or "").upper().strip())
        if is_new:
            obj.company = request.company
        if self.code_field:
            self.check_code(request, obj, self.code_field)
        self.before_save(request, obj, form, is_new)
        obj.save()
        form.save_m2m()
        self.after_save(request, obj, form, is_new)
        S.hr_emit(self.function, "create" if is_new else "edit", obj=obj,
                  label=f"{'Création' if is_new else 'Modification'} · {self.label(obj)}")
        return obj

    def before_save(self, request, obj, form, is_new):
        pass

    def after_save(self, request, obj, form, is_new):
        pass

    def perform_delete(self, request, obj):
        S.hr_emit(self.function, "delete", obj=obj, label=f"Suppression · {self.label(obj)}")
        obj.soft_delete() if hasattr(obj, "soft_delete") else obj.delete()

    def check_code(self, request, obj, field):
        val = getattr(obj, field)
        if val and self.model.objects.filter(company=request.company, **{field: val}).exclude(pk=obj.pk).exists():
            raise BusinessError("CODE_EXISTS" if field != "matricule" else "MATRICULE_EXISTS", field=field)

    def initial(self, request, source=None):
        if source is not None:
            d = super().initial(request, source)
            if self.code_field and d.get(self.code_field):
                d[self.code_field] = f"{d[self.code_field]}-COPIE"[:12]
            return d
        return self.new_initial(request)

    def new_initial(self, request):
        return {}

    def get_object_contract(self, request):
        pk = request.GET.get("contract")
        return M.Contract.objects.filter(company=request.company, pk=uid(pk)).first() if pk else None


def _contract_qs(request, model):
    return scope(model.objects.filter(company=request.company), request, "contract__branch").select_related(
        "contract__person", "contract__position")


# ═══ Configuration ══════════════════════════════════════════════════════════
class DepartmentScreen(HrScreen):
    id, menu, title, base, function = "hr-departements", "hr-conf", "Départements", "rh/configuration/departements", "departements"
    model, form_class = M.Department, F.DepartmentForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "name"]
    columns = [Col("code", "Code", "code", sort="code"), Col("name", "Nom du département", sort="name"),
               Col("parent", "Rattaché à", value=lambda o: o.parent.name if o.parent_id else "—"),
               Col("n", "Effectif", "num", value=lambda o: o.n)]

    def get_queryset(self, request):
        return M.Department.objects.filter(company=request.company).select_related("parent").annotate(
            n=Count("contracts", filter=~Q(contracts__status="STOPPED") & Q(contracts__is_deleted=False))).order_by("code")

    def label(self, o):
        return o.name

    def before_save(self, request, obj, form, is_new):
        p = obj.parent
        while p is not None:
            if p.pk == obj.pk:
                raise BusinessError("DEPT_CYCLE", field="parent")
            p = p.parent

    def can_delete(self, o):
        n = o.contracts.exclude(status="STOPPED").count()
        if n:
            return False, f"{n} contrat(s) en cours : réaffectez-les d'abord"
        if o.children.exists():
            return False, "Des sous-départements y sont rattachés"
        return True, ""


class PositionScreen(HrScreen):
    id, menu, title, base, function = "hr-postes", "hr-conf", "Postes", "rh/configuration/postes", "postes"
    model, form_class = M.Position, F.PositionForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("category", "Catégorie", value=lambda o: str(o.category) if o.category_id else "Non catégorisé"),
               Col("schedule", "Emploi du temps", value=lambda o: o.schedule.label if o.schedule_id else "—")]

    def get_queryset(self, request):
        return M.Position.objects.filter(company=request.company).select_related("category", "schedule")

    def label(self, o):
        return o.label

    def new_initial(self, request):
        return {"schedule": M.WorkSchedule.objects.filter(company=request.company, code="DEFAUT").values_list("pk", flat=True).first()}

    def can_delete(self, o):
        return (False, "Poste occupé par des contrats") if o.contracts.exists() else (True, "")


class TreasuryScreen(HrScreen):
    """Trésoreries partagées avec G-Booking : une seule liste de banques et caisses par société."""
    id, menu, title, base, function = "hr-tresorerie", "hr-conf", "Trésorerie", "rh/configuration/tresorerie", "tresorerie"
    model, form_class = Treasury, F.TreasuryForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label", "rib"]
    filter_field, filter_values = "kind", [("BANK", "Banque"), ("CASH", "Caisse")]
    columns = [Col("kind", "Type", "chip"), Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("rib", "Numéro (RIB)", value=lambda o: o.rib or "—"), Col("gl_account", "Compte comptable", "code"),
               Col("balance", "Solde", "money", value=lambda o: _balance(o))]

    def get_queryset(self, request):
        return Treasury.objects.filter(company=request.company, kind__in=["BANK", "CASH"])

    def label(self, o):
        return f"{o.code} · {o.label}"

    def before_save(self, request, obj, form, is_new):
        if is_new:
            obj.nature = "MAIN"

    def can_delete(self, o):
        if o.operations.exists() or o.payments.exists() or o.sessions.exists():
            return False, "Trésorerie mouvementée : désactivez-la"
        return True, ""


def _balance(t):
    from apps.treasury.services import balance
    return balance(t)


class GradeScreen(HrScreen):
    id, menu, title, base, function = "hr-grades", "hr-conf", "Grades", "rh/configuration/grades", "grades"
    model, form_class = M.Grade, F.GradeForm
    columns = [Col("sort_order", "Ordre", "num", sort="sort_order"), Col("label", "Libellé", sort="label")]
    search_fields = ["label"]

    def label(self, o):
        return o.label

    def before_save(self, request, obj, form, is_new):
        if M.Grade.objects.filter(company=request.company, sort_order=obj.sort_order).exclude(pk=obj.pk).exists():
            raise BusinessError("CODE_EXISTS", field="sort_order")

    def can_delete(self, o):
        return (False, "Grade attribué") if M.Contract.objects.filter(grade=o).exists() else (True, "")


class CategoryScreen(HrScreen):
    id, menu, title, base, function = "hr-categories", "hr-conf", "Grille salariale", "rh/configuration/grille", "categories"
    model, form_class = M.SalaryCategory, F.CategoryForm
    code_field, upper_fields = "code", ("code",)
    columns = [Col("code", "Catégorie", "code", sort="sort_order"), Col("min_salary", "Salaire minimum", "money", sort="min_salary"),
               Col("sector", "Convention")]
    search_fields = ["code"]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Catégorie utilisée") if M.Contract.objects.filter(category=o).exists() or \
            M.Position.objects.filter(category=o).exists() else (True, "")


class PartnerScreen(HrScreen):
    id, menu, title, base, function = "hr-partenaires", "hr-conf", "Partenaires", "rh/configuration/partenaires", "partenaires"
    model, form_class = M.Partner, F.PartnerForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"),
               Col("pay_mode", "Mode de paiement"), Col("bank_domiciliation", "Domiciliation")]

    def label(self, o):
        return o.label

    def new_initial(self, request):
        return {"pay_mode": "TRANSFER"}

    def can_delete(self, o):
        return (False, "Bénéficiaire de retenues") if M.Deduction.objects.filter(beneficiary=o).exists() else (True, "")


class ContractTypeScreen(HrScreen):
    id, menu, title, base, function = "hr-typescontrat", "hr-conf", "Types de contrat", "rh/configuration/types-contrat", "types_contrat"
    model, form_class = M.ContractType, F.ContractTypeForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"), Col("kind", "Type", "chip"),
               Col("months", "Période", value=lambda o: f"{o.months} mois" if o.months else "Indéterminée"),
               Col("renewals", "Renouvellement")]

    def label(self, o):
        return o.label

    def can_delete(self, o):
        return (False, "Type utilisé par des contrats") if M.Contract.objects.filter(contract_type=o).exists() else (True, "")


class ExpenseTypeScreen(HrScreen):
    id, menu, title, base, function = "hr-typesdepense", "hr-conf", "Types de dépense", "rh/configuration/types-depense", "types_depense"
    model, form_class = M.ExpenseType, F.ExpenseTypeForm
    search_fields = ["label", "gl_account"]
    columns = [Col("label", "Libellé", sort="label"), Col("gl_account", "Compte", "code"),
               Col("origin", "Origine", "chip", value=lambda o: "Système" if o.is_system else "Personnalisé")]

    def label(self, o):
        return o.label

    def can_delete(self, o):
        return (False, "Suppression non autorisée (système)") if o.is_system else (True, "")


class SalaryBaseScreen(HrScreen):
    id, menu, title, base, function = "hr-assiettes", "hr-conf", "Assiettes de salaire", "rh/configuration/assiettes", "assiettes"
    model, form_class = M.SalaryBase, F.SalaryBaseForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé"),
               Col("ceiling", "Plafond", "money", value=lambda o: _ceiling(o)),
               Col("items", "Éléments inclus", "wrap", value=lambda o: ", ".join(a.code for a in o.allowances.all()))]

    def get_queryset(self, request):
        return M.SalaryBase.objects.filter(company=request.company).prefetch_related("allowances")

    def label(self, o):
        return o.code

    def after_save(self, request, obj, form, is_new):
        if obj.code == "SALCNPS" and obj.ceiling:  # plafond CNPS synchronisé avec le paramétrage
            st = S.settings_for(request.company)
            st.cnps_ceiling = obj.ceiling
            st.save(update_fields=["cnps_ceiling", "updated_at"])

    def can_delete(self, o):
        return (False, "Assiette système") if o.is_system else (True, "")


def _ceiling(o):
    return S.settings_for(o.company).cnps_ceiling if o.code == "SALCNPS" else o.ceiling


class AllowanceScreen(HrScreen):
    id, menu, title, base, function = "hr-avantages", "hr-conf", "Avantages de salaire", "rh/configuration/avantages", "avantages"
    model, form_class = M.Allowance, F.AllowanceForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    filter_field = "kind"
    filter_values = [("BONUS", "Prime"), ("INDEMNITY", "Indemnité"), ("IN_KIND", "Avantage en nature"),
                     ("EXCEPTIONAL", "Élément exceptionnel")]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé", sort="label"), Col("kind", "Type"),
               Col("attribution", "Attribution", "chip"), Col("is_permanent", "Permanent", "bool"),
               Col("is_variable", "Variable", "bool"), Col("prorata", "Prorata", "bool"), Col("active", "Actif", "bool")]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return False, "Désactivez la rubrique plutôt que de la supprimer"

    def before_save(self, request, obj, form, is_new):
        from apps.payroll.models import PayslipLine
        if not is_new and "code" in form.changed_data and PayslipLine.objects.filter(
                payslip__company=request.company, code=form.initial.get("code")).exists():
            raise BusinessError("CODE_EXISTS", field="code")


class DeductionScreen(HrScreen):
    id, menu, title, base, function = "hr-retenues", "hr-conf", "Retenues sur salaire", "rh/configuration/retenues", "retenues"
    model, form_class = M.Deduction, F.DeductionForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    filter_field = "kind"
    filter_values = [("TAX", "Impôt"), ("LEVY", "Taxe"), ("SOCIAL", "Cotisation sociale"), ("LOAN", "Prêts / avances")]
    columns = [Col("code", "Code", "code", sort="sort_order"), Col("label", "Libellé"), Col("kind", "Type"),
               Col("base", "Assiette", "code", value=lambda o: o.base.code if o.base_id else (f"= {o.depends_on}" if o.depends_on else "—")),
               Col("scale", "Barème", value=lambda o: o.rule.code if o.rule_id else o.scale.code if o.scale_id else "—"),
               Col("rate_employee", "Salarial", value=lambda o: _pct(o.rate_employee)),
               Col("rate_employer", "Patronal", value=lambda o: _pct(o.rate_employer))]

    def get_queryset(self, request):
        return M.Deduction.objects.filter(company=request.company).select_related("base", "scale", "rule")

    def label(self, o):
        return o.code

    def can_delete(self, o):
        return (False, "Retenue système : désactivez-la") if o.is_system else (True, "")


def _pct(v):
    return f"{Decimal(v).normalize():f} %".replace(".", ",") if v else "—"


class PermissionScreen(HrScreen):
    id, menu, title, base, function = "hr-permissions", "hr-conf", "Permissions", "rh/configuration/permissions", "permissions"
    model, form_class = M.LeavePermission, F.PermissionForm
    search_fields = ["label"]
    columns = [Col("label", "Libellé", sort="label"), Col("days", "Nb jours", "num", sort="days")]

    def label(self, o):
        return o.label


class ScheduleScreen(HrScreen):
    id, menu, title, base, function = "hr-emploidutemps", "hr-conf", "Emploi du temps", "rh/configuration/emploi-du-temps", "emploi_du_temps"
    model, form_class = M.WorkSchedule, F.ScheduleForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé"),
               Col("weekly_hours", "Heures normales / sem.", "num"), Col("night_work", "Travail de nuit", "bool"),
               Col("total", "Total des horaires", value=lambda o: f"{_slots_total(o.slots):g} h")]
    row_actions = [Action("slots", "Horaires", "clock", "sheet", lambda s, o: reverse("hr-emploidutemps-slots", args=[o.pk]),
                          priv=".edit")]

    def label(self, o):
        return o.label

    def can_delete(self, o):
        if o.is_system:
            return False, "Planning par défaut : non supprimable"
        return (False, "Emploi du temps utilisé") if M.Contract.objects.filter(schedule=o).exists() else (True, "")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/horaires/", login_required(self.slots_view), name=f"{self.id}-slots")]

    def slots_view(self, request, pk):
        self.need(request, ".read")
        o = self.get_object(request, pk)
        days = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
        if request.method == "POST":
            self.need(request, ".edit")
            slots = {}
            for i in range(1, 8):
                vals = [request.POST.get(f"d{i}_{j}", "").strip() for j in range(1, 5)]
                try:
                    slots[str(i)] = _check_day([v for v in vals if v], days[i - 1])
                except BusinessError as e:
                    return fail(request, e.message)
            o.slots = slots
            o.save(update_fields=["slots", "updated_at", "version"])
            S.hr_emit(self.function, "edit", obj=o, label=f"Horaires modifiés · {_slots_total(slots):g} h / semaine")
            msg = f"Horaires enregistrés · {_slots_total(slots):g} h / semaine"
            if abs(_slots_total(slots) - float(o.weekly_hours)) > 0.01:
                msg += f" (≠ {o.weekly_hours:g} h normales)"
            return done(request, self.url("list", flash=o.pk), msg, "clock")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        grid = [(i, days[i - 1], (o.slots.get(str(i), []) + ["", "", "", ""])[:4]) for i in range(1, 8)]
        return render(request, "hr/slots.html", {"o": o, "grid": grid, "total": _slots_total(o.slots)})


def _minutes(t):
    h, m = t.split("h")
    return int(h) * 60 + int(m)


def _check_day(vals, day):
    import re
    spans = []
    for v in vals:
        if not re.fullmatch(r"\d\dh\d\d-\d\dh\d\d", v):
            raise BusinessError("SCHEDULE_SLOT", plage=v, jour=day)
        a, b = (_minutes(x) for x in v.split("-"))
        if a >= 24 * 60 or b >= 24 * 60:
            raise BusinessError("SCHEDULE_SLOT", plage=v, jour=day)
        if b <= a:
            b += 24 * 60  # plage de nuit (passe minuit)
        for s, e in spans:
            if a < e and s < b:
                raise BusinessError("SCHEDULE_SLOT", plage=v, jour=day)
        spans.append((a, b))
    return vals


def _slots_total(slots):
    total = 0
    for vals in (slots or {}).values():
        for v in vals:
            try:
                a, b = (_minutes(x) for x in v.split("-"))
            except ValueError:
                continue
            total += (b - a) % (24 * 60)
    return total / 60


class ScaleScreen(HrScreen):
    id, menu, title, base, function = "hr-baremes", "hr-conf", "Barèmes", "rh/configuration/baremes", "baremes"
    model, form_class = M.Scale, F.ScaleForm
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé"),
               Col("n", "Tranches", value=lambda o: f"{len(o.brackets)} · {'progressif' if o.mode == 'PROGRESSIVE' else 'forfaitaire'}")]
    row_actions = [Action("brackets", "Configuration des plages", "sliders", "sheet",
                          lambda s, o: reverse("hr-baremes-brackets", args=[o.pk]), priv=".read")]

    def label(self, o):
        return o.code

    def can_delete(self, o):
        used = M.Deduction.objects.filter(scale=o).exists() or M.Rule.objects.filter(scale=o).exists()
        return (False, "Barème utilisé") if used else (True, "")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/plages/", login_required(self.brackets_view), name=f"{self.id}-brackets")]

    def brackets_view(self, request, pk):
        from apps.hr import scales
        self.need(request, ".read")
        o = self.get_object(request, pk)
        result = None
        if request.method == "POST":
            rows = [{"low": a, "high": b, "rate": c, "fixed": d} for a, b, c, d in zip(
                request.POST.getlist("low"), request.POST.getlist("high"), request.POST.getlist("rate"), request.POST.getlist("fixed"))]
            rows = [{k: "".join(ch for ch in str(v) if ch.isdigit() or ch in ".,").replace(",", ".") for k, v in r.items()}
                    for r in rows]
            if request.POST.get("op") == "test":
                try:
                    br = scales.clean_brackets(rows)
                    x = int("".join(ch for ch in request.POST.get("x", "0") if ch.isdigit()) or 0)
                    return render(request, "ui/crud/_calc.html", {"rows": [("Résultat", scales.r0(scales.apply(br, x)), "ok"),
                                                                           ("Mode", "progressif" if any(b["rate"] for b in br) else "forfaitaire", "")]})
                except BusinessError as e:
                    return render(request, "ui/crud/_calc.html", {"rows": [("Plages", e.message, "warn")]})
            self.need(request, ".edit")
            try:
                o.brackets = scales.clean_brackets(rows)
            except BusinessError as e:
                return fail(request, e.message)
            o.save(update_fields=["brackets", "updated_at", "version"])
            S.hr_emit(self.function, "edit", obj=o, label=f"Plages modifiées · {len(o.brackets)} tranche(s)")
            return done(request, self.url("list", flash=o.pk), "Plages enregistrées", "sliders")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/brackets.html", {"o": o, "rows": o.brackets + [{}], "result": result})


class RuleScreen(HrScreen):
    id, menu, title, base, function = "hr-reglementations", "hr-conf", "Réglementations", "rh/configuration/reglementations", "reglementations"
    model, form_class = M.Rule, F.RuleForm
    form_template="hr/rule_form.html"
    code_field, upper_fields = "code", ("code",)
    search_fields = ["code", "label"]
    wide_form = True
    columns = [Col("code", "Code", "code", sort="code"), Col("label", "Libellé"),
               Col("scale", "Barème", value=lambda o: o.scale.code if o.scale_id else "—"),
               Col("current_version", "Version de base", "num"), Col("active", "Actif", "bool")]
    row_actions = [Action("schedule", "Programmer une version", "calendar", "link", lambda s,o:reverse("hr-reglementations-schedules",args=[o.pk]),priv=".edit"),
                   Action("test", "Tester la formule", "bolt", "sheet", lambda s, o: reverse("hr-reglementations-test", args=[o.pk]),priv=".read")]

    def label(self, o):
        return o.code

    def after_save(self, request, obj, form, is_new):
        if is_new:
            last = obj.versions.first()
            v = (last.version + 1) if last else 1
            M.RuleVersion.objects.create(rule=obj, version=v, source=obj.source, params=obj.params, created_by=request.user)
            M.Rule.objects.filter(pk=obj.pk).update(current_version=v)

    def can_delete(self, o):
        used = M.Deduction.objects.filter(rule=o).exists() or M.Allowance.objects.filter(rule=o).exists()
        return (False, "Réglementation utilisée par des rubriques") if used else (True, "")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/tester/", login_required(self.test_view), name=f"{self.id}-test"),
                path(f"{self.base}/<uuid:pk>/programmations/",login_required(self.schedule_view),name=f"{self.id}-schedules"),
                path(f"{self.base}/<uuid:pk>/programmations/<uuid:schedule_id>/annuler/",login_required(self.cancel_schedule_view),name=f"{self.id}-cancel-schedule")]

    def schedule_view(self,request,pk):
        from apps.hr.rule_schedule import schedule_rule
        self.need(request,'.edit' if request.method=='POST' else '.read')
        rule=self.get_object(request,pk)
        form=F.RuleScheduleForm(request.POST if request.method=='POST' else None,initial={'source':rule.source,'params':rule.params,'active':rule.active})
        if request.method=='POST' and form.is_valid():
            data=form.cleaned_data
            try:
                schedule_rule(request.company,request.user,rule,data['effective_from'],data['effective_until'],data['source'],data['params'],data['reason'],active=data['active'])
            except BusinessError as error:form.add_error(None,error.message)
            else:return done(request,reverse('hr-reglementations-schedules',args=[rule.pk]),'Version programmée. Les paies antérieures sont conservées.')
        return render(request,'hr/rule_schedules.html',{'rule':rule,'form':form,'schedules':rule.schedules.select_related('version','created_by','cancelled_by'),
            'can_schedule':request.user.has_priv('HRPAYROLL.reglementations.edit'),'today':timezone.localdate()},status=422 if request.method=='POST' and form.errors else 200)

    def cancel_schedule_view(self,request,pk,schedule_id):
        from apps.hr.rule_schedule import cancel_schedule
        from django.shortcuts import get_object_or_404
        from django.http import HttpResponseNotAllowed
        if request.method!='POST':return HttpResponseNotAllowed(['POST'])
        self.need(request,'.edit');rule=self.get_object(request,pk)
        item=get_object_or_404(M.RuleSchedule,rule=rule,pk=schedule_id)
        target=reverse('hr-reglementations-schedules',args=[rule.pk])
        try:cancel_schedule(item,request.user,request.POST.get('reason',''))
        except BusinessError as error:return fail(request,error.message,target)
        return done(request,target,'Programmation annulée ; son historique est conservé.')

    def test_view(self, request, pk):
        from apps.hr.rules import evaluate
        from apps.hr import scales
        self.need(request, ".read")
        o = self.get_object(request, pk)
        contracts = M.Contract.objects.filter(company=request.company).exclude(status="STOPPED").select_related("person")[:300]
        if request.method == "POST":
            c = contracts.model.objects.filter(company=request.company, pk=uid(request.POST.get("contract"))).first()
            ctx = {k: Decimal("".join(ch for ch in request.POST.get(k, "0") if ch.isdigit() or ch == ".") or 0)
                   for k in ("SALBASE", "SALBRUT", "SALIMP", "SALCNPS", "CNPS_SAL", "ANCIENNETE", "ENFANTS")}
            if c is not None:
                from apps.payroll.engine import Context, compute
                from apps.payroll.services import current_key, get_period
                data = compute(Context(request.company), c, get_period(request.company, current_key()))
                ctx.update({k: Decimal(v) for k, v in data["bases"].items()})
                ctx.update(SALBASE=Decimal(c.base_salary), ANCIENNETE=data["seniority"], ENFANTS=Decimal(c.person.children_count),
                           CNPS_SAL=Decimal(next((d["emp"] for d in data["deductions"] if d["code"] == "CNPS"), 0)))
            ctx.update(JOURS_PAYES=Decimal(30), MOIS=Decimal(timezone.localdate().month), ANNEE=Decimal(timezone.localdate().year))
            sc = {s.code: s.brackets for s in M.Scale.objects.filter(company=request.company)}
            try:
                res = evaluate(request.POST.get("source") or o.source, ctx, request.POST.get("params", o.params),
                               lambda code, x: scales.apply(sc.get(code, []), x))
                rows = [("Résultat", scales.r0(res), "ok")] + [(k, scales.r0(v) if k != "ANCIENNETE" else v, "")
                                                               for k, v in ctx.items() if k not in ("MOIS", "ANNEE", "JOURS_PAYES")]
            except BusinessError as e:
                rows = [("Formule", e.message, "warn")]
            return render(request, "ui/crud/_calc.html", {"rows": rows})
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/rule_test.html", {"o": o, "contracts": contracts})


# ═══ Personnel ══════════════════════════════════════════════════════════════
class PersonScreen(HrScreen):
    id, menu, title, base, function = "hr-personnel", "hr-rh", "Personnel", "rh/personnel", "personnel"
    model, form_class = M.Person, F.PersonForm
    upper_fields = ("last_name",)
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "INACTIVE": "mute"}
    search_fields = ["matricule", "last_name", "first_name", "phone1", "id_card_no", "cnps_no"]
    new_label = "Nouvel employé"
    steps = [("Présentation", ["matricule", "last_name", "first_name", "birth_country", "birth_date", "birth_place", "sex",
                               "marital_status", "children_count"]),
             ("Identification", ["id_card_no", "id_card_issued_at", "id_card_issued_on", "id_card_expires_on", "passport_no",
                                 "passport_expires_on", "driving_licence_no", "driving_licence_expires_on", "cnps_no",
                                 "cnps_registered_on", "cnps_centre"]),
             ("Contacts", ["bank", "bank_account", "phone1", "phone2", "email", "address"]),
             ("Autres", ["father_name", "mother_name", "spouse_name", "emergency_contact", "comments"])]
    columns = [Col("matricule", "Matricule", "code", sort="matricule"),
               Col("name", "Nom", "user", value=lambda o: o.full_name, sort="last_name", sub=lambda o: o.phone1),
               Col("sex", "Sexe"), Col("age", "Âge", "num", value=lambda o: o.age()),
               Col("marital_status", "Statut civil"), Col("status", "Statut", "status")]
    transitions = [Transition("deactivate", "Désactiver", "x", ["ACTIVE"], lambda o, n, r: S.deactivate_person(o, r.user),
                              ".deactivate", confirm="Le salarié n'apparaîtra plus dans les listes de sélection."),
                   Transition("reactivate", "Réactiver", "check", ["INACTIVE"], lambda o, n, r: S.reactivate_person(o, r.user),
                              ".deactivate")]
    row_actions = [Action("dossier", "Ouvrir le dossier", "user", "link", lambda s, o: reverse("hr:dossier", args=[o.pk])),
                   Action("contract", "Créer un contrat", "doc", "sheet", lambda s, o: reverse("hr-contrats-new") + f"?person={o.pk}",
                          priv="HRPAYROLL.personnel_employe.create",
                          visible=lambda o, u: o.status == "ACTIVE" and not o.contracts.exclude(status="STOPPED").exists())]

    def label(self, o):
        return o.full_name

    def before_save(self, request, obj, form, is_new):
        st = S.settings_for(request.company)
        obj.matricule = (obj.matricule or "").strip().upper()
        if not obj.matricule:
            if st.matricule_mode == "MANUAL":
                raise BusinessError("MATRICULE_REQUIRED", field="matricule")
            obj.matricule = S.next_matricule(request.company)
        self.check_code(request, obj, "matricule")

    def after_save(self, request, obj, form, is_new):
        pass

    def can_delete(self, o):
        from apps.payroll.models import Payslip
        if o.contracts.exists() or Payslip.objects.filter(person=o).exists():
            return False, "Personne sous contrat ou payée : utilisez Désactiver"
        return True, ""

    def saved_toast(self, o, is_new):
        return f"Créé · {o.full_name} · {o.matricule}" if is_new else "Enregistré"


class ContractScreen(HrScreen):
    id, menu, title, base, function = "hr-contrats", "hr-rh", "Personnel employé", "rh/personnel-employe", "personnel_employe"
    model, form_class = M.Contract, F.ContractForm
    form_template = "hr/contract_form.html"
    status_field = "status"
    status_styles = {"ACTIVE": "solid", "SUSPENDED": "dash", "STOPPED": "mute"}
    search_fields = ["person__matricule", "person__last_name", "person__first_name", "position__label"]
    new_label = "Nouveau contrat"
    has_calc = True
    steps = [("Présentation", ["person", "contract_type", "grade", "hired_on", "start_date", "trial_end_date", "end_date",
                               "is_retired", "leave_days_per_month", "leave_allowance_pct"]),
             ("Classement", ["branch", "department", "position", "schedule"]),
             ("Rémunération", ["pay_kind", "category", "base_salary", "monthly_hours", "pay_mode", "bank", "cash"]),
             ("Avantages", ["extra_deductions"])]
    columns = [Col("type", "Type", "chip", value=lambda o: o.contract_type.code),
               Col("matricule", "Matricule", "code", value=lambda o: o.person.matricule, sort="person__matricule"),
               Col("name", "Nom et prénom", "user", value=lambda o: o.person.full_name, sub=lambda o: o.position.label,
                   sort="person__last_name"),
               Col("start_date", "Début", "date", sort="start_date"), Col("end_date", "Fin", "date"),
               Col("branch", "Agence", value=lambda o: o.branch.code),
               Col("base_salary", "Salaire de base", "money", sort="base_salary"), Col("status", "Statut", "status")]
    transitions = [
        Transition("suspend", "Suspendre le contrat", "pause", ["ACTIVE"], lambda o, n, r: S.suspend_contract(o, n, r.user),
                   ".suspend", ask="Motif de la suspension", bulk=False),
        Transition("resume", "Lever la suspension", "play", ["SUSPENDED"], lambda o, n, r: S.resume_contract(o, r.user), ".suspend"),
        Transition("reopen", "Invalider l'arrêt", "undo", ["STOPPED"], lambda o, n, r: S.reopen_contract(o, r.user), ".stop",
                   confirm="Le contrat repasse « En cours »."),
    ]
    row_actions = [
        Action("dossier", "Ouvrir le dossier", "user", "link", lambda s, o: reverse("hr:dossier", args=[o.person_id])),
        Action("stop", "Arrêter le contrat", "x", "sheet", lambda s, o: reverse("hr-contrats-stop", args=[o.pk]), priv=".stop",
               visible=lambda o, u: o.status in ("ACTIVE", "SUSPENDED")),
        Action("settlement", "Solde de tout compte", "cash", "sheet", lambda s, o: reverse("hr-contrats-settlement", args=[o.pk]),
               visible=lambda o, u: o.status == "STOPPED"),
        Action("move", "Promotion / reclassement", "up", "sheet", lambda s, o: reverse("hr-promotions-new") + f"?contract={o.pk}",
               priv="HRPAYROLL.promotions.create", visible=lambda o, u: o.status == "ACTIVE"),
        Action("transfer", "Mutation / affectation", "swap", "sheet", lambda s, o: reverse("hr-transferts-new") + f"?contract={o.pk}",
               priv="HRPAYROLL.transferts.create", visible=lambda o, u: o.status == "ACTIVE"),
    ]

    def get_queryset(self, request):
        return scope(M.Contract.objects.filter(company=request.company), request).select_related(
            "person", "contract_type", "position", "branch", "category")

    def label(self, o):
        return f"{o.person.full_name} · {o.contract_type.code}"

    def new_initial(self, request):
        st = S.settings_for(request.company)
        d = {"person": request.GET.get("person"), "hired_on": timezone.localdate(), "start_date": timezone.localdate(),
             "leave_days_per_month": st.leave_days_per_month, "leave_allowance_pct": st.leave_allowance_pct,
             "pay_kind": "MONTHLY", "monthly_hours": Decimal("173.33"), "pay_mode": "TRANSFER",
             "contract_type": M.ContractType.objects.filter(company=request.company, code="CDI").values_list("pk", flat=True).first(),
             "schedule": M.WorkSchedule.objects.filter(company=request.company, code="DEFAUT").values_list("pk", flat=True).first()}
        return d

    def before_save(self, request, obj, form, is_new):
        st = S.settings_for(request.company)
        if obj.position_id and not obj.category_id and obj.position.category_id:
            obj.category = obj.position.category
        if obj.position_id and not obj.schedule_id and obj.position.schedule_id:
            obj.schedule = obj.position.schedule
        if st.auto_base_salary and obj.category_id and not obj.base_salary:
            obj.base_salary = obj.category.min_salary
        if obj.contract_type.kind == "TEMPORARY" and not obj.end_date and obj.contract_type.months:
            from apps.payroll.services import add_months
            y, m = (int(x) for x in add_months(f"{obj.start_date:%Y-%m}", obj.contract_type.months).split("-"))
            import calendar
            obj.end_date = date(y, m, min(obj.start_date.day, calendar.monthrange(y, m)[1])) - timedelta(days=1)
        self._warnings = S.check_contract(obj)

    def after_save(self, request, obj, form, is_new):
        keep = set()
        for allowance, amount in form.parsed_lines:
            ca, _ = M.ContractAllowance.objects.update_or_create(contract=obj, allowance=allowance, defaults={"amount": amount})
            keep.add(ca.pk)
        obj.allowances.exclude(pk__in=keep).delete()

    def saved_toast(self, o, is_new):
        w = getattr(self, "_warnings", [])
        base = f"Contrat enregistré · {o.person.full_name}"
        return base + (" · ⚠ " + " ; ".join(w) if w else "")

    def can_delete(self, o):
        from apps.payroll.models import Payslip
        if Payslip.objects.filter(contract=o).exists():
            return False, "Contrat déjà payé : arrêtez-le"
        return (True, "") if o.status != "STOPPED" else (False, "Contrat arrêté (historique)")

    def calc(self, request, form, obj):
        d = form.cleaned_data if hasattr(form, "cleaned_data") else {}
        base = int(d.get("base_salary") or 0)
        lines = getattr(form, "parsed_lines", [])
        gross = base + sum(a for _al, a in lines)
        cat = d.get("category") or (d.get("position").category if d.get("position") and d.get("position").category_id else None)
        rows = [("Brut mensuel estimé", gross, "ok"), ("Minimum catégoriel", cat.min_salary if cat else 0, "")]
        if cat:
            ok = base >= cat.min_salary
            rows.append(("Conformité grille", "Conforme" if ok else "Inférieur au minimum", "" if ok else "warn"))
        return rows

    def extra_urls(self):
        v = login_required
        return [path(f"{self.base}/<uuid:pk>/arret/", v(self.stop_view), name=f"{self.id}-stop"),
                path(f"{self.base}/<uuid:pk>/solde/", v(self.settlement_view), name=f"{self.id}-settlement")]

    def stop_view(self, request, pk):
        self.need(request, ".stop")
        o = self.get_object(request, pk)
        if request.method == "POST":
            try:
                d = date.fromisoformat(request.POST.get("stopped_on") or "")
            except ValueError:
                return fail(request, "Date d'arrêt invalide")
            try:
                S.stop_contract(o, request.POST.get("stop_reason"), d, request.user)
            except BusinessError as e:
                return fail(request, e.message)
            return done(request, reverse("hr-contrats-list") + f"?open={reverse('hr-contrats-settlement', args=[o.pk])}",
                        f"Contrat arrêté · {o.person.full_name}", "x")
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/stop.html", {"o": o, "reasons": M.STOP_REASONS, "today": timezone.localdate()})

    def settlement_view(self, request, pk):
        o = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/settlement.html", {"c": o, "fs": S.final_settlement(o), "company": request.company})


class ExternalScreen(HrScreen):
    id, menu, title, base, function = "hr-exterieurs", "hr-rh", "Personnel extérieur", "rh/personnel-exterieur", "exterieurs"
    model, form_class = M.ExternalStaff, F.ExternalForm
    status_field = "status"
    status_styles = {"PENDING": "out", "ACTIVE": "solid", "ENDED": "mute"}
    search_fields = ["matricule", "display_name", "qualification"]
    steps = [("Contrat", ["display_name", "status", "start_date", "end_date", "pay_kind", "amount", "pay_mode", "bank", "cash"]),
             ("Mission", ["kind", "qualification", "branch", "partner", "phone", "email", "address", "tasks"])]
    columns = [Col("matricule", "Matricule", "code", sort="matricule"), Col("display_name", "Nom", sort="display_name"),
               Col("start_date", "Début", "date", sort="start_date"), Col("end_date", "Fin", "date"), Col("kind", "Type", "chip"),
               Col("amount", "Montant", "money"), Col("status", "Statut", "status")]
    transitions = [Transition("start", "Démarrer", "play", ["PENDING"], lambda o, n, r: _st(o, "ACTIVE", "Démarré"), ".workflow"),
                   Transition("end", "Terminer", "check", ["ACTIVE"], lambda o, n, r: _st(o, "ENDED", "Terminé"), ".workflow",
                              confirm="La prestation sera clôturée."),
                   Transition("reset", "Invalider", "undo", ["ACTIVE", "ENDED"], lambda o, n, r: _st(o, "PENDING", "Invalidé"),
                              ".workflow")]
    prefix = "EXT"

    def label(self, o):
        return str(o)

    def new_initial(self, request):
        return {"status": "PENDING", "pay_kind": "PERIODIC", "pay_mode": "TRANSFER", "start_date": timezone.localdate()}

    def before_save(self, request, obj, form, is_new):
        if not obj.matricule:
            obj.matricule = S.next_code(request.company, self.prefix, self.prefix)

    def can_delete(self, o):
        return (True, "") if o.status == "PENDING" else (False, "Seule une fiche « En attente » se supprime")


def _st(o, status, label):
    o.status = status
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit(o._meta.model_name == "internship" and "stagiaires" or "exterieurs", "edit", obj=o, label=label)


class InternshipScreen(ExternalScreen):
    id, menu, title, base, function = "hr-stagiaires", "hr-rh", "Stagiaires", "rh/stagiaires", "stagiaires"
    model, form_class = M.Internship, F.InternshipForm
    search_fields = ["matricule", "full_name", "school", "topic"]
    steps = [("Convention", ["full_name", "status", "start_date", "end_date", "pay_kind", "amount", "pay_mode", "bank", "cash"]),
             ("Académique", ["school", "diploma", "study_field", "specialty", "level", "topic", "branch", "supervisor", "comments"])]
    columns = [Col("matricule", "Matricule", "code", sort="matricule"), Col("full_name", "Nom et prénom", sort="full_name"),
               Col("start_date", "Début", "date", sort="start_date"), Col("end_date", "Fin", "date"), Col("school", "École"),
               Col("diploma", "Diplôme", "chip"), Col("status", "Statut", "status")]
    transitions = [Transition("start", "Démarrer le stage", "play", ["PENDING"], lambda o, n, r: _st(o, "ACTIVE", "Stage démarré"),
                              ".workflow"),
                   Transition("end", "Terminer le stage", "check", ["ACTIVE"], lambda o, n, r: _st(o, "ENDED", "Stage terminé"),
                              ".workflow"),
                   Transition("reset", "Invalider", "undo", ["ACTIVE", "ENDED"], lambda o, n, r: _st(o, "PENDING", "Invalidé"),
                              ".workflow")]
    row_actions = [Action("cert", "Attestation de stage", "doc", "sheet", lambda s, o: reverse("hr-stagiaires-cert", args=[o.pk]),
                          priv=".print", disabled=lambda o: "" if o.status == "ENDED" else "disponible au statut « Terminé »")]
    prefix = "STG"

    def new_initial(self, request):
        return {"status": "PENDING", "pay_kind": "NONE", "pay_mode": "CASH", "start_date": timezone.localdate()}

    def before_save(self, request, obj, form, is_new):
        super().before_save(request, obj, form, is_new)
        st = S.settings_for(request.company)
        months = (obj.end_date.year - obj.start_date.year) * 12 + obj.end_date.month - obj.start_date.month
        self._warn = f" · ⚠ durée supérieure à {st.internship_max_months} mois" if months > st.internship_max_months else ""

    def saved_toast(self, o, is_new):
        return f"Enregistré · {o.full_name}" + getattr(self, "_warn", "")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/attestation/", login_required(self.cert_view), name=f"{self.id}-cert")]

    def cert_view(self, request, pk):
        self.need(request, ".print")
        o = self.get_object(request, pk)
        if o.status != "ENDED":
            return fail(request, BusinessError("CERT_ENDED_ONLY").message)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/certificate.html", {"o": o, "company": request.company, "today": timezone.localdate()})


# ═══ Événements RH ══════════════════════════════════════════════════════════
class EventScreen(HrScreen):
    """Événement rattaché à un contrat ; verrouillé quand sa période de paie est clôturée."""
    initial_status = None

    def get_queryset(self, request):
        return _contract_qs(request, self.model)

    def new_initial(self, request):
        c = self.get_object_contract(request)
        return {"contract": c.pk} if c else {}

    def locked_periods(self, o):
        return []

    def can_delete(self, o):
        if self.initial_status and o.status != self.initial_status:
            return False, "Seul un élément à l'état initial se supprime"
        if any(S.is_closed(o.company, k) for k in self.locked_periods(o)):
            return False, "Période de paie clôturée"
        return True, ""

    def row_editable(self, obj):
        return not any(S.is_closed(obj.company, k) for k in self.locked_periods(obj))

    def edit_view(self, request, pk):
        o = self.get_object(request, pk)
        if any(S.is_closed(o.company, k) for k in self.locked_periods(o)):
            return fail(request, "Période de paie clôturée : lecture seule", self.url("list"))
        return super().edit_view(request, pk)


class LeaveScreen(EventScreen):
    id, menu, title, base, function = "hr-conges", "hr-rh", "Congés", "rh/conges", "conges"
    model, form_class = M.LeaveRequest, F.LeaveForm
    status_field, initial_status = "status", "PENDING"
    status_styles = {"PENDING": "out", "APPROVED": "solid", "PAID": "solid", "REJECTED": "mute"}
    search_fields = ["contract__person__matricule", "contract__person__last_name", "contract__person__first_name"]
    has_calc = True
    columns = [Col("leave_type", "Type", "chip"), Col("mat", "Matricule", "code", value=MAT),
               Col("name", "Nom", "user", value=PERSON), Col("start_date", "Début", "date", sort="start_date"),
               Col("end_date", "Fin", "date"), Col("days", "Jours", "num"), Col("allowance", "Allocation", "money"),
               Col("status", "Statut", "status")]
    transitions = [Transition("approve", "Valider", "check", ["PENDING"], lambda o, n, r: S.approve_leave(o, r.user), ".validate",
                              primary=True),
                   Transition("reject", "Rejeter", "x", ["PENDING"], lambda o, n, r: S.reject_leave(o, n, r.user), ".reject",
                              ask="Motif du rejet", bulk=False),
                   Transition("reset", "Invalider", "undo", ["APPROVED", "REJECTED"], lambda o, n, r: S.reset_leave(o, r.user),
                              ".invalidate"),
                   Transition("pay", "Marquer l'allocation payée", "cash", ["APPROVED"], lambda o, n, r: S.pay_leave(o, r.user),
                              ".pay", confirm="Un paiement « Allocation congé » sera créé (ou la rubrique CONGE ajoutée au bulletin).")]

    def label(self, o):
        return f"{o.get_leave_type_display()} · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return S.periods_between(o.start_date, o.end_date) + ([o.pay_period] if o.pay_mode == "PAYROLL" else [])

    def new_initial(self, request):
        d = super().new_initial(request)
        from apps.payroll.services import current_key
        d.update(leave_type="ANNUAL", pay_mode="PAYROLL", pay_period=current_key())
        return d

    def before_save(self, request, obj, form, is_new):
        if not obj.days:
            obj.days = S.working_days(request.company, obj.start_date, obj.end_date)
        if obj.allowance in (None, 0) and obj.leave_type not in ("MATERNITY", "UNPAID", "SICK", "ACCIDENT"):
            obj.allowance = S.leave_allowance(obj.contract, obj.days)
        if obj.pay_mode != "PAYROLL":
            obj.pay_period = ""
        self._warnings = S.check_leave(obj)

    def saved_toast(self, o, is_new):
        w = getattr(self, "_warnings", [])
        return f"Congé enregistré · {o.days} j" + (" · ⚠ " + " ; ".join(w) if w else "")

    def calc(self, request, form, obj):
        d = form.cleaned_data
        c, s, e = d.get("contract"), d.get("start_date"), d.get("end_date")
        if not c:
            return [("Choisissez une personne", "", "")]
        bal = S.leave_balance(c, s or timezone.localdate(), exclude=obj)
        rows = [("Droit annuel", f"{bal['entitlement']:g} j", ""), ("Déjà pris", f"{bal['taken']:g} j", ""),
                ("Solde", f"{bal['balance']:g} j", "")]
        if s and e and e >= s:
            n = S.working_days(request.company, s, e)
            days = d.get("days") or n
            rows.append(("Jours ouvrables demandés", f"{n} j", "warn" if d.get("leave_type") == "ANNUAL" and days > bal["balance"] else ""))
            if d.get("leave_type") not in ("MATERNITY", "UNPAID", "SICK", "ACCIDENT"):
                rows.append(("Allocation estimée", S.leave_allowance(c, days), "ok"))
            else:
                rows.append(("Allocation", "prise en charge CNPS / sans solde", ""))
        return rows


class AbsenceScreen(EventScreen):
    id, menu, title, base, function = "hr-absences", "hr-rh", "Absences", "rh/absences", "absences"
    model, form_class = M.Absence, F.AbsenceForm
    status_field, initial_status = "status", "ENTERED"
    status_styles = {"ENTERED": "out", "VALIDATED": "solid"}
    search_fields = ["contract__person__matricule", "contract__person__last_name", "reason"]
    has_calc = True
    columns = [Col("start_date", "Début", "date", sort="start_date"), Col("end_date", "Fin", "date"),
               Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON), Col("reason", "Motif"),
               Col("justified", "Justifiée", "bool"), Col("paid", "Payée", "bool"), Col("days", "Jours", "num"),
               Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["ENTERED"], lambda o, n, r: _abs(o, "VALIDATED"), ".validate",
                              primary=True),
                   Transition("reset", "Invalider", "undo", ["VALIDATED"], lambda o, n, r: _abs(o, "ENTERED"), ".invalidate")]

    def label(self, o):
        return f"Absence · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return S.periods_between(o.start_date, o.end_date)

    def new_initial(self, request):
        d = super().new_initial(request)
        d.update(start_date=timezone.localdate(), end_date=timezone.localdate())
        return d

    def before_save(self, request, obj, form, is_new):
        S.check_absence(obj)

    def calc(self, request, form, obj):
        d = form.cleaned_data
        c = d.get("contract")
        if not c:
            return [("Choisissez une personne", "", "")]
        days = d.get("days") or 0
        rows = [("Salaire de base", c.base_salary, "")]
        rows.append(("Retenue au bulletin", 0 if d.get("paid") else S.absence_deduction(c, days), "" if d.get("paid") else "warn"))
        rows.append(("Impact congé", f"{days:g} j déduits du solde" if d.get("charged_to_leave") else "aucun", ""))
        perm = d.get("permission")
        if perm and days > perm.days:
            rows.append(("Permission", f"{perm.days} j autorisés", "warn"))
        return rows


def _abs(o, status):
    S.assert_open(o.company, *S.periods_between(o.start_date, o.end_date))
    o.status = status
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit("absences", "validate" if status == "VALIDATED" else "invalidate", obj=o,
              label="Absence validée" if status == "VALIDATED" else "Absence invalidée")


class SuspensionScreen(EventScreen):
    id, menu, title, base, function = "hr-suspensions", "hr-rh", "Suspensions", "rh/suspensions", "suspensions"
    model, form_class = M.Suspension, F.SuspensionForm
    status_field, initial_status = "status", None
    status_styles = {"ACTIVE": "solid", "LIFTED": "mute"}
    search_fields = ["contract__person__matricule", "contract__person__last_name", "reason"]
    columns = [Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON),
               Col("suspension_date", "Date", "date", sort="suspension_date"),
               Col("pay_period", "Mois de paie", value=lambda o: S.period_label(o.pay_period)), Col("days", "Nb jours", "num"),
               Col("reason", "Motif"), Col("status", "Statut", "status")]
    transitions = [Transition("lift", "Lever la suspension", "check", ["ACTIVE"], lambda o, n, r: _susp(o, "LIFTED"), ".lift"),
                   Transition("reset", "Invalider", "undo", ["LIFTED"], lambda o, n, r: _susp(o, "ACTIVE"), ".lift")]

    def label(self, o):
        return f"Mise à pied · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return [o.pay_period]

    def new_initial(self, request):
        from apps.payroll.services import current_key
        d = super().new_initial(request)
        d.update(suspension_date=timezone.localdate(), pay_period=current_key(), days=1)
        return d

    def before_save(self, request, obj, form, is_new):
        S.assert_open(request.company, obj.pay_period)
        mx = S.settings_for(request.company).disciplinary_max_days
        self._warn = f" · ⚠ au-delà de {mx} jours (Code du travail)" if obj.days > mx else ""

    def saved_toast(self, o, is_new):
        return f"Mise à pied enregistrée · retenue de {S.money(S.absence_deduction(o.contract, o.days))} XAF" + getattr(self, "_warn", "")


def _susp(o, status):
    S.assert_open(o.company, o.pay_period)
    o.status = status
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit("suspensions", "edit", obj=o, label="Mise à pied levée" if status == "LIFTED" else "Mise à pied rétablie")


class HolidayScreen(HrScreen):
    id, menu, title, base, function = "hr-joursnonouvrables", "hr-rh", "Jours non-ouvrables", "rh/jours-non-ouvrables", "jours_non_ouvrables"
    model, form_class = M.Holiday, F.HolidayForm
    search_fields = ["reason"]
    columns = [Col("start_date", "Date début", "date", sort="start_date"), Col("end_date", "Date fin", "date"),
               Col("reason", "Motif"), Col("days", "Jours", "num"), Col("is_legal", "Fête légale", "bool")]

    def label(self, o):
        return o.reason

    def get_queryset(self, request):
        qs = M.Holiday.objects.filter(company=request.company)
        return qs.order_by("-start_date") if not request.GET.get("sort") else qs

    def before_save(self, request, obj, form, is_new):
        if obj.end_date < obj.start_date:
            raise BusinessError("DATE_ORDER", field="end_date")


class CareerMoveScreen(EventScreen):
    id, menu, title, base, function = "hr-promotions", "hr-rh", "Promotions", "rh/promotions", "promotions"
    model, form_class = M.CareerMove, F.CareerMoveForm
    status_field, initial_status = "status", "PENDING"
    status_styles = {"PENDING": "out", "APPLIED": "solid", "CANCELLED": "mute"}
    search_fields = ["contract__person__matricule", "contract__person__last_name", "position__label"]
    has_calc = True
    columns = [Col("kind", "Type", "chip"), Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON),
               Col("effective_date", "Date d'effet", "date", sort="effective_date"),
               Col("position", "Nouveau poste", value=lambda o: o.position.label),
               Col("category", "Catégorie", value=lambda o: o.category.code if o.category_id else "—"),
               Col("base_salary", "Salaire", "money"), Col("status", "Statut", "status")]
    transitions = [Transition("apply", "Valider et appliquer", "check", ["PENDING"], lambda o, n, r: S.apply_move(o, r.user),
                              ".apply", primary=True, confirm="Le contrat sera mis à jour (poste, grade, catégorie, salaire)."),
                   Transition("reset", "Invalider", "undo", ["APPLIED"], lambda o, n, r: S.reset_move(o, r.user), ".invalidate"),
                   Transition("cancel", "Annuler", "x", ["PENDING"], lambda o, n, r: _cancel(o, "promotions"), ".cancel")]

    def label(self, o):
        return f"{o.get_kind_display()} · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return [M.period_key(o.effective_date)]

    def new_initial(self, request):
        c = self.get_object_contract(request)
        d = {"effective_date": timezone.localdate(), "kind": "PROMOTION"}
        if c:  # pré-rempli avec la situation actuelle du contrat
            d.update(contract=c.pk, position=c.position_id, grade=c.grade_id, category=c.category_id, base_salary=c.base_salary,
                     pay_kind=c.pay_kind, monthly_hours=c.monthly_hours, schedule=c.schedule_id)
        return d

    def before_save(self, request, obj, form, is_new):
        self._warnings = S.check_move(obj)

    def saved_toast(self, o, is_new):
        w = getattr(self, "_warnings", [])
        return "Enregistré" + (" · ⚠ " + " ; ".join(w) if w else "")

    def calc(self, request, form, obj):
        d = form.cleaned_data
        c = d.get("contract")
        if not c:
            return [("Choisissez une personne", "", "")]
        new = int(d.get("base_salary") or 0)
        diff = new - c.base_salary
        pct = f"{diff * 100 / c.base_salary:+.1f} %".replace(".", ",") if c.base_salary else ""
        return [("Poste actuel", c.position.label, ""), ("Salaire actuel", c.base_salary, ""),
                ("Nouveau salaire", new, "ok"), ("Écart", f"{S.money(diff) if diff >= 0 else '−' + S.money(-diff)} XAF ({pct})", "")]


def _cancel(o, fn):
    o.status = "CANCELLED"
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit(fn, "cancel", obj=o, label="Annulé")


class TransferScreen(EventScreen):
    id, menu, title, base, function = "hr-transferts", "hr-rh", "Transferts", "rh/transferts", "transferts"
    model, form_class = M.Transfer, F.TransferForm
    status_field, initial_status = "status", "PENDING"
    status_styles = {"PENDING": "out", "APPLIED": "solid", "CANCELLED": "mute"}
    search_fields = ["contract__person__matricule", "contract__person__last_name"]
    columns = [Col("kind", "Type", "chip"), Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON),
               Col("transfer_date", "Date", "date", sort="transfer_date"), Col("branch", "Agence d'arrivée", value=lambda o: o.branch.name),
               Col("department", "Département", value=lambda o: o.department.name), Col("status", "Statut", "status")]
    transitions = [Transition("apply", "Valider et appliquer", "check", ["PENDING"], lambda o, n, r: S.apply_transfer(o, r.user),
                              ".apply", primary=True, confirm="L'agence et le département du contrat seront mis à jour."),
                   Transition("reset", "Invalider", "undo", ["APPLIED"], lambda o, n, r: S.reset_transfer(o, r.user), ".invalidate"),
                   Transition("cancel", "Annuler", "x", ["PENDING"], lambda o, n, r: _cancel(o, "transferts"), ".cancel")]

    def label(self, o):
        return f"{o.get_kind_display()} · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return [M.period_key(o.transfer_date)]

    def before_save(self, request, obj, form, is_new):
        S.assert_open(obj.company, *self.locked_periods(obj))

    def new_initial(self, request):
        d = super().new_initial(request)
        d.update(transfer_date=timezone.localdate(), kind="MUTATION")
        return d


class MissionScreen(EventScreen):
    id, menu, title, base, function = "hr-missions", "hr-rh", "Missions", "rh/missions", "missions"
    model, form_class = M.Mission, F.MissionForm
    status_field, initial_status = "status", "DRAFT"
    status_styles = {"DRAFT": "out", "VALIDATED": "solid", "PAID": "solid", "CANCELLED": "mute"}
    search_fields = ["order_no", "contract__person__matricule", "contract__person__last_name", "place"]
    columns = [Col("order_no", "N° d'ordre", "code", sort="order_no"), Col("mat", "Matricule", "code", value=MAT),
               Col("name", "Nom", "user", value=PERSON), Col("start_date", "Début", "date", sort="start_date"),
               Col("end_date", "Fin", "date"), Col("place", "Lieu"), Col("fees", "Frais", "money"), Col("status", "Statut", "status")]
    transitions = [Transition("validate", "Valider", "check", ["DRAFT"], lambda o, n, r: _mission(o, "VALIDATED"), ".validate",
                              primary=True),
                   Transition("reset", "Invalider", "undo", ["VALIDATED"], lambda o, n, r: _mission(o, "DRAFT"), ".validate"),
                   Transition("pay", "Payer les frais", "cash", ["VALIDATED"], lambda o, n, r: S.pay_mission(o, r.user), ".pay",
                              confirm="Un paiement « Frais de mission » sera généré (ou la rubrique MISSION ajoutée au bulletin)."),
                   Transition("cancel", "Annuler", "x", ["DRAFT"], lambda o, n, r: _cancel(o, "missions"), ".cancel")]
    row_actions = [Action("order", "Imprimer l'ordre de mission", "doc", "sheet",
                          lambda s, o: reverse("hr-missions-order", args=[o.pk]), priv=".print")]

    def label(self, o):
        return f"{o.order_no} · {o.contract.person.full_name}"

    def locked_periods(self, o):
        return S.periods_between(o.start_date, o.end_date) + ([o.pay_period] if o.pay_mode == "PAYROLL" else [])

    def new_initial(self, request):
        from apps.payroll.services import current_key
        d = super().new_initial(request)
        d.update(start_date=timezone.localdate(), end_date=timezone.localdate(), pay_mode="CASH", pay_period=current_key())
        return d

    def before_save(self, request, obj, form, is_new):
        if obj.pay_mode != "PAYROLL":
            obj.pay_period = ""
        S.check_mission(obj)
        if not obj.order_no:
            obj.order_no = S.next_code(request.company, "OM", "OM", yearly=True)
        self.check_code(request, obj, "order_no")

    def extra_urls(self):
        return [path(f"{self.base}/<uuid:pk>/ordre/", login_required(self.order_view), name=f"{self.id}-order")]

    def order_view(self, request, pk):
        o = self.get_object(request, pk)
        if not is_fetch(request):
            return self.sheet_or_list(request, request.path)
        return render(request, "hr/mission_order.html", {"m": o, "company": request.company, "today": timezone.localdate()})


def _mission(o, status):
    if status == "VALIDATED":
        S.check_mission(o)
    elif o.pay_mode == "PAYROLL":
        S.assert_open(o.company, o.pay_period)
    o.status = status
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit("missions", "validate", obj=o, label="Mission validée" if status == "VALIDATED" else "Mission invalidée")


class TrainingScreen(EventScreen):
    id, menu, title, base, function = "hr-formations", "hr-rh", "Formations", "rh/formations", "formations"
    model, form_class = M.Training, F.TrainingForm
    status_field, initial_status = "status", "PLANNED"
    status_styles = {"PLANNED": "out", "IN_PROGRESS": "dash", "DONE": "solid", "CANCELLED": "mute"}
    search_fields = ["title", "contract__person__matricule", "contract__person__last_name", "trainer"]
    columns = [Col("kind", "Type", "chip"), Col("mat", "Matricule", "code", value=MAT), Col("name", "Nom", "user", value=PERSON),
               Col("start_date", "Début", "date", sort="start_date"), Col("end_date", "Fin", "date"), Col("title", "Intitulé"),
               Col("fees", "Frais", "money"), Col("status", "Statut", "status")]
    transitions = [Transition("start", "Démarrer", "play", ["PLANNED"], lambda o, n, r: _training(o, "IN_PROGRESS"), ".workflow"),
                   Transition("finish", "Valider la fin", "check", ["IN_PROGRESS"], lambda o, n, r: S.finish_training(o, r.user),
                              ".workflow", primary=True, confirm="Les frais éventuels donneront un paiement « Frais de formation » en brouillon."),
                   Transition("reset", "Invalider", "undo", ["IN_PROGRESS", "DONE"], lambda o, n, r: _training(o, "PLANNED"),
                              ".workflow"),
                   Transition("cancel", "Annuler", "x", ["PLANNED"], lambda o, n, r: _cancel(o, "formations"), ".workflow")]

    def label(self, o):
        return f"{o.title} · {o.contract.person.full_name}"

    def new_initial(self, request):
        d = super().new_initial(request)
        d.update(kind="INTERNAL", start_date=timezone.localdate(), end_date=timezone.localdate())
        return d


def _training(o, status):
    o.status = status
    o.save(update_fields=["status", "updated_at", "version"])
    S.hr_emit("formations", "edit", obj=o, label={"IN_PROGRESS": "Formation démarrée", "PLANNED": "Formation invalidée"}[status])


SCREENS = [DepartmentScreen(), PositionScreen(), TreasuryScreen(), GradeScreen(), CategoryScreen(), PartnerScreen(),
           ContractTypeScreen(), ExpenseTypeScreen(), SalaryBaseScreen(), AllowanceScreen(), DeductionScreen(),
           PermissionScreen(), ScheduleScreen(), ScaleScreen(), RuleScreen(),
           PersonScreen(), ContractScreen(), ExternalScreen(), InternshipScreen(), LeaveScreen(), AbsenceScreen(),
           SuspensionScreen(), HolidayScreen(), CareerMoveScreen(), TransferScreen(), MissionScreen(), TrainingScreen()]
