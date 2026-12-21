"""Django-compatible transactions bound to the selected company database.

Application services import this module as ``transaction``. Django internals and
historical migrations continue to use Django's own connection management.
"""
from contextlib import ContextDecorator
from functools import wraps

from django.conf import settings
from django.db import connections, transaction as django_transaction

from .context import TenantContextError, current_scope, database_alias, tenant_scope


def _alias(using=None):
    selected = database_alias()
    if using is not None:
        if getattr(settings, "SAAS_ENABLED", False) and using != selected:
            raise TenantContextError("Transaction database differs from the active scope")
        return using
    return selected


class Atomic(ContextDecorator):
    def __init__(self, using=None, savepoint=True, durable=False):
        self.using, self.savepoint, self.durable = using, savepoint, durable
        self._blocks = []

    def _recreate_cm(self):
        return type(self)(self.using, self.savepoint, self.durable)

    def __enter__(self):
        block = django_transaction.atomic(
            using=_alias(self.using), savepoint=self.savepoint, durable=self.durable
        )
        result = block.__enter__()
        self._blocks.append(block)
        return result

    def __exit__(self, exc_type, exc_value, traceback):
        return self._blocks.pop().__exit__(exc_type, exc_value, traceback)


def atomic(using=None, savepoint=True, durable=False):
    if callable(using):
        return Atomic(savepoint=savepoint, durable=durable)(using)
    return Atomic(using, savepoint, durable)


def on_commit(func, using=None, robust=False):
    alias = _alias(using)
    origin = current_scope()
    @wraps(func)
    def callback():
        if origin is None:
            return func()
        with tenant_scope(origin):
            return func()
    return django_transaction.on_commit(callback, using=alias, robust=robust)


class _ConnectionProxy:
    def __getattr__(self, name):
        return getattr(connections[database_alias()], name)


connection = _ConnectionProxy()
