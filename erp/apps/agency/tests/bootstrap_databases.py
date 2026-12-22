"""Disposable targets for initial agency download; no existing company database."""
import json
import os
from pathlib import Path
import secrets
import uuid
import pytest


@pytest.fixture(params=["schema-only-sqlite","migrated-sqlite","migrated-postgres"])
def agency_database(request,tmp_path):
    if request.param!="migrated-postgres":
        yield {"ENGINE":"django.db.backends.sqlite3","NAME":str(tmp_path/"local-node"/"local.sqlite3")},request.param!="schema-only-sqlite"
        return
    configuration=os.environ.get("BRAINSTORE_SAAS_PG_TEST_CONFIG")
    if not configuration:pytest.skip("Dedicated disposable PostgreSQL agency target not configured")
    import psycopg
    from psycopg import sql
    admin=json.loads(Path(configuration).read_text())
    name="agency_bootstrap_"+uuid.uuid4().hex
    password=secrets.token_urlsafe(32)
    connection=dict(dbname="postgres",user=admin["USER"],password=admin["PASSWORD"],host=admin["HOST"],port=admin["PORT"],autocommit=True)
    with psycopg.connect(**connection) as control:
        control.execute(sql.SQL("CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD {}").format(sql.Identifier(name),sql.Literal(password)))
        try:
            control.execute(sql.SQL("CREATE DATABASE {} OWNER {} TEMPLATE template0").format(sql.Identifier(name),sql.Identifier(name)))
            control.execute(sql.SQL("REVOKE ALL ON DATABASE {} FROM PUBLIC").format(sql.Identifier(name)))
        except Exception:
            control.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(name)))
            raise
    try:
        yield {"ENGINE":"django.db.backends.postgresql","NAME":name,"USER":name,"PASSWORD":password,
               "HOST":admin["HOST"],"PORT":admin["PORT"],"OPTIONS":{"sslmode":"disable"}},True
    finally:
        with psycopg.connect(**connection) as control:
            control.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname=%s AND pid<>pg_backend_pid()",[name])
            control.execute(sql.SQL("DROP DATABASE {}").format(sql.Identifier(name)))
            control.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(name)))
