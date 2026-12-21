"""Deployment-only initialization of an empty SaaS control database."""
import re
import os
from pathlib import Path
import stat

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured, PermissionDenied, ValidationError
from django.core.management import call_command
from django.core.validators import validate_email
from django.db import connections
from django.views.decorators.debug import sensitive_variables

from apps.core import context
from apps.core.models import Company, CompanySettings
from apps.iam.models import User
from apps.iam.services.passwords import set_password, validate_policy
from apps.plateforme.models import PlatformOperatorGrant
from apps.tenancy import db as transaction

from .context import TenantScope, current_scope, tenant_scope
from .models import PlatformAuthority


@sensitive_variables("password")
def initialize_platform(username, email, password, last_name="GENERAL ADMINISTRATOR"):
    origin = current_scope()
    if origin is not None and origin.mode != "control":
        raise PermissionDenied("Control initialization is a deployment operation")
    if not getattr(settings, "SAAS_ENABLED", False):
        raise ImproperlyConfigured("Use a dedicated SaaS control database")
    if (connections.databases["default"]["ENGINE"] == "django.db.backends.sqlite3"
            and not getattr(settings, "SAAS_ALLOW_SQLITE", False)):
        raise ImproperlyConfigured("SQLite SaaS requires explicit local/test configuration")
    username = str(username).strip().lower()
    if not re.fullmatch(r"[a-z0-9._-]{3,30}", username):
        raise ValidationError("Invalid General Administrator username")
    validate_email(email)
    if not isinstance(password, str) or not 8 <= len(password) <= 256:
        raise ValidationError("Use a password of 8 to 256 characters")
    if getattr(settings, "SAAS_DATA_ROOT", None):
        from .infrastructure import _private_root
        _private_root("SAAS_DATA_ROOT")
    if connections.databases["default"]["ENGINE"] == "django.db.backends.sqlite3":
        filename = str(connections.databases["default"]["NAME"])
        if filename != ":memory:" and not filename.startswith("file:"):
            path = Path(filename).resolve()
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            if os.name != "nt" and stat.S_IMODE(path.parent.stat().st_mode) & 0o077:
                raise ImproperlyConfigured("The control database directory must be private (0700)")
            try:
                os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
            except FileExistsError:
                pass
    with tenant_scope(TenantScope.control()):
        tables = connections["default"].introspection.table_names()
        # Refuse before migrate: this command must never adopt/change a demo or
        # previously initialized company's shared database.
        if "core_company" in tables and Company.objects.exists():
            raise ValidationError("Control database is already initialized; no changes made")
        if "iam_user" in tables and User.objects.exists():
            raise ValidationError("Control database contains existing users; no changes made")
        if connections["default"].vendor == "postgresql":
            # PostgreSQL grants CONNECT to PUBLIC on new databases. Remove it
            # before tenant roles exist; the dedicated control DB owner keeps
            # access. Never alter ACLs until the existing-data guards pass.
            from psycopg import sql
            with connections["default"].cursor() as cursor:
                cursor.execute("SELECT current_database()")
                database_name = cursor.fetchone()[0]
                cursor.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(sql.Identifier(database_name)))
                cursor.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
        call_command("migrate", database="default", interactive=False, verbosity=0)
        with transaction.atomic(), context.acting_as(None, None):
            if PlatformAuthority.objects.exists():
                raise ValidationError("A General Administrator already exists")
            company = Company.objects.create(code="PLATFORM")
            CompanySettings.objects.create(company=company, name="BrainStore Platform", legal_name="BrainStore Platform")
            administrator = User(company=company, username=username, work_email=email.lower(),
                                 last_name=last_name, is_superuser=True, must_change_password=False)
            administrator.set_unusable_password()
            administrator.save()
            validate_policy(administrator, password)
            set_password(administrator, password, must_change=False)
            PlatformOperatorGrant.bind_credentials(administrator)
            PlatformAuthority.objects.create(user_id=administrator.pk)
            from apps.audit.services import emit
            emit("ADMIN", "operateurs", "initialize", company=company, user=administrator,
                 security=True, label="General Administrator initialized")
            return administrator
