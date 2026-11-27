"""Tableau de bord (§12.14) — agrégats mis en cache 2 minutes."""
from datetime import timedelta

from django.core.cache import cache
from django.db.models import Count, Q, Sum
from django.db.models.functions import TruncDate
from django.utils import timezone

from apps.audit.models import AuditEvent
from apps.iam.models import Profile, User
from apps.plateforme.models import Backup, InstalledModule
from apps.plateforme.services import backups, maintenance


def metrics(company):
    key = f"dash:{company.pk}"
    data = cache.get(key)
    if data is not None:
        return data
    now = timezone.now()
    users = User.objects.filter(company=company)
    active, locked, total = users.filter(status=User.ACTIVE).count(), users.filter(status=User.LOCKED).count(), users.count()
    prof = Profile.objects.filter(company=company)
    mods = list(InstalledModule.objects.filter(company=company).exclude(status=InstalledModule.UNINSTALLED))
    last = Backup.objects.filter(company=company, status=Backup.DONE).order_by("-started_at").first()
    err24 = AuditEvent.objects.filter(company=company, status=AuditEvent.ERROR, at__gte=now - timedelta(hours=24)).count()
    today = timezone.localdate()
    start = today - timedelta(days=13)
    rows = AuditEvent.objects.filter(company=company, at__date__gte=start).annotate(d=TruncDate("at")) \
        .values("d").annotate(n=Count("id"), e=Count("id", filter=Q(status=AuditEvent.ERROR)))
    by = {r["d"]: r for r in rows}
    days = []
    for i in range(14):
        d = start + timedelta(days=i)
        r = by.get(d, {})
        days.append({"d": d, "l": f"{d.day:02d}", "n": r.get("n", 0), "e": r.get("e", 0)})
    mx = max([1] + [x["n"] for x in days])
    bw = 600 / 14
    for i, x in enumerate(days):
        x["x"] = round(34 + i * bw, 1)
        x["w"] = round(bw - 10, 1)
        x["h"] = round(x["n"] / mx * 170, 1)
        x["he"] = round(x["e"] / mx * 170, 1)
        x["y"] = round(190 - x["h"], 1)
        x["ye"] = round(190 - x["he"], 1)
        x["tx"] = round(x["x"] + x["w"] / 2, 1)
    grid = [{"y": round(190 - f * 170, 1), "ty": round(194 - f * 170, 1), "v": round(mx * f)} for f in (0, .5, 1)]
    backups.recompute_storage(company)
    used_bytes = (InstalledModule.objects.filter(company=company).aggregate(s=Sum("storage_used_bytes"))["s"] or 0) \
        + maintenance.logs_size()
    quota = company.settings.storage_quota_mb or 1000
    cache_size, _n = maintenance.cache_size()
    data = {
        "active": active, "locked": locked, "total": total,
        "profiles_active": prof.filter(status=Profile.ACTIVE).count(), "profiles": prof.count(),
        "modules": mods, "modules_ok": sum(1 for m in mods if m.status == InstalledModule.ACTIVE),
        "last_backup": last, "err24": err24, "days": days, "grid": grid,
        "used_mb": round(used_bytes / 1048576, 2), "quota_mb": quota,
        "used_pct": round(used_bytes / 1048576 / quota * 100) if quota else 0,
        "recent": list(AuditEvent.objects.filter(company=company)[:7]),
        "maint": {"cache": round(cache_size / 1048576, 1), "logs": round(maintenance.logs_size() / 1048576, 1),
                  "drafts": maintenance.drafts_count(company)},
    }
    cache.set(key, data, 120)
    return data


def invalidate(company):
    cache.delete(f"dash:{company.pk}")
