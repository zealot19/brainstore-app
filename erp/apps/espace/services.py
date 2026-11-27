"""Tâches et contacts de l'utilisateur connecté."""
from django.db.models import Q
from django.utils import timezone

from apps.core.errors import BusinessError
from apps.espace.models import Contact, Task


def visible_contacts(user):
    return Contact.objects.filter(company=user.company).filter(Q(scope=Contact.PUBLIC) | Q(owner=user))


def can_edit_contact(user, c):
    return c.owner_id == user.pk or (c.scope == Contact.PUBLIC and user.has_priv("ADMIN.contacts.manage"))


def check_contact(c):
    if not (c.work_email or c.personal_email or c.work_phone or c.personal_phone):
        raise BusinessError("CONTACT_CHANNEL", field="personal_email")
    c.last_name = (c.last_name or "").upper()


def complete(task):
    task.status, task.done_at = Task.DONE, timezone.now()
    task.save(update_fields=["status", "done_at"])


def reopen(task):
    task.status, task.done_at = Task.TODO, None
    task.save(update_fields=["status", "done_at"])


def due_reminders():
    """Rappels TASK_DUE (à planifier toutes les 5 min)."""
    from apps.core.services.notifications import notify
    now = timezone.localtime()
    n = 0
    for t in Task.objects.filter(status=Task.TODO, reminder_sent_at__isnull=True, is_template=False,
                                 due_date__lte=now.date()).select_related("user"):
        if t.due_date < now.date() or (t.due_time is None or t.due_time <= now.time()):
            notify(t.company, t.user, "TASK_DUE", f"Tâche à échéance : {t.title}", link=f"/moi/calendrier/?day={t.due_date}")
            t.reminder_sent_at = timezone.now()
            t.save(update_fields=["reminder_sent_at"])
            n += 1
    return n
