"""Identités et accès : utilisateurs, profils, catalogue des privilèges, droits,
sessions et sécurité de connexion."""
import hashlib
import uuid

from django.conf import settings
from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone

from apps.core.models import LANGUAGES, TIMEZONES
from apps.core.models_base import AllManager, BaseModel, LiveQuerySet

USERNAME_RE = r"^[a-z0-9._-]{3,30}$"


class SyncStamped(models.Model):
    """Lignes sans société propre (catalogue, droits) mais synchronisées : UUID + updated_at."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(default=timezone.now, editable=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


# ─── Catalogue (rempli depuis les manifestes des modules, jamais saisi) ─────
CATALOG_NS = uuid.UUID("5b2f0d7e-61c4-4d0b-9a51-2c7d8e9f0a13")


def catalog_uuid(*parts):
    """UUID déterministe : chaque nœud a le même catalogue, mêmes identifiants."""
    return uuid.uuid5(CATALOG_NS, "/".join(parts))


class ModuleCatalog(SyncStamped):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=60)
    sort_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "code"]

    def __str__(self):
        return self.display_name

    @property
    def display_name(self):
        from apps.core.module_names import module_label
        return module_label(self.code, self.name)


class FunctionCatalog(SyncStamped):
    module_code = models.CharField(max_length=20, db_index=True)
    code = models.CharField(max_length=40)
    label = models.CharField(max_length=80)
    menu_path = models.CharField(max_length=120, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["module_code", "sort_order", "label"]
        constraints = [models.UniqueConstraint(fields=["module_code", "code"], name="uniq_function_code")]

    def __str__(self):
        return f"{self.module_code}.{self.code}"


class PrivilegeCatalog(SyncStamped):
    function = models.ForeignKey(FunctionCatalog, on_delete=models.CASCADE, related_name="privileges")
    code = models.CharField(max_length=40)
    label = models.CharField(max_length=80)
    is_read = models.BooleanField(default=False)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["function", "sort_order"]
        constraints = [models.UniqueConstraint(fields=["function", "code"], name="uniq_privilege_code")]

    @property
    def full_code(self):
        return f"{self.function.module_code}.{self.function.code}.{self.code}"

    def __str__(self):
        return self.full_code


# ─── Profils ────────────────────────────────────────────────────────────────
class Profile(BaseModel):
    ACTIVE, INACTIVE = "ACTIVE", "INACTIVE"
    STATUS = [(ACTIVE, "Actif"), (INACTIVE, "Inactif")]

    name = models.CharField("Nom du profil", max_length=60)
    description = models.TextField("Description", blank=True)
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=ACTIVE)

    class Meta:
        verbose_name = "Profil"
        ordering = ["name"]
        constraints = [models.UniqueConstraint(fields=["company", "name"], condition=models.Q(is_deleted=False), name="uniq_profile_name")]

    def __str__(self):
        return self.name


class ProfileModule(SyncStamped):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="module_grants")
    module_code = models.CharField(max_length=20)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["profile", "module_code"], name="uniq_profile_module")]


class ProfileFunction(SyncStamped):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="function_grants")
    function = models.ForeignKey(FunctionCatalog, on_delete=models.CASCADE, related_name="+")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["profile", "function"], name="uniq_profile_function")]


class ProfilePrivilege(SyncStamped):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="privilege_grants")
    privilege = models.ForeignKey(PrivilegeCatalog, on_delete=models.CASCADE, related_name="+")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["profile", "privilege"], name="uniq_profile_privilege")]


# ─── Utilisateurs ───────────────────────────────────────────────────────────
class UserQuerySet(LiveQuerySet):
    pass


class UserManager(BaseUserManager.from_queryset(UserQuerySet)):
    use_in_migrations = False

    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)

    def get_by_natural_key(self, username):
        return self.get(username__iexact=username)


class User(AbstractBaseUser, BaseModel):
    ACTIVE, LOCKED, INACTIVE = "ACTIVE", "LOCKED", "INACTIVE"
    STATUS = [(ACTIVE, "Actif"), (LOCKED, "Verrouillé"), (INACTIVE, "Inactif")]
    MR, MRS = "MR", "MRS"
    TITLES = [(MR, "M."), (MRS, "Mme")]

    # Étape 1 — Identité
    title = models.CharField("Civilité", max_length=5, choices=TITLES, default=MR)
    last_name = models.CharField("Nom", max_length=60)
    first_name = models.CharField("Prénom", max_length=80, blank=True)
    employee_no = models.CharField("Matricule", max_length=20, blank=True, db_index=True)
    is_replica_reference = models.BooleanField(default=False, editable=False)
    person_id = models.UUIDField(null=True, blank=True, editable=False)  # lien futur G-HR
    job_title = models.CharField("Fonction", max_length=80, blank=True)
    birth_date = models.DateField("Date de naissance", null=True, blank=True)
    birth_place = models.CharField("Lieu de naissance", max_length=60, blank=True)
    # Étape 2 — Contacts
    work_email = models.EmailField("E-mail professionnel", max_length=120, unique=True)
    work_phone = models.CharField("Téléphone professionnel", max_length=20, blank=True)
    personal_email = models.EmailField("E-mail personnel", max_length=120, blank=True)
    personal_phone = models.CharField("Téléphone personnel", max_length=20, blank=True)
    address = models.TextField("Adresse", blank=True)
    # Étape 3 — Accès
    is_superuser = models.BooleanField("Super administrateur", default=False)
    username = models.CharField("Identifiant de connexion", max_length=30, unique=True,
                                validators=[RegexValidator(USERNAME_RE, "3 à 30 caractères : a-z, 0-9, . _ -")])
    must_change_password = models.BooleanField(default=False)
    password_changed_at = models.DateTimeField(null=True, blank=True)
    default_branch = models.ForeignKey("core.Branch", null=True, on_delete=models.PROTECT, related_name="+",
                                       verbose_name="Agence principale")
    branches = models.ManyToManyField("core.Branch", blank=True, related_name="users", verbose_name="Agences autorisées")
    profiles = models.ManyToManyField(Profile, blank=True, related_name="users", verbose_name="Profils")
    status = models.CharField("Statut", max_length=10, choices=STATUS, default=ACTIVE)
    lock_reason = models.TextField(blank=True)
    failed_logins = models.PositiveSmallIntegerField(default=0)
    last_login_at = models.DateTimeField("Dernière connexion", null=True, blank=True)
    # Préférences
    language = models.CharField("Langue de l'interface", max_length=5, choices=LANGUAGES, default="fr-FR",
                                help_text="Modifiable à tout moment depuis le sélecteur de la barre du haut.")
    timezone = models.CharField("Fuseau horaire", max_length=40, choices=TIMEZONES, blank=True)
    preferred_module = models.CharField("Module ouvert à la connexion", max_length=20, blank=True)
    email_signature = models.TextField("Signature e-mail", blank=True)
    avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)

    USERNAME_FIELD = "username"
    EMAIL_FIELD = "work_email"
    REQUIRED_FIELDS = ["work_email", "last_name"]

    objects = UserManager()
    all_objects = AllManager()

    class Meta:
        verbose_name = "Utilisateur"
        ordering = ["employee_no"]

    def __str__(self):
        return self.full_name or self.username

    @property
    def is_platform_operator(self):
        from apps.tenancy.context import current_scope
        scope = current_scope()
        if scope is not None and scope.mode != "control":
            return False
        if getattr(settings, "SAAS_ENABLED", False) and (scope is None or self._state.db != "default"):
            return False
        # Local deployment authority, deliberately absent from synchronized user fields.
        from apps.plateforme.models import PlatformOperatorGrant
        return self.is_active and self.company.is_active and PlatformOperatorGrant.objects.filter(
            user_id=self.pk, credential_fingerprint=PlatformOperatorGrant.fingerprint(self)).exists()

    def save(self, *args, **kwargs):
        from apps.tenancy.ownership import guard_user_save
        guard_user_save(self)
        return super().save(*args, **kwargs)

    # Django auth
    @property
    def is_active(self):
        return self.status == self.ACTIVE and not self.is_deleted

    @property
    def is_staff(self):
        return self.is_superuser

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}".strip()

    @property
    def initials(self):
        parts = [p for p in self.full_name.split() if p][:2]
        return "".join(p[0] for p in parts).upper() or self.username[:2].upper()

    @property
    def title_label(self):
        return dict(self.TITLES).get(self.title, "")

    def has_priv(self, code):
        from apps.iam.services.privileges import has_priv
        return has_priv(self, code)

    # Django admin API compat (non utilisée mais attendue par certains outils)
    def has_perm(self, perm, obj=None):
        return self.is_superuser

    def has_module_perms(self, app_label):
        return self.is_superuser


class UserSession(models.Model):
    """Session applicative (instance-locale) : liste « Sessions ouvertes », fermeture
    à distance, verrouillage d'écran, limite de sessions simultanées."""
    END_REASONS = [("LOGOUT", "Déconnexion"), ("EXPIRED", "Expirée"), ("KILLED_BY_USER", "Fermée par l'utilisateur"),
                   ("KILLED_BY_ADMIN", "Fermée par un administrateur"), ("PASSWORD_CHANGED", "Mot de passe changé"),
                   ("ACCOUNT_DISABLED", "Compte désactivé"), ("MAX_SESSIONS", "Nombre maximal de sessions")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="app_sessions")
    session_key_hash = models.CharField(max_length=64, db_index=True)
    created_at = models.DateTimeField(default=timezone.now)
    last_seen_at = models.DateTimeField(default=timezone.now)
    ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=60, blank=True)
    branch = models.ForeignKey("core.Branch", null=True, on_delete=models.SET_NULL, related_name="+")
    locked_at = models.DateTimeField(null=True, blank=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    end_reason = models.CharField(max_length=20, choices=END_REASONS, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-last_seen_at"]

    @staticmethod
    def hash_key(key):
        return hashlib.sha256((key or "").encode()).hexdigest()

    @property
    def device(self):
        from apps.iam.services.sessions import describe_user_agent
        return describe_user_agent(self.user_agent)


class PasswordHistory(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="password_history")
    hash = models.CharField(max_length=255)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]


class LoginAttempt(models.Model):
    id = models.BigAutoField(primary_key=True)
    username = models.CharField(max_length=120, db_index=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    at = models.DateTimeField(default=timezone.now, db_index=True)
    success = models.BooleanField(default=False)
    reason = models.CharField(max_length=40, blank=True)


class PasswordResetToken(models.Model):
    RESET, ACTIVATION = "RESET", "ACTIVATION"
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reset_tokens")
    token_hash = models.CharField(max_length=64, unique=True)
    purpose = models.CharField(max_length=12, default=RESET)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(default=timezone.now)


class MfaDevice(models.Model):
    """Instance-local authenticator; never sent to a branch replica."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mfa_device')
    secret_enc = models.BinaryField(editable=False)
    enabled_at = models.DateTimeField(null=True, blank=True)
    last_counter = models.BigIntegerField(default=-1)
    recovery_hashes = models.JSONField(default=list, blank=True, editable=False)
    generation = models.UUIDField(default=uuid.uuid4, editable=False)
