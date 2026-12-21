"""Restore only into a newly created isolated destination, then reconcile it.

This offline operation requires the legitimate company recovery file. It never
registers a web tenant, changes a live connection or activates restored sessions.
"""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import secrets
import sqlite3
import stat
import subprocess
import uuid
import zipfile

from cryptography.fernet import Fernet
from django.conf import settings
from django.core.exceptions import ValidationError

from apps.plateforme.services import archive
from .native import inventory, json_bytes, executable, postgres_environment, pg_arguments
from .storage import private_path


def _keys(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValidationError("Legitimate company recovery file required")
    if os.name != "nt" and stat.S_IMODE(path.stat().st_mode)&0o077:
        raise ValidationError("Recovery file must be private to its owner")
    try:
        record = json.loads(path.read_bytes())
        if record["format"] != "brainstore-company-keys/1":
            raise ValueError
        uuid.UUID(record["tenant_id"])
        for values in record["keys"].values():
            Fernet(values["field"].encode())
            if len(base64.urlsafe_b64decode(values["backup"])) != 32:
                raise ValueError
        return record
    except (ValueError, KeyError, TypeError):
        raise ValidationError("Invalid company recovery material") from None


def _pg_restore(source, destination, provisioner):
    """Create a new random restricted database; never accept a live DB name."""
    import psycopg
    from psycopg import sql
    from .infrastructure import _pg_connect
    name = "bs_verify_"+uuid.uuid4().hex
    password = secrets.token_urlsafe(32)
    definition = {"ENGINE": "django.db.backends.postgresql", "NAME": name, "USER": name,
        "PASSWORD": password, "HOST": provisioner.get("HOST", "localhost"),
        "PORT": provisioner.get("PORT", "5432"), "OPTIONS": provisioner.get("OPTIONS", {})}
    with _pg_connect(provisioner) as admin:
        admin.execute(sql.SQL("CREATE ROLE {} LOGIN PASSWORD {} NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS NOINHERIT").format(sql.Identifier(name), sql.Literal(password)))
        admin.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(sql.Identifier(name), sql.Identifier(name)))
        admin.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(sql.Identifier(name)))
    credentials = destination/"isolated-connection.json"
    with credentials.open("x") as stream:
        credentials.chmod(0o600); json.dump(definition, stream)
    arguments = [executable("pg_restore"), "--no-owner", "--no-acl", "--exit-on-error", "--single-transaction"]
    result = subprocess.run(arguments+pg_arguments(definition)+[str(source)],
        env=postgres_environment(definition, destination), capture_output=True, timeout=900)
    if result.returncode:
        raise ValidationError("Native PostgreSQL isolated restore failed")
    connection = _pg_connect(definition)
    # Match Django's native PostgreSQL JSON and UTC adapters for exact digests.
    from psycopg.types.json import set_json_loads
    set_json_loads(lambda value: value.decode() if isinstance(value, bytes) else value, context=connection)
    connection.execute("SET TIME ZONE 'UTC'")
    return connection


def verify_company_export(path, destination, *, recovery_file, postgres=None):
    destination = Path(destination)
    # Refuse before reading the archive: no supplied path can replace live data.
    if destination.exists() or destination.is_symlink():
        raise FileExistsError("Choose a new isolated recovery directory")
    recovery = _keys(recovery_file)
    outer, payload = archive.unpack(Path(path).read_bytes(), recovery=recovery)
    if outer.get("kind") != "COMPANY":
        raise ValidationError("A complete company export is required")
    limit = getattr(settings, "SAAS_EXPORT_MAX_BYTES", 512*1024*1024)
    with zipfile.ZipFile(io.BytesIO(payload)) as package:
        names = package.namelist()
        if len(names) != len(set(names)) or len(names) > 100000:
            raise ValidationError("Duplicate or excessive package members")
        if sum(item.file_size for item in package.infolist()) > limit+16*1024*1024:
            raise ValidationError("Company recovery package exceeds the configured limit")
        manifest = json.loads(package.read("manifest.json"))
        if (manifest.get("format") != "brainstore-company-export/1" or manifest.get("tenant_id") != recovery["tenant_id"]
                or manifest.get("company_id") != outer.get("company_id")
                or set(names) != set(manifest.get("files", {}))|{"manifest.json"}
                or manifest.get("database") not in {"database.sqlite3", "database.pgdump"}):
            raise ValidationError("Company export identity or file inventory differs")
        for name in names:
            private_path(destination, name)
        destination.mkdir(parents=True, mode=0o700)
        for name in names:
            value = package.read(name)
            if name != "manifest.json":
                expected = manifest["files"][name]
                if len(value) != expected["bytes"] or hashlib.sha256(value).hexdigest() != expected["sha256"]:
                    raise ValidationError("Export file checksum differs")
            target = private_path(destination, name)
            target.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
            with target.open("xb") as stream:
                target.chmod(0o600); stream.write(value)
    if manifest["database"] == "database.sqlite3":
        connection = sqlite3.connect(destination/"database.sqlite3")
        vendor = "sqlite"
        if connection.execute("PRAGMA integrity_check").fetchone()[0] != "ok" or connection.execute("PRAGMA foreign_key_check").fetchall():
            connection.close()
            raise ValidationError("Restored company database failed integrity verification")
    else:
        if not postgres:
            raise ValidationError("Provide a dedicated PostgreSQL verifier configuration")
        connection = _pg_restore(destination/"database.pgdump", destination, postgres)
        vendor = "postgresql"
    try:
        actual = inventory(connection, vendor)
        expected = json.loads((destination/"database-inventory.json").read_bytes())
        if actual != expected:
            raise ValidationError("Restored company rows differ from the capture inventory")
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT id FROM core_company")
            identities = [str(uuid.UUID(str(row[0]))) for row in cursor.fetchall()]
        finally:
            cursor.close()
        if identities != [manifest["company_id"]] or any(name.startswith("tenancy_") for name in actual):
            raise ValidationError("Restored database is not exactly one operational company")
    finally:
        connection.close()
    report = {"verified": True, "company_id": manifest["company_id"], "tenant_id": manifest["tenant_id"],
        "captured_at": manifest["captured_at"], "completeness": manifest["completeness"],
        "tables": actual, "state": "ISOLATED_DO_NOT_LAUNCH", "session_invalidation_required": True,
        "note": "Verified native state; activation requires a separate authorized recovery procedure."}
    (destination/"verification.json").write_bytes(json_bytes(report))
    (destination/"verification.json").chmod(0o600)
    return report
