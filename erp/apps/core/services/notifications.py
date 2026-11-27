"""core.notify(user|profile|superusers, kind, title, body, link) — cloche de notifications."""
from apps.core.models import Notification


def notify(company, recipients, kind, title, body="", link=""):
    users = list(recipients) if not hasattr(recipients, "pk") else [recipients]
    rows = [Notification(company=company, user=u, kind=kind, title=title[:160], body=body, link=link)
            for u in users if u is not None]
    Notification.objects.bulk_create(rows)
    return len(rows)


def notify_admins(company, kind, title, body="", link=""):
    from apps.iam.models import User
    admins = User.objects.filter(company=company, is_superuser=True, status=User.ACTIVE)
    return notify(company, admins, kind, title, body, link)
