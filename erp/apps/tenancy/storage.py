"""Default storage resolves company roots at access time, never at import time."""
from pathlib import Path
from urllib.parse import quote

from django.conf import settings
from django.core.exceptions import SuspiciousFileOperation
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible

from .context import current_scope, database_alias
from .urls import scoped_url


def _root(setting):
    database_alias()  # Missing scope must not expose the shared directory.
    root = Path(getattr(settings, setting)).resolve()
    scope = current_scope()
    if scope is None:
        return root
    if scope.mode == "control":
        return root / "control"
    return root / "tenants" / scope.tenant_id.hex


def media_root():
    return _root("MEDIA_ROOT")


def backup_root():
    return _root("BACKUP_ROOT")


def log_root():
    return _root("LOG_ROOT")


def private_path(root, name):
    value = str(name)
    relative = Path(value)
    if (relative.is_absolute() or "\\" in value or ":" in value or "\x00" in value
            or ".." in relative.parts):
        raise SuspiciousFileOperation("Invalid private file name")
    root = Path(root).resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise SuspiciousFileOperation("Private file is outside the company directory")
    return path


@deconstructible(path="apps.tenancy.storage.TenantFileSystemStorage")
class TenantFileSystemStorage(FileSystemStorage):
    @property
    def base_location(self):
        return str(media_root())

    @property
    def location(self):
        return str(media_root())

    @property
    def file_permissions_mode(self):
        if current_scope() is not None:
            return 0o600
        return self._value_or_setting(self._file_permissions_mode, settings.FILE_UPLOAD_PERMISSIONS)

    @property
    def directory_permissions_mode(self):
        if current_scope() is not None:
            return 0o700
        return self._value_or_setting(self._directory_permissions_mode, settings.FILE_UPLOAD_DIRECTORY_PERMISSIONS)

    def path(self, name):
        if current_scope() is None and not getattr(settings, "SAAS_ENABLED", False):
            return super().path(name)
        return str(private_path(media_root(), name))

    def url(self, name):
        database_alias()
        scope = current_scope()
        if scope is None:
            return super().url(name)
        if scope.mode == "control":
            raise ValueError("Control files have no public URL")
        private_path(media_root(), name)
        return scoped_url("/fichiers/"+quote(str(name), safe="/"))
