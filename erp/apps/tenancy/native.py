"""Native snapshots and deterministic inventories; no ORM-filtered database dump."""
import base64
from datetime import date, datetime, time, timedelta
from decimal import Decimal
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import uuid

from django.apps import apps
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import connections
from django.db.models import FileField


def canonical(value):
    if isinstance(value, (bytes, bytearray, memoryview)):
        return {"binary": base64.b64encode(bytes(value)).decode()}
    if isinstance(value, (date, datetime, time, timedelta, Decimal, uuid.UUID)):
        return {"type": type(value).__name__, "value": str(value)}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {key: canonical(item) for key, item in value.items()}
    return value


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def tables(connection, vendor):
    with_cursor = connection.cursor()
    try:
        if vendor == "sqlite":
            with_cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")
        else:
            with_cursor.execute("SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename")
        return [row[0] for row in with_cursor.fetchall()]
    finally:
        with_cursor.close()


def quote(name):
    return '"'+name.replace('"', '""')+'"'


def inventory(connection, vendor, *, exclude_rows=None):
    result = {}
    for table in tables(connection, vendor):
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT * FROM "+quote(table))
            columns = [item[0] for item in cursor.description]
            raw_rows = cursor.fetchall()
            if exclude_rows and table in exclude_rows:
                column, identifiers = exclude_rows[table]
                position = columns.index(column)
                def identity(value):
                    try:return str(uuid.UUID(str(value)))
                    except (ValueError,TypeError,AttributeError):return str(value)
                raw_rows = [row for row in raw_rows if identity(row[position]) not in identifiers]
            rows = sorted(json_bytes(canonical(row)) for row in raw_rows)
            digest = hashlib.sha256()
            for row in rows:
                digest.update(len(row).to_bytes(8, "big")); digest.update(row)
            result[table] = {"columns": columns, "rows": len(rows), "sha256": digest.hexdigest()}
        finally:
            cursor.close()
    return result


def referenced_files(connection, vendor):
    present = set(tables(connection, vendor))
    names = set()
    for model in apps.get_models():
        if model._meta.db_table not in present:
            continue
        fields = [field for field in model._meta.concrete_fields if isinstance(field, FileField)]
        for field in fields:
            cursor = connection.cursor()
            try:
                cursor.execute("SELECT "+quote(field.column)+" FROM "+quote(model._meta.db_table))
                names.update(row[0] for row in cursor.fetchall() if row[0])
            finally:
                cursor.close()
    return sorted(names)


def executable(kind):
    configured = getattr(settings, "SAAS_"+kind.upper(), "")
    found = str(configured) if configured else shutil.which(kind)
    if not found or not Path(found).is_file():
        raise ValidationError("Configure the native PostgreSQL "+kind+" executable")
    return found


def postgres_environment(definition, directory):
    password_file = Path(directory)/"pgpass"
    def escape(value):
        return str(value).replace("\\", "\\\\").replace(":", "\\:")
    values = [definition.get("HOST") or "localhost", definition.get("PORT") or "5432",
              definition["NAME"], definition["USER"], definition.get("PASSWORD", "")]
    password_file.write_text(":".join(escape(value) for value in values)+"\n")
    password_file.chmod(0o600)
    environment = {key: value for key, value in os.environ.items() if not key.startswith("PG")}
    environment["PGPASSFILE"] = str(password_file)
    options = definition.get("OPTIONS", {})
    for option in ("sslmode", "sslrootcert", "sslcert", "sslkey"):
        if option in options:
            environment["PG"+option.upper()] = str(options[option])
    environment.setdefault("PGSSLMODE", "require")
    return environment


def pg_arguments(definition):
    return ["--host", str(definition.get("HOST") or "localhost"), "--port", str(definition.get("PORT") or "5432"),
            "--username", definition["USER"], "--dbname", definition["NAME"], "--no-password"]


def capture_database(alias, directory):
    connection = connections[alias]
    connection.ensure_connection()
    if connection.in_atomic_block:
        raise ValidationError("Run native capture outside an existing transaction")
    directory = Path(directory)
    if connection.vendor == "sqlite":
        filename = directory/"database.sqlite3"
        # The backup API obtains a coherent SQLite snapshot, including WAL.
        with sqlite3.connect(filename) as target:
            connection.connection.backup(target)
            report = inventory(target, "sqlite")
            files = referenced_files(target, "sqlite")
        filename.chmod(0o600)
        return filename, report, files
    if connection.vendor != "postgresql":
        raise ValidationError("Unsupported native database engine")
    from . import db
    filename = directory/"database.pgdump"
    with db.atomic():
        with connection.cursor() as cursor:
            cursor.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
            cursor.execute("SELECT pg_export_snapshot()")
            snapshot = cursor.fetchone()[0]
        arguments = [executable("pg_dump"), "--format=custom", "--no-owner", "--no-acl", "--file", str(filename),
                     "--snapshot", snapshot]+pg_arguments(connection.settings_dict)
        result = subprocess.run(arguments, env=postgres_environment(connection.settings_dict, directory),
                                capture_output=True, timeout=900)
        if result.returncode:
            raise ValidationError("Native PostgreSQL capture failed; check the private server configuration")
        report = inventory(connection, "postgresql")
        files = referenced_files(connection, "postgresql")
    filename.chmod(0o600)
    return filename, report, files
