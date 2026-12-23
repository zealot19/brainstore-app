"""Private connection manifests and physical company database infrastructure."""
from copy import deepcopy
import json
import os
from pathlib import Path
import secrets
import stat
import uuid

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.db import connections

from .context import TenantContextError, TenantScope, tenant_scope


def _private_root(setting):
    value = getattr(settings, setting, None)
    if not value:
        raise ImproperlyConfigured(f"{setting} must be configured")
    root = Path(value).resolve()
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    if os.name != "nt" and stat.S_IMODE(root.stat().st_mode) & 0o077:
        raise ImproperlyConfigured(f"{setting} must be private to the service account")
    return root


def _manifest_path(tenant):
    return _private_root("TENANT_CONFIG_ROOT") / f"{tenant.pk.hex}.json"


def connection_defaults(definition):
    result = {"ATOMIC_REQUESTS": False, "AUTOCOMMIT": True, "CONN_MAX_AGE": 60,
              "CONN_HEALTH_CHECKS": True, "OPTIONS": {}, "TIME_ZONE": None,
              "USER": "", "PASSWORD": "", "HOST": "", "PORT": "",
              "TEST": {"CHARSET": None, "COLLATION": None, "MIGRATE": True, "MIRROR": None, "NAME": None}}
    result.update(deepcopy(definition))
    if result["ENGINE"] == "django.db.backends.sqlite3":
        # Two deferred writers deadlock on the lock upgrade and one fails at once
        # ("database is locked"); immediate transactions queue on the busy timeout.
        result["OPTIONS"] = {"timeout": 20, "transaction_mode": "IMMEDIATE", **result["OPTIONS"]}
    return result


def install_connection(alias, definition):
    value = connection_defaults(definition)
    if alias in connections.databases:
        existing = connections.databases[alias]
        for name in ("ENGINE", "NAME", "USER", "PASSWORD", "HOST", "PORT"):
            if str(existing.get(name, "")) != str(value.get(name, "")):
                raise TenantContextError("A registered company database definition cannot change in place")
    else:
        connections.databases[alias] = value
    return alias


def read_manifest(tenant):
    path = _manifest_path(tenant)
    if path.is_symlink() or not path.is_file():
        raise TenantContextError("Company connection has not been provisioned")
    if os.name != "nt" and stat.S_IMODE(path.stat().st_mode) & 0o077:
        raise TenantContextError("Company connection file permissions are unsafe")
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        raise TenantContextError("Company connection file is unavailable")
    if (record.get("version") != 1 or record.get("tenant_id") != str(tenant.pk)
            or record.get("company_id") != str(tenant.company_id)
            or record.get("alias") != tenant.database_alias):
        raise TenantContextError("Company connection identity mismatch")
    return record


def _provisioner():
    result = getattr(settings, "TENANT_POSTGRES_PROVISIONING", None)
    if not result or not result.get("USER"):
        raise ImproperlyConfigured("Configure a separate privileged PostgreSQL provisioning connection")
    return result


def _new_record(tenant):
    default = connections.databases["default"]
    if default["ENGINE"] == "django.db.backends.sqlite3":
        if not getattr(settings, "SAAS_ALLOW_SQLITE", False):
            raise ImproperlyConfigured("SQLite company provisioning is for explicitly enabled local/test use")
        database = _private_root("TENANT_DATABASE_ROOT") / f"{tenant.pk.hex}.sqlite3"
        if database.exists():
            raise TenantContextError("Refusing to adopt an existing unclaimed database file")
        definition = {"ENGINE": "django.db.backends.sqlite3", "NAME": str(database), "OPTIONS": {"timeout": 20}}
    elif default["ENGINE"] == "django.db.backends.postgresql":
        admin = _provisioner()
        definition = {"ENGINE": default["ENGINE"], "NAME": f"bs_t_{tenant.pk.hex}",
                      "USER": f"bs_t_{tenant.pk.hex}", "PASSWORD": secrets.token_urlsafe(32),
                      "HOST": admin.get("HOST", "localhost"), "PORT": admin.get("PORT", "5432"),
                      "OPTIONS": deepcopy(admin.get("OPTIONS", {}))}
    else:
        raise ImproperlyConfigured("Unsupported company database engine")
    return {"version": 1, "tenant_id": str(tenant.pk), "company_id": str(tenant.company_id),
            "alias": tenant.database_alias, "connection": definition}


def ensure_manifest(tenant):
    path = _manifest_path(tenant)
    if path.exists():
        return read_manifest(tenant)
    record = _new_record(tenant)
    temporary = path.with_name(path.name + "." + secrets.token_hex(8) + ".tmp")
    try:
        with os.fdopen(os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as stream:
            json.dump(record, stream)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            # Atomic publish without replacing another worker's credentials.
            os.link(temporary, path)
            if os.name != "nt":
                directory = os.open(path.parent, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
                try:
                    os.fsync(directory)
                finally:
                    os.close(directory)
        except FileExistsError:
            pass
    finally:
        temporary.unlink(missing_ok=True)
    return read_manifest(tenant)


def _pg_connect(configuration, database=None):
    import psycopg
    values = {"dbname": database or configuration.get("NAME", "postgres"),
              "user": configuration["USER"], "password": configuration.get("PASSWORD", ""),
              "host": configuration.get("HOST", "localhost"), "port": configuration.get("PORT", "5432"),
              "connect_timeout": 10, "autocommit": True}
    values.update(configuration.get("OPTIONS", {}))
    return psycopg.connect(**values)


def ensure_company_database(tenant):
    record = ensure_manifest(tenant)
    definition = record["connection"]
    if definition["ENGINE"] == "django.db.backends.sqlite3":
        try:
            os.close(os.open(definition["NAME"], os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
        except FileExistsError:
            pass
    else:
        from psycopg import sql
        admin = _provisioner()
        with _pg_connect(admin) as connection:
            role = definition["USER"]
            flags = connection.execute("SELECT rolsuper,rolcreatedb,rolcreaterole,rolreplication,rolbypassrls FROM pg_roles WHERE rolname=%s", [role]).fetchone()
            if flags is None:
                connection.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD {}").format(sql.Identifier(role), sql.Literal(definition["PASSWORD"])))
            elif any(flags):
                raise TenantContextError("Company database role has excessive privileges")
            if connection.execute("SELECT 1 FROM pg_auth_members WHERE member=(SELECT oid FROM pg_roles WHERE rolname=%s)", [role]).fetchone():
                raise TenantContextError("Company database role must not inherit other roles")
            owner = connection.execute("SELECT pg_get_userbyid(datdba) FROM pg_database WHERE datname=%s", [definition["NAME"]]).fetchone()
            if owner is None:
                connection.execute(sql.SQL("CREATE DATABASE {} OWNER {} ENCODING 'UTF8' TEMPLATE template0").format(sql.Identifier(definition["NAME"]), sql.Identifier(admin["USER"])))
            elif owner[0] != admin["USER"]:
                raise TenantContextError("Refusing to adopt a database owned by another provisioner")
            connection.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(sql.Identifier(definition["NAME"])))
            connection.execute(sql.SQL("GRANT CONNECT,TEMPORARY ON DATABASE {} TO {}").format(sql.Identifier(definition["NAME"]), sql.Identifier(role)))
    install_connection(tenant.database_alias, definition)
    return record


def migrate_company_schema(tenant, record):
    definition = record["connection"]
    alias = tenant.database_alias
    if definition["ENGINE"] == "django.db.backends.postgresql":
        privileged = deepcopy(definition)
        admin = _provisioner()
        privileged.update({"USER": admin["USER"], "PASSWORD": admin.get("PASSWORD", "")})
        alias += "__schema"
        install_connection(alias, privileged)
    database = connections[alias]
    if "core_company" in database.introspection.table_names():
        with database.cursor() as cursor:
            cursor.execute("SELECT id FROM core_company LIMIT 2")
            rows = cursor.fetchall()
        try:
            identities = [uuid.UUID(str(row[0])) for row in rows]
        except (ValueError, TypeError, AttributeError):
            raise TenantContextError("Existing company database identity is invalid") from None
        if identities and identities != [tenant.company_id]:
            raise TenantContextError("Refusing to migrate a different company's database")
    with tenant_scope(TenantScope(tenant.pk, tenant.slug, alias)):
        call_command("migrate", database=alias, interactive=False, verbosity=0)
    if definition["ENGINE"] == "django.db.backends.postgresql":
        from psycopg import sql
        with _pg_connect(_provisioner(), database=definition["NAME"]) as connection:
            connection.execute("REVOKE ALL ON SCHEMA public FROM PUBLIC")
            role = sql.Identifier(definition["USER"])
            connection.execute(sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(role))
            connection.execute(sql.SQL("GRANT SELECT,INSERT,UPDATE,DELETE ON ALL TABLES IN SCHEMA public TO {}").format(role))
            connection.execute(sql.SQL("GRANT USAGE,SELECT,UPDATE ON ALL SEQUENCES IN SCHEMA public TO {}").format(role))
            connection.execute(sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT,INSERT,UPDATE,DELETE ON TABLES TO {}").format(role))
            connection.execute(sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE,SELECT,UPDATE ON SEQUENCES TO {}").format(role))
    return record
