"""Espace personnel : préférences d'interface, tâches (calendrier), contacts."""
from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel


class UserPreference(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="preferences")
    key = models.CharField(max_length=60)
    value = models.JSONField(default=dict)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "key"], condition=models.Q(is_deleted=False),
                                               name="uniq_user_pref")]


class Task(BaseModel):
    TODO, DONE = "TODO", "DONE"
    STATUS = [(TODO, "À faire"), (DONE, "Validée")]
    PRIORITIES = [(1, "Très basse"), (2, "Basse"), (3, "Normale"), (4, "Haute"), (5, "Très haute")]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField("Titre", max_length=160)
    priority = models.PositiveSmallIntegerField("Priorité", choices=PRIORITIES, default=3)
    due_date = models.DateField("Date", default=timezone.localdate)
    due_time = models.TimeField("Heure", null=True, blank=True)
    description = models.TextField("Description", blank=True)
    status = models.CharField("Statut", max_length=8, choices=STATUS, default=TODO)
    done_at = models.DateTimeField(null=True, blank=True)
    is_template = models.BooleanField("Tâche prédéfinie", default=False)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["due_date", "due_time"]

    def __str__(self):
        return self.title


class Contact(BaseModel):
    PUBLIC, PRIVATE = "PUBLIC", "PRIVATE"
    SCOPES = [(PUBLIC, "Publique"), (PRIVATE, "Privée")]

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="contacts",
                              verbose_name="Propriétaire")
    scope = models.CharField("Type d'adresse", max_length=8, choices=SCOPES, default=PUBLIC)
    last_name = models.CharField("Nom", max_length=60)
    first_name = models.CharField("Prénom", max_length=80, blank=True)
    personal_email = models.EmailField("E-mail personnel", max_length=120, blank=True)
    personal_phone = models.CharField("Téléphone personnel", max_length=20, blank=True)
    company_name = models.CharField("Entreprise", max_length=120, blank=True)
    job_title = models.CharField("Fonction", max_length=80, blank=True)
    work_email = models.EmailField("E-mail professionnel", max_length=120, blank=True)
    work_phone = models.CharField("Téléphone professionnel", max_length=20, blank=True)

    class Meta:
        verbose_name = "Contact"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name}".strip()

    @property
    def best_email(self):
        return self.work_email or self.personal_email

    @property
    def best_phone(self):
        return self.work_phone or self.personal_phone
