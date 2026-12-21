"""Actual PostgreSQL legacy inspection refuses writes without changing the source."""
import os
from pathlib import Path
import subprocess
import sys
import textwrap
import pytest

ERP=Path(__file__).resolve().parents[3]


def test_real_postgres_legacy_inspection_is_repeatable_read_and_read_only():
    if not os.environ.get("BRAINSTORE_SAAS_PG_TEST_CONFIG"):
        pytest.skip("Dedicated disposable PostgreSQL server not configured")
    script = textwrap.dedent(r"""
        import django,json,uuid,secrets
        from pathlib import Path
        django.setup()
        import psycopg
        from psycopg import sql
        from django.db import connections,DatabaseError
        from apps.tenancy.infrastructure import install_connection
        from apps.tenancy.migration import readonly_source
        admin=json.loads(Path(__import__('os').environ['BRAINSTORE_SAAS_PG_TEST_CONFIG']).read_text())
        name='legacy_readonly_'+uuid.uuid4().hex
        password=secrets.token_urlsafe(32)
        with psycopg.connect(dbname='postgres',user=admin['USER'],password=admin['PASSWORD'],host=admin['HOST'],port=admin['PORT'],autocommit=True) as c:
         c.execute(sql.SQL('CREATE ROLE {} LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD {}').format(sql.Identifier(name),sql.Literal(password)))
         c.execute(sql.SQL('CREATE DATABASE {} OWNER {} TEMPLATE template0').format(sql.Identifier(name),sql.Identifier(name)))
         c.execute(sql.SQL('REVOKE ALL ON DATABASE {} FROM PUBLIC').format(sql.Identifier(name)))
        config=dict(ENGINE='django.db.backends.postgresql',NAME=name,USER=name,PASSWORD=password,HOST=admin['HOST'],PORT=admin['PORT'],OPTIONS={'sslmode':'disable'})
        alias='legacy_'+uuid.uuid4().hex
        install_connection(alias,config)
        with connections[alias].cursor() as cursor:
         cursor.execute('CREATE TABLE proof (id integer PRIMARY KEY)')
         cursor.execute('INSERT INTO proof VALUES (1)')
        try:
         with readonly_source(alias) as source:
          with source.cursor() as cursor:
           cursor.execute('SHOW transaction_read_only');assert cursor.fetchone()[0]=='on'
           cursor.execute('SHOW transaction_isolation');assert cursor.fetchone()[0]=='repeatable read'
           cursor.execute('DELETE FROM proof')
        except DatabaseError:pass
        else:raise AssertionError('Legacy PostgreSQL source allowed a write')
        with connections[alias].cursor() as cursor:
         cursor.execute('SELECT count(*) FROM proof');assert cursor.fetchone()[0]==1
         cursor.execute('SHOW transaction_read_only');assert cursor.fetchone()[0]=='off'
        connections[alias].close()
        print('PASS: PostgreSQL legacy inspection is repeatable-read/read-only, refuses writes, preserves rows and restores normal connection state')
    """)
    environment=dict(os.environ,DJANGO_SETTINGS_MODULE="config.settings.test",PYTHONPATH=str(ERP),PYTHONDONTWRITEBYTECODE="1")
    result=subprocess.run([sys.executable,"-c",script],cwd=ERP,env=environment,capture_output=True,text=True,timeout=60)
    assert result.returncode==0,result.stdout[-1000:]+result.stderr[-3000:]
