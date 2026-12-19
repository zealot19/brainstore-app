"""Déclencheurs de traçage et journal d'audit (Historique)."""
from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models_base import BaseModel

FUNCTIONS = [
    ("create", "Création"), ("edit", "Modification"), ("delete", "Suppression"), ("valid", "Validation"),
    ("invalid", "Invalidation"), ("lock", "Verrouillage / clôture"), ("unlock", "Réouverture"),
    ("attrib", "Attribution"), ("simulation", "Simulation"), ("open", "Ouverture"), ("close", "Fermeture"),
    ("update", "Mise à jour"), ("deliver", "Livraison"), ("cancel", "Annulation"), ("login", "Connexion"),
    ("reverse", "Contre-passation"), ("correct", "Correction"),
    ("schedule", "Programmation"), ("cancel_schedule", "Annulation de programmation"),
    ("validate", "Validation"), ("refund", "Remboursement"), ("reject", "Rejet"),
    ("restore", "Restauration"), ("suspend", "Suspension"), ("stop", "Arrêt"),
]
REPLICATION = [("NONE", "Non"), ("SEND", "Envoi"), ("RECEIVE", "Réception"), ("BOTH", "Envoi/Réception")]


class AuditTrigger(BaseModel):
    ACTIVE, INACTIVE = "ACTIVE", "INACTIVE"
    STATUS = [(ACTIVE, "Actif"), (INACTIVE, "Inactif")]

    module_code = models.CharField("Module", max_length=20)
    action = models.CharField("Action (écran / contrôleur)", max_length=40)
    functions = models.JSONField("Fonctions tracées", default=list)
    label = models.CharField("Libellé", max_length=120)
    replication = models.CharField("Réplication", max_length=8, choices=REPLICATION, default="NONE")
    message_template = models.TextField("Modèle de message", blank=True,
                                        default="{utilisateur} a exécuté {fonction} sur {action} #{id}")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=ACTIVE)

    class Meta:
        verbose_name = "Déclencheur"
        ordering = ["module_code", "action"]
        constraints = [models.UniqueConstraint(fields=["company", "module_code", "action"],
                                               condition=models.Q(is_deleted=False), name="uniq_trigger")]

    def __str__(self):
        return self.label


class AuditEvent(models.Model):
    """Journal append-only (jamais modifié ni supprimé par l'application).
    Propre à l'instance : la synchro transporte les données, pas leur journal."""
    SUCCESS, ERROR = "SUCCESS", "ERROR"
    STATUS = [(SUCCESS, "Succès"), (ERROR, "Erreur")]
    OUT = [("NONE", "—"), ("PENDING", "En attente"), ("SENT", "Envoyé"), ("FAILED", "Échec")]
    IN = [("NONE", "—"), ("RECEIVED", "Reçu")]

    id = models.BigAutoField("ID système", primary_key=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    at = models.DateTimeField(default=timezone.now, db_index=True)
    site_name = models.CharField("Serveur", max_length=60, blank=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                             related_name="+")
    username = models.CharField(max_length=30, blank=True, db_index=True)
    module_code = models.CharField("Module", max_length=20, db_index=True)
    action = models.CharField("Action", max_length=40)
    function = models.CharField("Fonction", max_length=30)
    trigger = models.ForeignKey(AuditTrigger, null=True, blank=True, on_delete=models.SET_NULL, related_name="events")
    label = models.CharField("Libellé", max_length=160)
    object_type = models.CharField(max_length=60, blank=True, db_index=True)
    object_id = models.CharField(max_length=40, blank=True, db_index=True)
    status = models.CharField("Statut", max_length=8, choices=STATUS, default=SUCCESS, db_index=True)
    replication_out = models.CharField("Envoi", max_length=10, choices=OUT, default="NONE")
    replication_in = models.CharField("Réception", max_length=10, choices=IN, default="NONE")
    file = models.FileField(upload_to="audit/", null=True, blank=True)
    request_id = models.UUIDField(null=True, blank=True)
    url = models.CharField("URL requête", max_length=255, blank=True)
    user_agent = models.CharField("Navigateur", max_length=255, blank=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    params = models.JSONField("Paramètres", default=dict, blank=True)
    response = models.JSONField("Réponse", default=dict, blank=True)
    queries = models.TextField("Requêtes", blank=True)
    diff = models.JSONField(default=dict, blank=True)

    class Meta:
        ordering = ["-at", "-id"]
        indexes = [
            models.Index(fields=["company", "-at"]),
            models.Index(fields=["company", "user", "-at"]),
            models.Index(fields=["company", "module_code", "action", "-at"]),
            models.Index(fields=["object_type", "object_id", "-at"]),
        ]

    def save(self, *args, **kwargs):
        if self.pk and not self._state.adding:
            raise RuntimeError("Le journal d'audit est en ajout seul.")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise RuntimeError("Le journal d'audit est en ajout seul.")

    @property
    def function_label(self):
        return dict(FUNCTIONS).get(self.function, self.function)
