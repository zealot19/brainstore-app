"""Espace personnel : Mon profil, Messagerie, Calendrier."""
import calendar as cal
from datetime import date, datetime, timedelta

from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from apps.core.errors import BusinessError
from apps.core.models import LANGUAGES, TIMEZONES
from apps.espace.forms import TaskForm
from apps.espace.models import Contact, Task
from apps.espace.services import complete, reopen, visible_contacts
from apps.iam.models import User
from apps.iam.decorators import require_module
from apps.iam.services.role_templates import installed_modules
from apps.ui.registry import module_installed
from apps.iam.services.sessions import active_sessions, current, end_user_sessions
from apps.messagerie.models import InternalMessage, InternalRecipient, MailAccount, MailMessage
from apps.messagerie.services import sending
from apps.plateforme.models import InstalledModule
from apps.ui.crud import done, fail, is_fetch, uid


def _unread(user):
    mails = MailMessage.objects.filter(account__user=user, folder="INBOX", seen=False).count()
    internal = InternalRecipient.objects.filter(user=user, read_at__isnull=True, deleted_at__isnull=True,
                                                message__is_draft=False).count()
    return mails + internal


# ─── Mon profil ─────────────────────────────────────────────────────────────
@login_required
def profile(request):
    u = request.user
    if request.method == "POST":
        what = request.POST.get("what")
        if what == "prefs":
            language = request.POST.get("language", u.language)
            module = request.POST.get("preferred_module", "")
            tz = request.POST.get("timezone", "")
            if (language not in dict(LANGUAGES) or (tz and tz not in dict(TIMEZONES))
                    or (module and not module_installed(u, module))):
                return fail(request, "Préférences invalides", reverse("espace:profile"), status=422)
            u.language, u.preferred_module, u.timezone = language, module, tz
            u.save(update_fields=["language", "preferred_module", "timezone"])
            return done(request, reverse("espace:profile"), "Préférences enregistrées")
        if what == "signature":
            u.email_signature = request.POST.get("signature", "")
            u.save(update_fields=["email_signature"])
            return done(request, reverse("espace:profile"), "Signature enregistrée")
        if what == "kill":
            n = end_user_sessions(u, "KILLED_BY_USER", keep=current(request))
            return done(request, reverse("espace:profile"), f"{n} autre(s) session(s) fermée(s)", "lock")
    s = u.company.settings
    sig = u.email_signature or f"Cordialement,\n{u.full_name}\n{u.job_title} — {s.legal_name}\n{s.phone}"
    tasks = Task.objects.filter(user=u, is_template=False)
    me = current(request)
    sessions = list(active_sessions(u))
    return render(request, "espace/profile.html", {
        "u": u, "unread": _unread(u), "messages_total": MailMessage.objects.filter(account__user=u).count() +
        InternalRecipient.objects.filter(user=u, deleted_at__isnull=True).count(),
        "todo": tasks.filter(status=Task.TODO).count(), "tasks_total": tasks.count(),
        "contacts": visible_contacts(u).count(), "signature": sig, "sessions": sessions, "me": me,
        "languages": LANGUAGES, "timezones": TIMEZONES,
        "modules": InstalledModule.objects.filter(company=u.company, code__in=installed_modules(u.company))})


# ─── Messagerie ─────────────────────────────────────────────────────────────
FOLDERS = [("INBOX", "Réception", "inbox"), ("SENT", "Envoyés", "send"), ("INTERNAL", "Messages internes", "users"),
           ("DRAFTS", "Brouillons", "edit")]


def _items(user, folder, q=""):
    out = []
    if folder in ("INBOX", "SENT", "DRAFTS"):
        qs = MailMessage.objects.filter(account__user=user, folder=folder)
        if q:
            qs = qs.filter(Q(subject__icontains=q) | Q(from_addr__icontains=q) | Q(to_addrs__icontains=q) | Q(body__icontains=q))
        for m in qs[:200]:
            out.append({"id": f"m{m.pk}", "who": m.to_addrs if folder != "INBOX" else m.from_addr, "subject": m.subject,
                        "at": m.sent_at, "unread": not m.seen, "clip": m.has_attachments, "snippet": m.snippet})
    if folder in ("INTERNAL", "DRAFTS"):
        recv = InternalRecipient.objects.filter(user=user, deleted_at__isnull=True, message__is_draft=False) \
            .select_related("message", "message__sender") if folder == "INTERNAL" else InternalRecipient.objects.none()
        for r in recv:
            m = r.message
            if q and q.lower() not in (m.subject + m.body).lower():
                continue
            out.append({"id": f"i{m.pk}", "who": m.sender.username, "subject": m.subject, "at": m.sent_at,
                        "unread": r.read_at is None, "clip": m.attachments.exists(), "snippet": m.body[:80]})
        sent = InternalMessage.objects.filter(sender=user, is_draft=(folder == "DRAFTS")).prefetch_related("recipients__user")
        for m in sent:
            if q and q.lower() not in (m.subject + m.body).lower():
                continue
            to = ", ".join(r.user.username for r in m.recipients.all()) or "—"
            out.append({"id": f"i{m.pk}", "who": ("À : " if folder == "INTERNAL" else "") + to, "subject": m.subject,
                        "at": m.sent_at, "unread": False, "clip": False, "snippet": m.body[:80]})
    out.sort(key=lambda x: x["at"], reverse=True)
    return out


def _message(user, mid):
    if not mid:
        return None
    kind, pk = mid[0], uid(mid[1:])
    if pk is None or kind not in ("m", "i"):
        return None
    if kind == "m":
        m = MailMessage.objects.filter(pk=pk, account__user=user).first()
        if m is None:
            return None
        if not m.seen:
            m.seen = True
            m.save(update_fields=["seen"])
        return {"id": mid, "internal": False, "subject": m.subject, "from": m.from_addr, "to": m.to_addrs,
                "cc": m.cc_addrs, "bcc": m.bcc_addrs, "at": m.sent_at, "body": m.body or m.snippet,
                "draft": m.folder == "DRAFTS", "account": str(m.account_id),
                "attachments": [{"name": a.file_name, "url": ""} for a in m.attachments.all()]}
    m = InternalMessage.objects.filter(pk=pk).filter(
        Q(sender=user) | Q(recipients__user=user, is_draft=False, recipients__deleted_at__isnull=True)).distinct().first()
    if m is None:
        return None
    InternalRecipient.objects.filter(message=m, user=user, read_at__isnull=True).update(read_at=timezone.now())
    rec = list(m.recipients.select_related("user"))
    return {"id": mid, "internal": True, "subject": m.subject, "from": m.sender.username,
            "to": ", ".join(r.user.username for r in rec if r.kind == "TO"),
            "cc": ", ".join(r.user.username for r in rec if r.kind == "CC"), "at": m.sent_at, "body": m.body,
            "attachments": [{"name": a.file_name, "url": reverse("espace:internal_attachment", args=[a.pk])}
                            for a in m.attachments.all()], "draft": m.is_draft}


@login_required
def mailbox(request):
    u = request.user
    folder = request.GET.get("folder", "INBOX")
    if folder not in dict((f[0], 1) for f in FOLDERS):
        folder = "INBOX"
    q = request.GET.get("q", "").strip()
    items = _items(u, folder, q)
    compose = request.GET.get("compose")
    mid = request.GET.get("m") or ("" if compose else (items[0]["id"] if items else ""))
    msg = None if compose else _message(u, mid)
    pre = {}
    draft = _message(u, request.GET.get("draft", "")) if compose and request.GET.get("draft") else None
    if draft is not None and draft.get("draft"):
        pre = {"to": draft["to"], "cc": draft["cc"], "bcc": draft.get("bcc", ""), "subject": draft["subject"],
               "body": draft["body"], "internal": draft["internal"], "draft_id": draft["id"],
               "account": draft.get("account", "")}
    elif compose:
        pre = {"to": request.GET.get("to", ""), "cc": request.GET.get("cc", ""), "subject": request.GET.get("subject", ""),
               "body": request.GET.get("body", ""), "internal": request.GET.get("internal") == "1"}
        if not pre["body"]:
            pre["body"] = "\n\n" + (u.email_signature or f"Cordialement,\n{u.full_name}")
    counts = {"INBOX": MailMessage.objects.filter(account__user=u, folder="INBOX", seen=False).count(),
              "INTERNAL": InternalRecipient.objects.filter(user=u, read_at__isnull=True, deleted_at__isnull=True,
                                                           message__is_draft=False).count()}
    folders = [{"code": c, "label": l, "icon": i, "n": counts.get(c, 0), "on": c == folder} for c, l, i in FOLDERS]
    accounts = MailAccount.objects.filter(user=u, is_active=True)
    suggestions = [(c.best_email, str(c)) for c in visible_contacts(u) if c.best_email] + \
        [(x.username, x.full_name) for x in User.objects.filter(company=u.company)]
    return render(request, "espace/mailbox.html", {"folders": folders, "folder": folder, "items": items, "msg": msg,
                                                   "mid": mid, "compose": compose, "pre": pre, "accounts": accounts,
                                                   "suggestions": suggestions, "q": q})


@login_required
@require_POST
def mail_send(request):
    u = request.user
    p = request.POST
    internal = p.get("internal") == "on"
    draft = p.get("draft") == "1"
    back = reverse("espace:mailbox")
    try:
        if internal:
            sending.send_internal(u, p.get("to", ""), p.get("cc", ""), p.get("subject", ""), p.get("body", ""), draft=draft,
                                  files=request.FILES.getlist("files"), keep=_draft_attachments(u, p.get("draft_id", "")))
            folder = "DRAFTS" if draft else "INTERNAL"
            text = "Brouillon enregistré" if draft else "Message interne envoyé"
        else:
            acc = MailAccount.objects.filter(pk=uid(p.get("account")), user=u, is_active=True).select_related("server").first()
            if acc is None:
                return fail(request, "Aucun compte e-mail actif : demandez à l'administrateur d'en relier un, "
                                     "ou cochez « Message interne ».", back)
            if draft:
                sending.save_mail_draft(acc, p.get("to", ""), p.get("cc", ""), p.get("subject", ""), p.get("body", ""))
                folder, text = "DRAFTS", "Brouillon enregistré"
            else:
                sending.send_mail(acc, p.get("to", ""), p.get("cc", ""), p.get("bcc", ""), p.get("subject", ""),
                                  p.get("body", ""), request.FILES.getlist("files"))
                folder, text = "SENT", f"E-mail envoyé à {p.get('to')}"
    except BusinessError as e:
        return fail(request, e.message, back)
    _drop_draft(u, p.get("draft_id", ""))
    return done(request, f"{back}?folder={folder}", text, "edit" if draft else "send")


def _draft_attachments(user, mid):
    """Attachments of the user's own internal draft that is being re-saved or sent."""
    if not (mid or "").startswith("i"):
        return []
    draft = InternalMessage.objects.filter(pk=uid(mid[1:]), sender=user, is_draft=True).first()
    return list(draft.attachments.all()) if draft else []


@login_required
def internal_attachment(request, pk):
    """Only the sender and the (non-deleted) recipients of an internal message may open its files (QA DEF-24)."""
    from django.http import FileResponse, Http404
    from apps.core.models import Attachment
    a = Attachment.objects.filter(pk=pk, company=request.company,
                                  object_type=InternalMessage._meta.label_lower).first()
    if a is None:
        raise Http404
    allowed = InternalMessage.objects.filter(pk=a.object_id, company=request.company).filter(
        Q(sender=request.user) | Q(recipients__user=request.user, is_draft=False, recipients__deleted_at__isnull=True)
    ).exists()
    if not allowed:
        raise Http404
    return FileResponse(a.file.open("rb"), as_attachment=True, filename=a.file_name)


def _drop_draft(user, mid):
    """Le brouillon repris est supprimé une fois envoyé ou ré-enregistré."""
    if not mid:
        return
    if mid.startswith("m"):
        MailMessage.objects.filter(pk=uid(mid[1:]), account__user=user, folder="DRAFTS").delete()
    elif mid.startswith("i"):
        InternalMessage.objects.filter(pk=uid(mid[1:]), sender=user, is_draft=True).delete()


@login_required
@require_POST
def mail_delete(request, mid):
    u = request.user
    if mid.startswith("m"):
        MailMessage.objects.filter(pk=uid(mid[1:]), account__user=u).delete()
    else:
        m = InternalMessage.objects.filter(pk=uid(mid[1:])).first()
        if m is not None:
            if m.sender_id == u.pk:
                if m.is_draft:
                    m.delete()
                else:
                    InternalRecipient.objects.filter(message=m, user=u).update(deleted_at=timezone.now())
            else:
                InternalRecipient.objects.filter(message=m, user=u).update(deleted_at=timezone.now())
    return done(request, request.META.get("HTTP_REFERER") or reverse("espace:mailbox"), "Message supprimé", "trash")


@login_required
@require_POST
def mail_sync(request):
    from apps.messagerie.services.servers import sync_account
    n, errs = 0, []
    for acc in MailAccount.objects.filter(user=request.user, is_active=True).select_related("server"):
        try:
            n += sync_account(acc)
        except Exception as e:
            from apps.messagerie.services.servers import _describe
            errs.append(f"{acc.email} : {_describe(e)}")
    if errs:
        return fail(request, "Relève impossible · " + errs[0], reverse("espace:mailbox"))
    return done(request, reverse("espace:mailbox"), f"{n} nouveau(x) message(s)", "inbox")


# ─── Calendrier ─────────────────────────────────────────────────────────────
PRIORITIES = Task.PRIORITIES


@login_required
def calendar(request):
    u = request.user
    today = timezone.localdate()
    try:
        day = date.fromisoformat(request.GET.get("day", "")) if request.GET.get("day") else today
    except ValueError:
        day = today
    try:
        y, m = int(request.GET.get("y", day.year)), int(request.GET.get("m", day.month))
    except (ValueError, TypeError):
        y, m = today.year, today.month
    # The grid and navigation need dates on both sides of the selected month.
    if not (2 <= y <= 9998 and 1 <= m <= 12):
        y, m = today.year, today.month
    first = date(y, m, 1)
    start = first - timedelta(days=first.weekday())
    cells = [start + timedelta(days=i) for i in range(42)]
    tasks = Task.objects.filter(user=u, is_template=False, due_date__gte=cells[0], due_date__lte=cells[-1])
    by = {}
    for t in tasks:
        by.setdefault(t.due_date, []).append(t)
    grid = [{"d": c, "out": c.month != m, "today": c == today, "sel": c == day, "tasks": by.get(c, [])[:2],
             "more": max(0, len(by.get(c, [])) - 2)} for c in cells]
    prev = (date(y, m, 1) - timedelta(days=1))
    nxt = (date(y, m, cal.monthrange(y, m)[1]) + timedelta(days=1))
    return render(request, "espace/calendar.html", {
        "grid": grid, "y": y, "m": m, "day": day, "prev": prev, "next": nxt, "today": today,
        "day_tasks": Task.objects.filter(user=u, due_date=day, is_template=False).order_by("due_time"),
        "pending": Task.objects.filter(user=u, status=Task.TODO, is_template=False).order_by("due_date")[:12],
        "templates": Task.objects.filter(user=u, is_template=True)})


@login_required
def task_new(request):
    u = request.user
    form = TaskForm(request.POST or None, user=u, initial={"due_date": request.GET.get("day") or timezone.localdate(),
                                                           "due_time": "09:00", "priority": 3})
    if request.method == "POST" and form.is_valid():
        t = form.save(commit=False)
        t.company, t.user = u.company, u
        tpl = form.cleaned_data.get("template")
        if tpl and not t.description:
            t.description = tpl.description
        t.save()
        return done(request, reverse("espace:calendar") + f"?day={t.due_date}", "Tâche créée")
    if not is_fetch(request) and request.method == "GET":
        return redirect(reverse("espace:calendar") + f"?open={request.get_full_path()}")
    return render(request, "espace/task_form.html", {"form": form, "priorities": PRIORITIES,
                                                     "templates": Task.objects.filter(user=u, is_template=True)},
                  status=422 if request.method == "POST" else 200)


@login_required
@require_POST
def task_state(request, pk, action):
    if action not in ("done", "reopen"):
        from django.http import Http404
        raise Http404
    t = get_object_or_404(Task, pk=pk, user=request.user)
    (complete if action == "done" else reopen)(t)
    return done(request, reverse("espace:calendar") + f"?day={t.due_date}",
                "Tâche validée" if action == "done" else "Tâche rouverte")


@login_required
@require_POST
def task_delete(request, pk):
    t = get_object_or_404(Task, pk=pk, user=request.user)
    d = t.due_date
    t.soft_delete()
    return done(request, reverse("espace:calendar") + f"?day={d}", "Tâche supprimée", "trash")


# ─── Mes bulletins, Mes congés (libre-service RH) ───────────────────────────
def my_person(user):
    """Fiche RH de l'utilisateur : lien explicite, sinon matricule, sinon e-mail professionnel (s'il est unique)."""
    from apps.hr.models import Person
    qs = Person.objects.filter(company=user.company)
    if user.person_id:
        p = qs.filter(pk=user.person_id).first()
        if p:
            return p
    if user.employee_no.strip():
        p = qs.filter(matricule__iexact=user.employee_no.strip()).first()
        if p:
            return p
    same = list(qs.filter(email__iexact=user.work_email)[:2]) if user.work_email else []
    return same[0] if len(same) == 1 else None


@login_required
@require_module("HRPAYROLL")
def my_payslips(request):
    from apps.payroll.models import Payslip
    p = my_person(request.user)
    rows = (Payslip.objects.filter(company=request.company, person=p, status__in=[Payslip.VALIDATED, Payslip.CLOSED])
            .select_related("period").order_by("-period__period") if p else [])
    return render(request, "espace/my_payslips.html", {"person": p, "rows": rows})


@login_required
@require_module("HRPAYROLL")
def my_payslip(request, pk):
    from apps.hr.services import settings_for
    from apps.payroll.models import Payslip
    from apps.payroll.views import year_to_date
    p = my_person(request.user)
    ps = get_object_or_404(Payslip.objects.select_related("person", "contract", "position", "branch", "category", "grade",
                                                          "period", "contract_type"),
                           company=request.company, person=p, pk=pk, status__in=[Payslip.VALIDATED, Payslip.CLOSED])
    if not is_fetch(request):
        return redirect(reverse("espace:my_payslips") + f"?open={request.get_full_path()}")
    lines = list(ps.lines.all())
    return render(request, "payroll/payslip.html", {
        "ps": ps, "gains": [l for l in lines if l.section == "GAIN"],
        "deds": sorted((l for l in lines if l.section in ("DEDUCTION", "CHARGE")), key=lambda l: l.sort_order),
        "company": request.company, "settings": settings_for(request.company), "ytd": year_to_date(ps), "print_all": False})


@login_required
@require_module("HRPAYROLL")
def my_leaves(request):
    from apps.hr import services as hrs
    from apps.hr.models import LEAVE_TYPES, LeaveRequest
    p = my_person(request.user)
    contract = p.contracts.filter(status="ACTIVE").order_by("-hired_on").first() if p else None
    if request.method == "POST":
        if contract is None:
            return fail(request, "Aucun contrat actif relié à votre compte : adressez-vous aux RH", reverse("espace:my_leaves"))
        from apps.payroll.services import current_key
        P = request.POST
        try:
            start, end = date.fromisoformat(P.get("start_date", "")), date.fromisoformat(P.get("end_date", ""))
        except ValueError:
            return fail(request, "Dates invalides", reverse("espace:my_leaves"), status=422)
        kind = P.get("leave_type") if P.get("leave_type") in dict(LEAVE_TYPES) else "ANNUAL"
        leave = LeaveRequest(company=request.company, contract=contract, leave_type=kind, start_date=start, end_date=end,
                             comments=P.get("comments", "").strip()[:1000], pay_mode="PAYROLL", pay_period=current_key())
        try:
            if end >= start:
                leave.days = hrs.working_days(request.company, start, end)
                if kind not in ("MATERNITY", "UNPAID", "SICK", "ACCIDENT"):
                    leave.allowance = hrs.leave_allowance(contract, leave.days)
            warnings = hrs.check_leave(leave)
        except BusinessError as e:
            return fail(request, e.message, reverse("espace:my_leaves"), status=422)
        leave.save()
        hrs.hr_emit("conges", "create", obj=leave, label=f"Demande de congé en libre-service · {leave.days} j")
        return done(request, reverse("espace:my_leaves"),
                    f"Demande envoyée aux RH · {leave.days} j" + (" · ⚠ " + " ; ".join(warnings) if warnings else ""))
    rows = LeaveRequest.objects.filter(company=request.company, contract__person=p).order_by("-start_date") if p else []
    return render(request, "espace/my_leaves.html", {
        "person": p, "contract": contract, "rows": rows, "types": LEAVE_TYPES,
        "balance": hrs.leave_balance(contract) if contract else None, "today": timezone.localdate()})
