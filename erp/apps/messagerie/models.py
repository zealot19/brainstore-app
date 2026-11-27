"""Serveurs et comptes e-mail, cache des messages, messagerie interne."""
import uuid

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone

from apps.core.crypto import decrypt, encrypt
from apps.core.models_base import BaseModel

PORT = [MinValueValidator(1), MaxValueValidator(65535)]


class MailServer(BaseModel):
    UNTESTED, OK, ERROR = "UNTESTED", "OK", "ERROR"
    STATUS = [(UNTESTED, "Non testé"), (OK, "Connecté"), (ERROR, "Erreur")]
    PROTOCOLS = [("IMAP", "IMAP"), ("POP", "POP")]
    CERTS = [("VALID", "Certificat valide"), ("UNVERIFIED", "Certificat non validé"), ("NONE", "Aucun certificat")]
    OUT_KINDS = [("SMTP", "Serveur SMTP"), ("PHP_MAIL", "Fonction mail"), ("SENDMAIL", "Sendmail")]

    name = models.CharField("Désignation", max_length=120)
    in_protocol = models.CharField("Protocole", max_length=5, choices=PROTOCOLS, default="IMAP")
    in_host = models.CharField("Serveur", max_length=120)
    in_port = models.PositiveIntegerField("Port", default=993, validators=PORT)
    in_certificate = models.CharField("Certificat", max_length=12, choices=CERTS, default="VALID")
    out_kind = models.CharField("Type de serveur", max_length=10, choices=OUT_KINDS, default="SMTP")
    out_host = models.CharField("Serveur", max_length=120, blank=True)
    out_port = models.PositiveIntegerField("Port", default=465, null=True, blank=True, validators=PORT)
    out_secure = models.BooleanField("Connexion sécurisée", default=True)
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=UNTESTED)
    last_test_at = models.DateTimeField(null=True, blank=True)
    last_error = models.TextField(blank=True)

    class Meta:
        verbose_name = "Serveur de messagerie"
        ordering = ["name"]

    def __str__(self):
        return self.name


class MailAccount(BaseModel):
    ACTIVE, INACTIVE = "ACTIVE", "INACTIVE"
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL,
                             related_name="mail_accounts", verbose_name="Utilisateur")
    server = models.ForeignKey(MailServer, on_delete=models.PROTECT, related_name="accounts", verbose_name="Serveur")
    email = models.EmailField("E-mail", max_length=120)
    login = models.CharField("Identifiant", max_length=120, blank=True)
    password_enc = models.BinaryField(null=True, blank=True, editable=False)
    is_active = models.BooleanField("Actif", default=True)
    is_system = models.BooleanField("Compte système (envois automatiques)", default=False)
    last_sync_at = models.DateTimeField(null=True, blank=True)
    last_uid = models.BigIntegerField(default=0)
    last_test_at = models.DateTimeField(null=True, blank=True)
    last_error = models.TextField(blank=True)

    class Meta:
        verbose_name = "Compte e-mail"
        ordering = ["email"]
        constraints = [models.UniqueConstraint(fields=["company", "email"], condition=models.Q(is_deleted=False),
                                               name="uniq_mail_account")]

    def __str__(self):
        return self.email

    @property
    def status(self):
        return self.ACTIVE if self.is_active else self.INACTIVE

    def set_password(self, raw):
        self.password_enc = encrypt(raw)

    def get_password(self):
        return decrypt(self.password_enc)


class MailMessage(models.Model):
    """Cache local des en-têtes (le serveur IMAP fait foi)."""
    FOLDERS = [("INBOX", "Réception"), ("SENT", "Envoyés"), ("DRAFTS", "Brouillons")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    account = models.ForeignKey(MailAccount, on_delete=models.CASCADE, related_name="messages")
    folder = models.CharField(max_length=20, choices=FOLDERS, default="INBOX")
    uid = models.BigIntegerField(default=0)
    message_id = models.CharField(max_length=255, blank=True)
    from_addr = models.TextField(blank=True)
    to_addrs = models.TextField(blank=True)
    cc_addrs = models.TextField(blank=True)
    bcc_addrs = models.TextField(blank=True)
    subject = models.CharField(max_length=255, blank=True)
    sent_at = models.DateTimeField(default=timezone.now)
    seen = models.BooleanField(default=False)
    has_attachments = models.BooleanField(default=False)
    snippet = models.CharField(max_length=200, blank=True)
    body = models.TextField(blank=True)

    class Meta:
        ordering = ["-sent_at"]


class MailAttachment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    message = models.ForeignKey(MailMessage, on_delete=models.CASCADE, related_name="attachments")
    file_name = models.CharField(max_length=200)
    mime = models.CharField(max_length=100, blank=True)
    size = models.BigIntegerField(default=0)
    file = models.FileField(upload_to="mail/", null=True, blank=True)


class InternalMessage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sent_internal")
    subject = models.CharField(max_length=255, blank=True)
    body = models.TextField(blank=True)
    sent_at = models.DateTimeField(default=timezone.now)
    is_draft = models.BooleanField(default=False)
    attachments = models.ManyToManyField("core.Attachment", blank=True, related_name="+")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-sent_at"]


class InternalRecipient(models.Model):
    TO, CC = "TO", "CC"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    message = models.ForeignKey(InternalMessage, on_delete=models.CASCADE, related_name="recipients")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="internal_inbox")
    kind = models.CharField(max_length=2, default=TO)
    read_at = models.DateTimeField(null=True, blank=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
