"""Fail closed for operational ORM access without an explicit company."""
from django.conf import settings

from .context import TenantContextError, current_scope, database_alias

# Schema dependencies include technical account/company tables. Runtime access
# is narrower: shared core also contains operational objects.
CONTROL_CORE_MODELS = frozenset({"company", "companysettings", "companysettingsversion", "branch", "notification"})
CONTROL_APPS = frozenset({"tenancy", "core", "iam", "auth", "contenttypes", "sessions", "audit", "plateforme"})


class TenantRouter:
    def _route(self, model, **hints):
        if model._meta.app_label == "tenancy":
            if getattr(settings,"AGENCY_MODE",False):raise TenantContextError("Agency nodes cannot access central platform metadata")
            return "default"
        if not getattr(settings, "SAAS_ENABLED", False) and not getattr(settings,"AGENCY_MODE",False) and current_scope() is None:
            return None
        alias = database_alias()
        scope = current_scope()
        if scope.mode == "control" and (
            model._meta.app_label not in CONTROL_APPS
            or (model._meta.app_label == "core" and model._meta.model_name not in CONTROL_CORE_MODELS)
        ):
            raise TenantContextError("Operational models cannot use the control database")
        instance = hints.get("instance")
        previous = getattr(getattr(instance, "_state", None), "db", None)
        if previous is not None and previous != alias:
            raise TenantContextError("Object belongs to a different database scope")
        return alias

    db_for_read = _route
    db_for_write = _route

    def allow_relation(self, obj1, obj2, **hints):
        if not getattr(settings, "SAAS_ENABLED", False) and not getattr(settings,"AGENCY_MODE",False) and current_scope() is None:
            return None
        first, second = obj1._state.db, obj2._state.db
        if first is not None and second is not None:
            return first == second
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        if getattr(settings,"AGENCY_MODE",False):
            return db=="default" and app_label!="tenancy"
        if app_label == "tenancy":
            return db == "default"
        if not getattr(settings, "SAAS_ENABLED", False) and not getattr(settings,"AGENCY_MODE",False) and current_scope() is None:
            return None
        if db == "default":
            # Branch.site is a historical FK. Keep its empty technical target
            # in the control schema; runtime replication remains tenant-only.
            if app_label == "sync":
                return model_name == "site"
            return app_label in CONTROL_APPS
        return db.startswith("tenant_")
