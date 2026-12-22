"""Explicit database selection shared by requests, services and workers."""
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, replace
import re
from uuid import UUID

from django.conf import settings


class TenantContextError(RuntimeError):
    """An operation has no safe company database selection."""


@dataclass(frozen=True)
class TenantScope:
    tenant_id: UUID | None
    slug: str
    database: str
    mode: str = "tenant"
    cache_epoch: int = 0

    def __post_init__(self):
        if isinstance(self.cache_epoch, bool) or not isinstance(self.cache_epoch, int) or self.cache_epoch < 0:
            raise TenantContextError("Invalid company cache epoch")
        if self.mode == "agency":
            try:expected=UUID(str(getattr(settings,"AGENCY_INSTALLATION_ID",getattr(settings,"NODE_ID",""))))
            except (ValueError,TypeError,AttributeError):raise TenantContextError("Installed agency identity required") from None
            slug=getattr(settings,"AGENCY_COMPANY_SLUG","") or "agency-setup"
            if not getattr(settings,"AGENCY_MODE",False) or self.tenant_id!=expected or self.database!="default" or self.slug!=slug:
                raise TenantContextError("Agency scope differs from this installed node")
        elif self.mode == "control":
            if getattr(settings,"AGENCY_MODE",False):raise TenantContextError("Agency nodes have no platform database")
            if (self.tenant_id, self.slug, self.database) != (None, "", "default"):
                raise TenantContextError("Invalid control database scope")
        elif self.mode == "tenant":
            if not isinstance(self.tenant_id, UUID):
                raise TenantContextError("Company identifier must be a UUID")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", self.slug):
                raise TenantContextError("Invalid company URL slug")
            if self.database == "default" or not re.fullmatch(r"tenant_[a-zA-Z0-9_]+", self.database):
                raise TenantContextError("Invalid company database alias")
        else:
            raise TenantContextError("Unknown database scope mode")

    @classmethod
    def agency(cls):
        try:node=UUID(str(getattr(settings,"AGENCY_INSTALLATION_ID",getattr(settings,"NODE_ID",""))))
        except (ValueError,TypeError,AttributeError):raise TenantContextError("Installed agency identity required") from None
        return cls(node,getattr(settings,"AGENCY_COMPANY_SLUG","") or "agency-setup","default",mode="agency",cache_epoch=getattr(settings,"AGENCY_CACHE_EPOCH",0))

    @classmethod
    def control(cls):
        return cls(None, "", "default", mode="control")


_scope = ContextVar("brainstore_tenant_scope", default=None)


def current_scope():
    return _scope.get()


@contextmanager
def tenant_scope(scope):
    if not isinstance(scope, TenantScope):
        raise TenantContextError("An explicit TenantScope is required")
    token = _scope.set(scope)
    try:
        yield scope
    finally:
        _scope.reset(token)


def database_alias():
    scope = current_scope()
    if scope is not None:
        return scope.database
    if getattr(settings, "SAAS_ENABLED", False) or getattr(settings,"AGENCY_MODE",False):
        raise TenantContextError("Select a company or control scope before database access")
    return "default"


def set_cache_epoch(epoch):
    scope = current_scope()
    if scope is None or scope.mode not in {"tenant","agency"}:
        raise TenantContextError("Select a company before cache maintenance")
    updated = replace(scope, cache_epoch=epoch)
    _scope.set(updated)
    return updated
