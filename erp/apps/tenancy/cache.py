"""Namespace shared cache entries by immutable company identity."""
from .context import current_scope, database_alias


def tenant_cache_key(key, key_prefix, version):
    scope = current_scope()
    database_alias()  # In SaaS mode a missing scope must fail closed.
    namespace = str(scope.tenant_id) if scope and scope.mode == "tenant" else "control"
    return f"{key_prefix}:{version}:{namespace}:{key}"
