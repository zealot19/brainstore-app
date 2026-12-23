"""Devises et agences : règles de gestion (annexe B)."""
from apps.tenancy import db as transaction
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.core.models import Branch, Currency, ExchangeRate


# ─── Devises ────────────────────────────────────────────────────────────────
@transaction.atomic
def save_currency(cur: Currency, rate, user, is_new, valid_from=None):
    """Enregistre une devise. Une seule devise locale (taux forcé à 1) ; chaque
    changement de taux insère un nouveau taux daté (historique pour la compta).
    valid_from (date) : date d'effet saisie ; vide = maintenant."""
    cur.code = (cur.code or "").upper()
    if Currency.objects.filter(company=cur.company, code=cur.code).exclude(pk=cur.pk).exists():
        raise BusinessError("CURRENCY_EXISTS", field="code")
    if cur.is_local:
        Currency.objects.filter(company=cur.company, is_local=True).exclude(pk=cur.pk).update(is_local=False)
        for other in Currency.objects.filter(company=cur.company).exclude(pk=cur.pk):
            other.save(update_fields=["is_local"])  # capture CDC (update() contourne les signaux)
        rate = 1
    else:
        if rate is None or rate <= 0:
            raise BusinessError("RATE_POSITIVE", field="rate")
    cur.save()
    if valid_from is not None and not cur.is_local:
        from datetime import datetime, time
        when = timezone.make_aware(datetime.combine(valid_from, time.min))
        ExchangeRate.objects.update_or_create(currency=cur, valid_from=when, defaults={"rate": rate, "user": user})
        return cur
    current = cur.rates.order_by("-valid_from").first()
    if current is None or current.rate != rate:
        ExchangeRate.objects.create(currency=cur, rate=rate, valid_from=timezone.now(), user=user)
    return cur


def delete_currency(cur: Currency):
    if cur.is_local:
        raise BusinessError("LOCAL_CURRENCY_DELETE")
    cur.soft_delete()


# ─── Agences ────────────────────────────────────────────────────────────────
def _branch_limit(company):
    from apps.plateforme.models import InstalledModule
    m = InstalledModule.objects.filter(company=company, code="ADMIN").first()
    return m.licence_max_branches if m else None


def check_branch_licence(company, exclude=None):
    limit = _branch_limit(company)
    if limit:
        qs = Branch.objects.filter(company=company, status=Branch.ACTIVE)
        if exclude is not None:
            qs = qs.exclude(pk=exclude.pk)
        if qs.count() >= limit:
            raise BusinessError("LICENCE_LIMIT", n=limit)


@transaction.atomic
def save_branch(b: Branch, is_new):
    b.code = (b.code or "").upper()
    if Branch.objects.filter(company=b.company, code=b.code).exclude(pk=b.pk).exists():
        raise BusinessError("BRANCH_EXISTS", field="code")
    if is_new and b.status == Branch.ACTIVE:
        check_branch_licence(b.company)
    b.save()
    return b


def users_only_in(branch):
    """Utilisateurs dont la SEULE agence autorisée est celle-ci (avertissement à la fermeture)."""
    from apps.iam.models import User
    out = []
    for u in User.objects.filter(company=branch.company, branches=branch).prefetch_related("branches"):
        if all(x.pk == branch.pk for x in u.branches.all()):
            out.append(u)
    return out


@transaction.atomic
def close_branch(b: Branch, note=""):
    if b.status != Branch.ACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    b.status = Branch.INACTIVE
    b.save(update_fields=["status"])
    return users_only_in(b)


@transaction.atomic
def open_branch(b: Branch, note=""):
    if b.status != Branch.INACTIVE:
        raise BusinessError("STATUS_INCOMPATIBLE")
    check_branch_licence(b.company, exclude=b)
    b.status = Branch.ACTIVE
    b.save(update_fields=["status"])
