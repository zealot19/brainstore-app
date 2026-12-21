"""G-Accounting — règles de gestion (§11) : numérotation, plan comptable, saisie,
validation, invalidation, contre-passation, transactions et clôture d'exercice.

Les vues n'écrivent jamais directement : tout passe par ce module, qui lève
BusinessError (message de l'annexe B) et trace chaque écriture dans l'historique."""
import re
from datetime import date, timedelta

from apps.tenancy import db as transaction
from django.db.models import Count, Q, Sum
from django.utils import timezone

from apps.audit.services import emit
from apps.core.errors import BusinessError, msg
from apps.core.models import NumberSequence
from apps.accounting.models import (Account, AccountingSettings, AccountingSettingsVersion, Entry, EntryLine,
                                    EntryTemplate, FiscalYear, ImportBatch, Journal, JournalSequence)


def acc_emit(function, verb, obj=None, label="", **kw):
    """Trace G-Accounting : création, modification, validation, invalidation, clôture… (§14)."""
    event=emit("ACCOUNTING", function, verb, obj=obj, label=label, force=True, **kw)
    if event is None:raise BusinessError('ACCOUNTING_AUDIT')
    return event


def require_branch(company,user,branch):
    from django.core.exceptions import PermissionDenied
    from apps.transport.scope import all_branches
    if user is None or user.company_id!=company.pk or not user.is_active:raise PermissionDenied
    if branch is None:raise BusinessError('REQUIRED',field='branch')
    if branch.company_id!=company.pk:raise PermissionDenied
    if not all_branches(user) and not user.branches.filter(pk=branch.pk).exists():raise PermissionDenied


def money(v):
    return f"{int(v or 0):,}".replace(",", " ")


def settings_for(company) -> AccountingSettings:
    s, _ = AccountingSettings.objects.get_or_create(company=company)
    return s


@transaction.atomic
def save_settings(company, user, form):
    obj = form.save(commit=False)
    if obj.current_year_id and obj.current_year.status != FiscalYear.OPEN:
        raise BusinessError("CURRENT_YEAR_OPEN", field="current_year")
    for f in ("entry_number_format",):
        if "%n" not in (getattr(obj, f) or ""):
            raise BusinessError("NUMBER_FORMAT", field=f)
    obj.version = (obj.version or 0) + 1
    obj.save()
    last = form.cleaned_data.get("entry_last_number")
    if last is not None and obj.current_year_id:
        set_last_entry_number(company, obj, obj.current_year, last)
    AccountingSettingsVersion.objects.create(settings=obj, user=user,
                                             data={k: str(form.cleaned_data.get(k)) for k in form.cleaned_data})
    acc_emit("parametrage", "edit", obj=obj, user=user, label="Paramétrage comptable modifié",
             diff={k: str(form.cleaned_data.get(k)) for k in form.changed_data})
    return obj


# ─── Numérotation (§11.5) ──────────────────────────────────────────────────
def fmt_number(fmt, n, size, when):
    """%n = numéro complété à la taille, %Y %y %m %d %H %M %S = date et heure."""
    out = fmt or "%n"
    for k, v in (("%Y", f"{when.year:04d}"), ("%y", f"{when.year % 100:02d}"), ("%m", f"{when.month:02d}"),
                 ("%d", f"{when.day:02d}"), ("%H", f"{getattr(when, 'hour', 0):02d}"),
                 ("%M", f"{getattr(when, 'minute', 0):02d}"), ("%S", f"{getattr(when, 'second', 0):02d}")):
        out = out.replace(k, v)
    return out.replace("%n", str(n).zfill(size))


def _entry_seq_key(st, year):
    yearly = "%Y" in st.entry_number_format or "%y" in st.entry_number_format
    return f"ACC_ENTRY_{year.year if year else 0}" if yearly else "ACC_ENTRY"


def next_entry_number(company, year):
    st = settings_for(company)
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key=_entry_seq_key(st, year), defaults={"prefix": "", "padding": st.entry_number_size})
    when = year.start_date if year else timezone.localdate()
    while True:
        code = fmt_number(st.entry_number_format, seq.next_value, st.entry_number_size, when)
        seq.next_value += 1
        if not Entry.all_objects.filter(company=company, number=code).exists():
            break
    seq.save(update_fields=["next_value", "updated_at"])
    return code


def last_entry_number(company, year):
    st = settings_for(company)
    seq = NumberSequence.objects.filter(company=company, key=_entry_seq_key(st, year)).first()
    return (seq.next_value - 1) if seq else 0


def set_last_entry_number(company, st, year, last):
    """« Dernier n° opération » : refusé sous le plus grand numéro déjà attribué."""
    current = last_entry_number(company, year)
    if last < current:
        raise BusinessError("NUMBER_BELOW", field="entry_last_number", n=current)
    seq, _ = NumberSequence.objects.get_or_create(company=company, key=_entry_seq_key(st, year),
                                                  defaults={"prefix": "", "padding": st.entry_number_size})
    seq.next_value = last + 1
    seq.save(update_fields=["next_value", "updated_at"])


def next_batch_number(company):
    st = settings_for(company)
    now = timezone.localtime()
    seq, _ = NumberSequence.objects.select_for_update().get_or_create(
        company=company, key="ACC_BATCH", defaults={"prefix": "", "padding": st.batch_number_size})
    n = seq.next_value
    seq.next_value += 1
    seq.save(update_fields=["next_value", "updated_at"])
    base = fmt_number(st.batch_number_format, n, st.batch_number_size, now)
    code, i = base, 1
    while ImportBatch.all_objects.filter(company=company, number=code).exists():  # collision : suffixe -n
        i += 1
        code = f"{base}-{i}"
    return code


def assign_journal_number(entry):
    """N° de pièce du journal à la première validation (séquence par journal et exercice, sans trou)."""
    if entry.journal_number:
        return
    j = entry.journal
    year = entry.fiscal_year.year if entry.fiscal_year else entry.date.year
    seq, _ = JournalSequence.objects.select_for_update().get_or_create(journal=j, year=year)
    seq.last_number += 1
    seq.save(update_fields=["last_number"])
    fmt = j.number_format or f"{j.code}-%n/%y"
    entry.journal_number = fmt_number(fmt, seq.last_number, j.number_size, entry.date)


def journal_last_number(journal, year):
    s = JournalSequence.objects.filter(journal=journal, year=year).first()
    return s.last_number if s else 0


def set_journal_last_number(journal, year, last):
    current = Entry.objects.filter(journal=journal, fiscal_year__year=year).exclude(journal_number="").count()
    seq, _ = JournalSequence.objects.get_or_create(journal=journal, year=year)
    floor = max(current, 0)
    if last < min(seq.last_number, floor) or last < floor:
        raise BusinessError("NUMBER_BELOW", field="last_number", n=floor)
    seq.last_number = last
    seq.save(update_fields=["last_number"])


# ─── Exercices ─────────────────────────────────────────────────────────────
def current_year(company):
    st = settings_for(company)
    if st.current_year_id and not st.current_year.is_deleted:
        return st.current_year
    return FiscalYear.objects.filter(company=company, status=FiscalYear.OPEN).order_by("year").first() or \
        FiscalYear.objects.filter(company=company).exclude(status=FiscalYear.CANCELLED).order_by("-year").first()


def year_of(company, d):
    return FiscalYear.objects.filter(company=company, start_date__lte=d, end_date__gte=d).exclude(
        status=FiscalYear.CANCELLED).first()


def first_year(company):
    return FiscalYear.objects.filter(company=company).exclude(status=FiscalYear.CANCELLED).order_by("start_date").first()


def months_between(a, b):
    return (b.year - a.year) * 12 + b.month - a.month + (1 if b.day >= a.day - 1 else 0)


def check_year(company, y):
    if FiscalYear.objects.filter(company=company, year=y.year).exclude(pk=y.pk).exists():
        raise BusinessError("YEAR_EXISTS", field="year")
    if y.end_date <= y.start_date or not 6 <= months_between(y.start_date, y.end_date) <= 24:
        raise BusinessError("YEAR_DURATION", field="end_date")
    if FiscalYear.objects.filter(company=company, start_date__lte=y.end_date, end_date__gte=y.start_date).exclude(
            status=FiscalYear.CANCELLED).exclude(pk=y.pk).exists():
        raise BusinessError("YEAR_OVERLAP", field="start_date")
    if not y._state.adding:
        old = FiscalYear.objects.get(pk=y.pk)
        if (old.start_date, old.end_date) != (y.start_date, y.end_date) and Entry.objects.filter(fiscal_year=y).exists():
            raise BusinessError("YEAR_DATES_LOCKED", field="start_date")


@transaction.atomic
def set_current_year(company, user, y):
    if y.status != FiscalYear.OPEN:
        raise BusinessError("CURRENT_YEAR_OPEN")
    st = settings_for(company)
    st.current_year = y
    st.save(update_fields=["current_year", "updated_at"])
    acc_emit("exercices", "edit", obj=y, user=user, label=f"Exercice courant : {y.year}")


@transaction.atomic
def cancel_year(company, user, y, note):
    if Entry.objects.filter(fiscal_year=y).exists():
        raise BusinessError("YEAR_NOT_EMPTY")
    y.status = FiscalYear.CANCELLED
    y.save(update_fields=["status", "updated_at"])
    st = settings_for(company)
    if st.current_year_id == y.pk:
        st.current_year = None
        st.save(update_fields=["current_year", "updated_at"])
    acc_emit("exercices", "cancel", obj=y, user=user, label=f"Exercice {y.year} annulé · {note}")


# ─── Plan comptable (§11.1) ────────────────────────────────────────────────
ACCOUNT_RE = re.compile(r"^[1-9][0-9]{0,11}$")


def rebuild_tree(company):
    """Parent = plus long préfixe existant ; compte final = sans sous-compte."""
    accs = list(Account.objects.filter(company=company).only("id", "number", "parent_id", "is_leaf"))
    by_no = {a.number: a for a in accs}
    has_child = set()
    for a in accs:
        parent = None
        for k in range(len(a.number) - 1, 0, -1):
            parent = by_no.get(a.number[:k])
            if parent:
                break
        pid = parent.pk if parent else None
        if parent:
            has_child.add(parent.pk)
        a._new_parent = pid
    for a in accs:
        leaf = a.pk not in has_child
        if a.parent_id != a._new_parent or a.is_leaf != leaf:
            Account.objects.filter(pk=a.pk).update(parent_id=a._new_parent, is_leaf=leaf)


def check_account(company, acc, is_new):
    n = (acc.number or "").strip()
    if not ACCOUNT_RE.match(n):
        raise BusinessError("ACCOUNT_DIGITS", field="number")
    acc.number = n
    if Account.objects.filter(company=company, number=n).exclude(pk=acc.pk).exists():
        raise BusinessError("ACCOUNT_EXISTS", field="number")
    if len(n) > 1:
        prefixes = [n[:k] for k in range(len(n) - 1, 0, -1)]
        parent = max(Account.objects.filter(company=company, number__in=prefixes), key=lambda a: len(a.number), default=None)
        if parent is None:
            raise BusinessError("ACCOUNT_NO_PARENT", field="number", prefix=n[:1])
        if parent.is_leaf and parent.lines.exists():
            raise BusinessError("ACCOUNT_POSTED", field="number", n=parent.number)
    if not is_new:
        old = Account.objects.get(pk=acc.pk)
        if old.number != n and (old.lines.exists() or not old.is_leaf):
            raise BusinessError("ACCOUNT_NUMBER_LOCKED", field="number")


@transaction.atomic
def create_series(company, user, base, count, start):
    """Créer une série : préfixe = compte enregistré, numéros préfixe + lpad(début+i, 3)."""
    if not 1 <= count <= 500:
        raise BusinessError("SERIES_COUNT", field="series_count")
    if base.lines.exists():
        raise BusinessError("ACCOUNT_POSTED", field="series_count", n=base.number)
    width = max(3, len(str(start + count - 1)))
    made = 0
    for i in range(count):
        no = f"{base.number}{str(start + i).zfill(width)}"
        if len(no) > 12 or Account.objects.filter(company=company, number=no).exists():
            continue
        Account.objects.create(company=company, number=no, label=f"{base.label} {i + 1}", branch=base.branch)
        made += 1
    rebuild_tree(company)
    acc_emit("plan_comptable", "create", obj=base, user=user, label=f"Série de {made} sous-compte(s) sous {base.number}")
    return made


def closed_numbers(company):
    return set(Account.objects.filter(company=company, status=Account.CLOSED).values_list("number", flat=True))


def postable_reason(acc, st, closed=None):
    """Raison pour laquelle on ne peut pas imputer ce compte ('' = imputable)."""
    if acc is None:
        return msg("LINE_ACCOUNT_UNKNOWN")
    if st.post_final_only and not acc.is_leaf:
        return msg("LINE_ACCOUNT_NOT_FINAL")
    closed = closed if closed is not None else closed_numbers(acc.company)
    if any(acc.number[:k] in closed for k in range(1, len(acc.number) + 1)):
        return msg("LINE_ACCOUNT_CLOSED")
    return ""


def postable_accounts(company):
    st = settings_for(company)
    closed = closed_numbers(company)
    qs = Account.objects.filter(company=company)
    if st.post_final_only:
        qs = qs.filter(is_leaf=True)
    return [a for a in qs.order_by("number") if not any(a.number[:k] in closed for k in range(1, len(a.number) + 1))]


def resolve_account(company, prefix, cache=None):
    """Compte imputable pour un préfixe (« 422 » → 4221) : lui-même s'il est final, sinon son premier
    sous-compte final ouvert. None si rien d'imputable."""
    prefix = (prefix or "").strip()
    if not prefix or not prefix.isdigit():
        return None
    if cache is not None and prefix in cache:
        return cache[prefix]
    closed = closed_numbers(company)
    hit = None
    for a in Account.objects.filter(company=company, number__startswith=prefix, is_leaf=True).order_by("number"):
        if not any(a.number[:k] in closed for k in range(1, len(a.number) + 1)):
            hit = a
            break
    if cache is not None:
        cache[prefix] = hit
    return hit


def account_balances(company, date_to=None, date_from=None, branch=None, year=None, exclude_closing=False):
    """{n° compte final: (débit, crédit)} des écritures validées."""
    qs = EntryLine.objects.filter(entry__company=company, entry__status=Entry.VALIDATED, entry__is_deleted=False)
    if year is not None:
        qs = qs.filter(entry__fiscal_year=year)
    if date_from:
        qs = qs.filter(entry__date__gte=date_from)
    if date_to:
        qs = qs.filter(entry__date__lte=date_to)
    if branch:
        qs = qs.filter(entry__branch=branch)
    if exclude_closing:
        qs = qs.exclude(entry__system_kind="CLOSING")
    out = {}
    for r in qs.values("account__number").annotate(d=Sum("debit"), c=Sum("credit")):
        out[r["account__number"]] = (r["d"] or 0, r["c"] or 0)
    return out


def opening_balances(company, year):
    """Soldes initiaux de reprise : comptés sur le premier exercice seulement (ensuite, à-nouveaux)."""
    fy = first_year(company)
    if year is None or fy is None or fy.pk != year.pk:
        return {}
    return {n: v for n, v in Account.objects.filter(company=company).exclude(opening_balance=0)
            .values_list("number", "opening_balance")}


def solde(bal, prefix):
    """Solde (débit − crédit) cumulé des comptes commençant par `prefix` (ou une liste)."""
    pre = (prefix,) if isinstance(prefix, str) else tuple(prefix)
    return sum(d - c for n, (d, c) in bal.items() if n.startswith(pre))


def full_balances(company, year, date_to=None, branch=None, exclude_closing=False):
    """Soldes de l'exercice (lignes validées + soldes initiaux de reprise), par compte final."""
    bal = {k: list(v) for k, v in account_balances(company, date_to=date_to, year=year, branch=branch,
                                                   exclude_closing=exclude_closing).items()}
    if not branch:
        for n, ob in opening_balances(company, year).items():
            x = bal.setdefault(n, [0, 0])
            x[0 if ob > 0 else 1] += abs(ob)
    return {k: tuple(v) for k, v in bal.items()}


# ─── Journaux, modèles : droits d'usage ────────────────────────────────────
def can_use_journal(user, journal):
    if user.has_priv("ACCOUNTING.ecritures.any_journal"):
        return True
    ids = list(journal.managers.values_list("id", flat=True))
    return not ids or user.pk in ids


def can_use_template(user, tpl):
    if user.has_priv("ACCOUNTING.ecritures.any_journal"):
        return True
    ids = list(tpl.managers.values_list("id", flat=True))
    return not ids or user.pk in ids


def check_template_lines(company, rows):
    """rows = [{side, required, allowed_accounts, label, default_amount, comment}] (§7.2)."""
    if len(rows) < 2:
        raise BusinessError("TEMPLATE_LINES")
    bal = [r for r in rows if r["side"].startswith("BALANCE")]
    if len(bal) > 1:
        raise BusinessError("TEMPLATE_BALANCE_LINES")
    if not bal and (not any(r["side"] == "DEBIT" for r in rows) or not any(r["side"] == "CREDIT" for r in rows)):
        raise BusinessError("TEMPLATE_LINES")
    bad = []
    for r in rows:
        prefixes = [p.strip() for p in r["allowed_accounts"].split(",") if p.strip()]
        if not prefixes:
            bad.append("ligne sans compte")
        for p in prefixes:
            if not p.isdigit() or not Account.objects.filter(company=company, number__startswith=p).exists():
                bad.append(p)
    if bad:
        raise BusinessError("TEMPLATE_PREFIX", list=", ".join(dict.fromkeys(bad)))


def template_lines_for_entry(company, tpl):
    """Lignes proposées par un modèle (§11.2) : premier compte final du premier préfixe, montant par
    défaut sur son côté, ligne d'équilibre = |Σdébit − Σcrédit|."""
    cache, out = {}, []
    for tl in tpl.lines.all():
        acc = None
        for p in tl.prefixes:
            acc = resolve_account(company, p, cache)
            if acc:
                break
        amt = tl.default_amount or 0
        out.append({"account": acc.number if acc else "", "account_label": acc.label if acc else "",
                    "label": tl.label, "debit": amt if tl.side == "DEBIT" else 0, "credit": amt if tl.side == "CREDIT" else 0,
                    "side": tl.side, "required": tl.required, "allowed": tl.allowed_accounts})
    gap = sum(l["debit"] for l in out) - sum(l["credit"] for l in out)
    for l in out:
        if l["side"].startswith("BALANCE") and gap:
            l["debit"], l["credit"] = (0, gap) if gap > 0 else (-gap, 0)
    return out


# ─── Saisie des écritures (§11.2, §11.3) ───────────────────────────────────
class EntryInvalid(BusinessError):
    """Erreurs d'en-tête (liste) et de lignes ({index: message}) renvoyées à l'éditeur."""

    def __init__(self, errors, line_errors=None):
        self.code, self.field = "ENTRY_INVALID", None
        self.errors, self.line_errors = errors, line_errors or {}
        self.message = errors[0] if errors else msg("ENTRY_LINES_ERR", n=len(self.line_errors))
        Exception.__init__(self, self.message)


def parse_amount(v, signed=False):
    """« 15 000 » → 15000. `signed` : un signe moins est conservé (pour être refusé, jamais effacé en silence)."""
    raw = str(v or "")
    s = "".join(ch for ch in raw if ch.isdigit())
    n = int(s) if s else 0
    return -n if signed and n and ("-" in raw or "−" in raw) else n


def _year_for_entry(company, st, d, manual=True):
    y = year_of(company, d)
    if y is not None:
        y = FiscalYear.objects.select_for_update(no_key=True).get(company=company, pk=y.pk)
    if y is None or y.status != FiscalYear.OPEN:
        if y is not None and y.status == FiscalYear.CLOSED:
            raise BusinessError("YEAR_CLOSED", field="date")
        raise BusinessError("YEAR_NOT_OPEN", field="date")
    cur = current_year(company)
    if manual and not st.allow_out_of_year and cur is not None and cur.pk != y.pk:
        raise BusinessError("YEAR_NOT_OPEN", field="date")
    return y


def check_lines(company, st, lines, tpl=None):
    """Contrôle des lignes ; renvoie (lignes résolues, {index: erreur})."""
    closed = closed_numbers(company)
    accounts = {a.number: a for a in Account.objects.filter(company=company, number__in=[l["account"] for l in lines])}
    out, errs = [], {}
    tlines = list(tpl.lines.all()) if tpl else []
    for i, l in enumerate(lines):
        acc = accounts.get(l["account"])
        d, c = l["debit"], l["credit"]
        reason = postable_reason(acc, st, closed)
        if not reason and (d < 0 or c < 0):
            reason = msg("LINE_NEGATIVE")
        if not reason and d and c:
            reason = msg("LINE_BOTH_SIDES")
        tl = tlines[i] if i < len(tlines) else None
        if not reason and tpl is not None and tpl.edit_mode == EntryTemplate.CONTROLLED and tl is not None:
            if not any(acc.number.startswith(p) for p in tl.prefixes):
                reason = msg("LINE_OUT_OF_TEMPLATE", prefixes=tl.allowed_accounts)
            elif tl.required and not (d or c):
                reason = msg("LINE_TEMPLATE_REQUIRED")
        if not reason and not (d or c):
            reason = msg("LINE_NO_AMOUNT")
        if reason:
            errs[i] = reason
        out.append({"account": acc, "label": l.get("label", ""), "debit": d, "credit": c})
    return out, errs


def _lock_entry(company, entry, target_date=None):
    """Acquire all relevant years in UUID order before the entry itself."""
    current_id = Entry.objects.filter(company=company, pk=entry.pk).values_list('fiscal_year_id', flat=True).get()
    target = year_of(company, target_date) if target_date else None
    related=Entry.objects.filter(company=company,pk=entry.pk).values_list('correction_of__fiscal_year_id','reversal_of__fiscal_year_id').first() or ()
    ids = {pk for pk in (current_id, getattr(target, 'pk', None), *related) if pk}
    years = {year.pk: year for year in FiscalYear.objects.select_for_update(no_key=True).filter(
        company=company, pk__in=ids).order_by('pk')}
    entry.refresh_from_db(from_queryset=Entry.objects.select_for_update().filter(company=company))
    if entry.fiscal_year_id:
        if entry.fiscal_year_id not in years:
            raise BusinessError('CONFLICT_VERSION')
        entry.fiscal_year = years[entry.fiscal_year_id]
    return entry


@transaction.atomic
def save_entry(company, user, entry, header, lines, validate=False, manual=True):
    """Crée ou met à jour une écriture brouillon (lignes comprises) puis la valide si demandé.

    header = {date, journal, branch, template, label, detail} ; lines = [{account (n°), label, debit, credit}].
    Les écritures validées sont conservées. Une correction crée de nouvelles écritures liées."""
    if entry is not None:
        _lock_entry(company, entry, header.get('date'))
    require_branch(company,user,header.get("branch"))
    st = settings_for(company)
    is_new = entry is None
    was_validated = not is_new and entry.status == Entry.VALIDATED
    if was_validated:raise BusinessError("ENTRY_VALIDATED")
    errors = []
    label = (header.get("label") or "").strip()
    if not label:
        errors.append(msg("ENTRY_LABEL"))
    journal, branch, tpl, d = header.get("journal"), header.get("branch"), header.get("template"), header.get("date")
    if journal is None:
        errors.append(msg("REQUIRED") + " : journal")
    elif journal.status != "OPEN":
        errors.append(msg("JOURNAL_CLOSED", j=journal.code))
    elif manual and journal.kind != Journal.GENERAL:
        errors.append(msg("JOURNAL_SYSTEM"))
    elif manual and not can_use_journal(user, journal):
        errors.append(msg("JOURNAL_MANAGER", j=journal.code))
    if branch is None:
        errors.append(msg("REQUIRED") + " : agence")
    if tpl is not None and is_new:
        if tpl.status != "ACTIVE":
            errors.append(msg("TEMPLATE_INACTIVE"))
        elif manual and not can_use_template(user, tpl):
            errors.append(msg("TEMPLATE_MANAGER", j=tpl.code))
    year = None
    if d is None:
        errors.append(msg("REQUIRED") + " : date")
    else:
        try:
            year = _year_for_entry(company, st, d, manual=manual)
        except BusinessError as e:
            errors.append(e.message)
    lines = [l for l in lines if l["account"] or l["debit"] or l["credit"]]
    if len(lines) < 2:
        errors.append(msg("ENTRY_LINES"))
    tpl_eff = tpl if tpl is not None else (entry.template if entry else None)
    if tpl_eff is not None and tpl_eff.edit_mode == EntryTemplate.CONTROLLED and len(lines) != tpl_eff.lines.count():
        errors.append(msg("TEMPLATE_LINE_COUNT", n=tpl_eff.lines.count()))
    resolved, line_errs = check_lines(company, st, lines, tpl_eff)
    if errors or line_errs:
        raise EntryInvalid(errors, line_errs)
    with transaction.atomic():
        if is_new:
            entry = Entry(company=company, number=next_entry_number(company, year), template=tpl)
        entry.date, entry.journal, entry.branch, entry.fiscal_year = d, journal, branch, year
        entry.label, entry.detail = label, (header.get("detail") or "").strip()
        entry.save()
        entry.lines.all().delete()
        EntryLine.objects.bulk_create([EntryLine(entry=entry, position=i, account=l["account"], label=l["label"] or label,
                                                 debit=l["debit"], credit=l["credit"]) for i, l in enumerate(resolved)])
        entry.recompute_totals()
        entry.save(update_fields=["total_debit", "total_credit", "updated_at"])
        acc_emit("ecritures", "create" if is_new else "edit", obj=entry, user=user,
                 label=f"{'Saisie' if is_new else 'Modification'} · {entry.number} · {entry.label}")
        if validate:
            validate_entry(company, user, entry, manual=manual)
    return entry


def validation_errors(company, entry, st=None, manual=True):
    """Contrôles de validation (§11.3) ; liste vide = validable."""
    st = st or settings_for(company)
    errs = []
    if (entry.reversal_of_id or entry.correction_of_id) and not 1<=len((entry.correction_reason or '').strip())<=500:errs.append(msg('CORRECTION_REASON'))
    if entry.fiscal_year is None or entry.fiscal_year.status != FiscalYear.OPEN:
        errs.append(msg("YEAR_CLOSED") if entry.fiscal_year and entry.fiscal_year.status == FiscalYear.CLOSED
                    else msg("YEAR_NOT_OPEN"))
    if entry.journal.status != "OPEN":
        errs.append(msg("JOURNAL_CLOSED", j=entry.journal.code))
    lines = list(entry.lines.select_related("account"))
    if len(lines) < 2:
        errs.append(msg("ENTRY_LINES"))
    closed = closed_numbers(company)
    bad = sum(1 for l in lines if postable_reason(l.account, st, closed))
    if bad:
        errs.append(msg("ENTRY_LINES_ERR", n=bad))
    dsum, csum = sum(l.debit for l in lines), sum(l.credit for l in lines)
    if dsum != csum:  # le Paramétrage ne peut pas lever ce contrôle : il est garanti par la base (§8.3)
        errs.append(msg("ENTRY_UNBALANCED", amount=money(abs(dsum - csum)), side="débit" if dsum > csum else "crédit"))
    pre = entry.journal.prefixes
    if pre and not any(l.account.number.startswith(tuple(pre)) for l in lines):
        errs.append(msg("JOURNAL_ACCOUNTS", j=entry.journal.code, prefixes=" / ".join(pre)))
    if manual and not entry.system_kind and not entry.batch_id:
        needs = st.require_attachment or bool(entry.template and entry.template.required_documents.strip())
        if needs:
            from apps.core.models import Attachment
            if not Attachment.objects.filter(object_type="accounting.entry", object_id=entry.pk).exists():
                errs.append(msg("ATTACHMENT_REQUIRED"))
    return errs


@transaction.atomic
def validate_entry(company, user, entry, manual=True, note=""):
    _lock_entry(company, entry)
    require_branch(company,user,entry.branch)
    if entry.status == Entry.VALIDATED:
        return entry
    errs = validation_errors(company, entry, manual=manual)
    if errs:
        raise EntryInvalid(errs)
    if entry.reversal_of_id:
        from collections import Counter
        expected=Counter((line.account_id,line.credit,line.debit) for line in entry.reversal_of.lines.all())
        actual=Counter((line.account_id,line.debit,line.credit) for line in entry.lines.all())
        if expected!=actual:raise BusinessError('REVERSE_CHANGED')
    if entry.correction_of_id:
        original=entry.correction_of
        inverse=Entry.objects.filter(company=company,reversal_of=original).first()
        if original.company_id!=company.pk or original.status!=Entry.VALIDATED or inverse is None:raise BusinessError('REVERSE_NOT_VALIDATED')
        validate_entry(company,user,inverse,manual=False,note=entry.correction_reason)
    assign_journal_number(entry)
    entry.status = Entry.VALIDATED
    entry.validated_at, entry.validated_by = timezone.now(), user
    entry.recompute_totals()
    entry.save(update_fields=["status", "journal_number", "validated_at", "validated_by", "total_debit", "total_credit",
                              "updated_at"])
    acc_emit("ecritures", "validate", obj=entry, user=user, label=f"Validée · {entry.number} · pièce {entry.journal_number}"
             + (f" · {note}" if note else ""))
    return entry


@transaction.atomic
def invalidate_entry(company, user, entry, note, from_batch=False):
    """Legacy callers may not reopen posted evidence; use a linked correction."""
    _lock_entry(company,entry)
    raise BusinessError('ENTRY_VALIDATED')


def correction_date(company,on=None):
    if on:return on
    today=timezone.localdate()
    year=year_of(company,today)
    if year and year.status==FiscalYear.OPEN:return today
    year=current_year(company)
    if year and year.status==FiscalYear.OPEN:return max(year.start_date,min(today,year.end_date))
    raise BusinessError('YEAR_NOT_OPEN')


@transaction.atomic
def prepare_correction(company,user,entry,reason,on=None):
    from django.core.exceptions import PermissionDenied
    if user.company_id!=company.pk or not user.has_priv('ACCOUNTING.ecritures.edit') or not user.has_priv('ACCOUNTING.ecritures.reverse'):raise PermissionDenied
    on=correction_date(company,on)
    _lock_entry(company,entry,on)
    require_branch(company,user,entry.branch)
    reason=(reason or '').strip()
    if not reason or len(reason)>500:raise BusinessError('CORRECTION_REASON')
    if entry.status!=Entry.VALIDATED or entry.system_kind:raise BusinessError('REVERSE_NOT_VALIDATED')
    if not can_use_journal(user,entry.journal):raise BusinessError('JOURNAL_MANAGER',j=entry.journal.code)
    existing=Entry.objects.filter(company=company,correction_of=entry).first()
    if existing:
        if existing.correction_reason==reason:return existing
        raise BusinessError('CORRECTION_EXISTS',n=existing.number)
    inverse=Entry.all_objects.filter(reversal_of=entry).first()
    if inverse and inverse.is_deleted:raise BusinessError('REVERSE_DELETED')
    if inverse is None:inverse=reverse_entry(company,user,entry,on=on,reason=reason)
    year=_year_for_entry(company,settings_for(company),on,manual=False)
    replacement=Entry.objects.create(company=company,number=next_entry_number(company,year),fiscal_year=year,date=on,
        journal=entry.journal,branch=entry.branch,label=('Correction · '+entry.number)[:200],detail=entry.detail,
        correction_of=entry,correction_reason=reason,created_by=user,source_ref='CORRECTION:'+str(entry.pk))
    EntryLine.objects.bulk_create([EntryLine(entry=replacement,position=line.position,account=line.account,label=line.label,
        debit=line.debit,credit=line.credit) for line in entry.lines.select_related('account')])
    replacement.recompute_totals();replacement.save(update_fields=['total_debit','total_credit','updated_at'])
    acc_emit('ecritures','correct',obj=replacement,user=user,label='Correction de '+entry.number,
             params={'reason':reason,'original_id':str(entry.pk),'reversal_id':str(inverse.pk)})
    return replacement


@transaction.atomic
def reverse_entry(company, user, entry, on=None, reason=""):
    """Contre-passation : écriture brouillon inverse, même journal et agence, datée du jour (ou de `on`)."""
    on = correction_date(company,on)
    _lock_entry(company, entry,on)
    require_branch(company,user,entry.branch)
    if entry.status != Entry.VALIDATED:
        raise BusinessError("REVERSE_NOT_VALIDATED")
    if entry.system_kind:raise BusinessError('ENTRY_SYSTEM')
    reason=(reason or '').strip()
    if not reason or len(reason)>500:raise BusinessError('CORRECTION_REASON')
    existing = Entry.objects.filter(reversal_of=entry).first()
    if existing:
        raise BusinessError("REVERSE_EXISTS", n=existing.number)
    on = on or timezone.localdate()
    st = settings_for(company)
    year = _year_for_entry(company, st, on, manual=False)
    rev = Entry.objects.create(company=company, number=next_entry_number(company, year), fiscal_year=year, date=on,
                               journal=entry.journal, branch=entry.branch, reversal_of=entry, correction_reason=reason, created_by=user,
                               label=f"Contre-passation de {entry.number} · {entry.label}"[:200], detail=entry.detail)
    EntryLine.objects.bulk_create([EntryLine(entry=rev, position=l.position, account=l.account, label=l.label,
                                             debit=l.credit, credit=l.debit) for l in entry.lines.all()])
    rev.recompute_totals()
    rev.save(update_fields=["total_debit", "total_credit", "updated_at"])
    acc_emit("ecritures", "reverse", obj=rev, user=user, label=f"Contre-passation de {entry.number} · {rev.number}",
             params={'reason':reason,'original_id':str(entry.pk)})
    return rev


def can_delete_entry(entry):
    if entry.status == Entry.VALIDATED:
        return False, msg("ENTRY_VALIDATED")
    if entry.system_kind:
        return False, msg("ENTRY_SYSTEM")
    return True, ""


# ─── Transactions (§10.3) ──────────────────────────────────────────────────
@transaction.atomic
def validate_batch(company, user, batch):
    ok, ko = 0, []
    st = settings_for(company)
    for e in batch.entries.filter(status=Entry.DRAFT).select_related("journal", "fiscal_year"):
        errs = validation_errors(company, e, st, manual=False)
        if errs:
            ko.append({"entry": e.number, "reason": errs[0]})
            continue
        validate_entry(company, user, e, manual=False, note=f"transaction {batch.number}")
        ok += 1
    batch.status = ImportBatch.PARTIAL if ko else ImportBatch.VALIDATED
    batch.report = {**batch.report,"validated": ok, "rejected": ko}
    batch.save(update_fields=["status", "report", "updated_at"])
    acc_emit("transactions", "validate", obj=batch, user=user, label=f"Transaction {batch.number} : {ok} validée(s), {len(ko)} rejetée(s)")
    return ok, ko


@transaction.atomic
def invalidate_batch(company,user,batch,note):
    raise BusinessError('ENTRY_VALIDATED')


@transaction.atomic
def reverse_batch(company,user,batch,note):
    note=(note or '').strip()
    if not note or len(note)>500:raise BusinessError('CORRECTION_REASON')
    batch=ImportBatch.objects.select_for_update().get(company=company,pk=batch.pk)
    originals=list(batch.entries.filter(status=Entry.VALIDATED,reversal_of__isnull=True,correction_of__isnull=True))
    if not originals:raise BusinessError('REVERSE_NOT_VALIDATED')
    created=[]
    for original in originals:
        if Entry.all_objects.filter(reversal_of=original).exists():continue
        rev=reverse_entry(company,user,original,reason=note)
        rev.batch=batch;rev.save(update_fields=['batch','updated_at'])
        created.append(str(rev.pk))
    if created:
        batch.status=ImportBatch.PARTIAL
        batch.report={**batch.report,'corrections':list(batch.report.get('corrections',[]))+created}
        batch.save(update_fields=['status','report','updated_at'])
        acc_emit('transactions','reverse',obj=batch,user=user,label=f'Corrections de {batch.number}',params={'reason':note,'entries':created})
    return len(created)


def can_delete_batch(batch):
    if Entry.all_objects.filter(batch=batch,status=Entry.VALIDATED).exists():
        return False, "Écritures validées conservées : utilisez une contre-passation."
    return True, ""


@transaction.atomic
def delete_batch(company, user, batch):
    if not can_delete_batch(batch)[0]:raise BusinessError('ENTRY_VALIDATED')
    for e in batch.entries.all():
        e.soft_delete()
    acc_emit("transactions", "delete", obj=batch, user=user, label=f"Transaction {batch.number} supprimée")
    batch.soft_delete()


# ─── Clôture d'exercice (§11.7) ────────────────────────────────────────────
def closing_preview(company, y):
    """Contrôles et chiffres de la clôture, sans rien écrire."""
    st = settings_for(company)
    checks = []
    prev = FiscalYear.objects.filter(company=company, status=FiscalYear.OPEN, end_date__lt=y.start_date).order_by("start_date").first()
    checks.append({"ok": prev is None, "label": "Chronologie",
                   "text": msg("YEAR_PREVIOUS_OPEN", y=prev.year) if prev else "Les exercices antérieurs sont clôturés"})
    today = timezone.localdate()
    early = today <= y.end_date
    if early:  # pas bloquant (cessation, exercice raccourci) mais à confirmer explicitement
        checks.append({"ok": True, "warn": True, "label": "Exercice non terminé",
                       "text": f"Il se termine le {y.end_date:%d/%m/%Y}" + (f" et n'a pas commencé (début le {y.start_date:%d/%m/%Y})"
                                                                            if today < y.start_date else "")
                       + " : aucune écriture ne pourra plus y être passée après la clôture."})
    drafts = Entry.objects.filter(company=company, fiscal_year=y, status=Entry.DRAFT).count()
    checks.append({"ok": not drafts, "label": "Écritures en brouillon",
                   "text": msg("YEAR_HAS_DRAFTS", n=drafts, y=y.year) if drafts else "Aucune"})
    bal = full_balances(company, y)
    s47 = solde(bal, "47")
    checks.append({"ok": not s47, "label": "Comptes d'attente 47",
                   "text": msg("SUSPENSE_NOT_CLEARED", amount=money(abs(s47))) if s47 else "Soldés"})
    total = sum(d - c for d, c in bal.values())
    checks.append({"ok": not total, "label": "Équilibre général",
                   "text": f"Écart de {money(abs(total))} XAF (soldes initiaux de reprise déséquilibrés)" if total
                   else "Total débit = total crédit"})
    profit, loss = resolve_closing(company, st.account_profit), resolve_closing(company, st.account_loss)
    cj, aj = st.closing_journal, st.opening_journal
    if not profit or not loss:
        checks.append({"ok": False, "label": "Comptes de résultat",
                       "text": msg("CLOSING_ACCOUNT", n=st.account_profit if not profit else st.account_loss)})
    if not cj or not aj:
        checks.append({"ok": False, "label": "Journaux", "text": msg("CLOSING_JOURNAL", quoi="clôture" if not cj else "à-nouveaux")})
    result = -solde(bal, ("6", "7", "8"))
    pl = {n: v for n, v in bal.items() if n[:1] in "678" and v[0] != v[1]}
    nxt = FiscalYear.objects.filter(company=company, start_date=y.end_date + timedelta(days=1)).exclude(
        status=FiscalYear.CANCELLED).first()
    return {"checks": checks, "ok": all(c["ok"] for c in checks), "early": early, "result": result, "pl_count": len(pl),
            "next": nxt, "next_year": y.year + 1, "profit": profit, "loss": loss, "drafts": drafts}


def resolve_closing(company, number):
    a = Account.objects.filter(company=company, number=number).first()
    if a and not a.is_leaf:
        return resolve_account(company, number)
    return a if a and not postable_reason(a, settings_for(company)) else None


def _system_entry(company, user, year, journal, d, label, kind, rows, reversal_of=None, reason=""):
    e = Entry.objects.create(company=company, number=next_entry_number(company, year), fiscal_year=year, date=d,
                             journal=journal, branch=_head_branch(company), label=label[:200], system_kind=kind,
                             reversal_of=reversal_of,correction_reason=reason,created_by=user)
    accounts = {a.number: a for a in Account.objects.filter(company=company, number__in=[r[0] for r in rows])}
    EntryLine.objects.bulk_create([EntryLine(entry=e, position=i, account=accounts[n], label=lab, debit=dv, credit=cv)
                                   for i, (n, lab, dv, cv) in enumerate(rows)])
    e.recompute_totals()
    e.save(update_fields=["total_debit", "total_credit", "updated_at"])
    assign_journal_number(e)
    e.status, e.validated_at, e.validated_by = Entry.VALIDATED, timezone.now(), user
    e.save(update_fields=["status", "journal_number", "validated_at", "validated_by", "updated_at"])
    return e


def _head_branch(company):
    from apps.core.models import Branch
    return Branch.objects.filter(company=company, status="ACTIVE").order_by("created_at").first() or \
        Branch.objects.filter(company=company).first()


@transaction.atomic
def close_year(company, user, y, early_ok=False):
    """Clôture : écriture de détermination du résultat (CLO), exercice suivant, à-nouveaux (AN).
    Avant la date de fin, la clôture anticipée doit être confirmée (`early_ok`)."""
    y = FiscalYear.objects.select_for_update(no_key=True).get(company=company, pk=y.pk)
    if y.status != FiscalYear.OPEN:
        raise BusinessError("STATUS_INCOMPATIBLE")
    p = closing_preview(company, y)
    if not p["ok"]:
        bad = next(c for c in p["checks"] if not c["ok"])
        raise BusinessError("CLOSING_CHECK", label=bad["label"], text=bad["text"])
    if p["early"] and not early_ok:
        raise BusinessError("YEAR_NOT_ENDED", d=y.end_date.strftime("%d/%m/%Y"))
    st = settings_for(company)
    bal = full_balances(company, y)
    result = p["result"]
    rows = []
    for n in sorted(bal):
        d, c = bal[n]
        if n[:1] in "678" and d != c:
            rows.append((n, "Solde du compte", c - d if c > d else 0, d - c if d > c else 0))
    res_acc = p["profit"] if result >= 0 else p["loss"]
    if result:
        rows.append((res_acc.number, "Résultat de l'exercice", 0 if result > 0 else -result, result if result > 0 else 0))
    closing = None
    if rows:
        closing = _system_entry(company, user, y, st.closing_journal, y.end_date, f"Détermination du résultat {y.year}",
                                "CLOSING", rows)
    nxt = p["next"]
    if nxt is None:
        start = y.end_date + timedelta(days=1)
        nxt = FiscalYear.objects.create(company=company, year=y.year + 1, start_date=start,
                                        end_date=date(start.year + 1, start.month, start.day) - timedelta(days=1),
                                        tax_regime=y.tax_regime)
        acc_emit("exercices", "create", obj=nxt, user=user, label=f"Exercice {nxt.year} ouvert par la clôture {y.year}")
    after = full_balances(company, y)
    an = [(n, "À-nouveau", d - c if d > c else 0, c - d if c > d else 0)
          for n, (d, c) in sorted(after.items()) if n[:1] in "12345" and d != c]
    opening = _system_entry(company, user, nxt, st.opening_journal, nxt.start_date, f"À-nouveaux de l'exercice {nxt.year}",
                            "OPENING", an) if an else None
    y.status, y.closed_at, y.closed_by, y.result_amount = FiscalYear.CLOSED, timezone.now(), user, result
    y.snapshot = {"result": result, "closing_entry": closing.number if closing else "",
                  "opening_entry": opening.number if opening else "", "next_year": nxt.year,
                  "balance": {n: [d, c] for n, (d, c) in sorted(after.items())}}
    y.save(update_fields=["status", "closed_at", "closed_by", "result_amount", "snapshot", "updated_at"])
    if st.current_year_id in (None, y.pk):
        st.current_year = nxt
        st.save(update_fields=["current_year", "updated_at"])
    acc_emit("exercices", "close", obj=y, user=user, label=f"Exercice {y.year} clôturé · résultat {money(result)} XAF · "
             f"{len(an)} à-nouveau(x) sur {nxt.year}")
    return {"result": result, "next": nxt, "closing": closing, "opening": opening, "an": len(an)}


@transaction.atomic
def reopen_year(company, user, y, note):
    """Rouvrir : supprime la détermination du résultat et les à-nouveaux générés, si l'exercice
    suivant n'a pas encore d'autre écriture validée."""
    current = FiscalYear.objects.get(company=company, pk=y.pk)
    locked = list(FiscalYear.objects.select_for_update(no_key=True).filter(company=company).filter(
        Q(pk=current.pk) | Q(start_date=current.end_date + timedelta(days=1))).order_by('pk'))
    y = next(year for year in locked if year.pk == current.pk)
    if y.status != FiscalYear.CLOSED:
        raise BusinessError("STATUS_INCOMPATIBLE")
    nxt = FiscalYear.objects.select_for_update(no_key=True).filter(company=company, start_date=y.end_date + timedelta(days=1)).exclude(
        status=FiscalYear.CANCELLED).first()
    previous_snapshot=y.snapshot
    note=(note or '').strip()
    if not note or len(note)>500:raise BusinessError('CORRECTION_REASON')
    if nxt is not None:
        if nxt.status == FiscalYear.CLOSED:
            raise BusinessError("NEXT_YEAR_POSTED", y=nxt.year)
        if Entry.objects.filter(fiscal_year=nxt, status=Entry.VALIDATED).exclude(system_kind="OPENING").exists():
            raise BusinessError("NEXT_YEAR_POSTED", y=nxt.year)
    y.status=FiscalYear.OPEN
    y.save(update_fields=['status','updated_at'])
    generated=list(Entry.objects.filter(fiscal_year=y,system_kind='CLOSING',reversal_of__isnull=True,reversal__isnull=True))
    if nxt is not None:
        generated+=list(Entry.objects.filter(fiscal_year=nxt,system_kind='OPENING',reversal_of__isnull=True,reversal__isnull=True))
    corrections=[]
    for original in generated:
        rows=[(line.account.number,'Annulation de '+original.number,line.credit,line.debit) for line in original.lines.select_related('account')]
        rev=_system_entry(company,user,original.fiscal_year,original.journal,original.date,
            'Réouverture · '+original.number,original.system_kind,rows,reversal_of=original,reason=note)
        corrections.append(str(rev.pk))
    y.status, y.closed_at, y.closed_by, y.result_amount, y.snapshot = FiscalYear.OPEN, None, None, None, None
    y.save(update_fields=["status", "closed_at", "closed_by", "result_amount", "snapshot", "updated_at"])
    st=settings_for(company);st.current_year=y;st.save(update_fields=['current_year','updated_at'])
    acc_emit("exercices", "reopen", obj=y, user=user,label=f"Exercice {y.year} rouvert · {note}",
             params={'reason':note,'previous_snapshot':previous_snapshot,'corrections':corrections})
