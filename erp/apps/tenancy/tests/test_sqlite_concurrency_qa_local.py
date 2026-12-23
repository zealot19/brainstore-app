"""QA-LOCAL-20261223-A DEF-006: concurrent SQLite writers wait for the lock instead of failing with HTTP 500."""
import sqlite3
import threading

from apps.tenancy.infrastructure import connection_defaults


def test_company_sqlite_connections_use_immediate_transactions():
    value = connection_defaults({"ENGINE": "django.db.backends.sqlite3", "NAME": "x.sqlite3", "OPTIONS": {"timeout": 20}})
    assert value["OPTIONS"] == {"timeout": 20, "transaction_mode": "IMMEDIATE"}
    postgres = connection_defaults({"ENGINE": "django.db.backends.postgresql", "NAME": "x"})
    assert "transaction_mode" not in postgres["OPTIONS"]


def test_immediate_writers_serialize_where_deferred_writers_fail(tmp_path):
    path = tmp_path / "seats.sqlite3"
    with sqlite3.connect(path) as setup:
        setup.execute("CREATE TABLE seat (n INTEGER)")

    def run(mode):
        errors, barrier = [], threading.Barrier(2)

        def sell():
            connection = sqlite3.connect(path, timeout=5, isolation_level=None)
            try:
                connection.execute(f"BEGIN {mode}")
                connection.execute("SELECT COUNT(*) FROM seat").fetchone()  # read before writing, like a sale
                barrier.wait(timeout=2) if mode == "DEFERRED" else None
                connection.execute("INSERT INTO seat VALUES (1)")
                connection.execute("COMMIT")
            except sqlite3.OperationalError as error:
                errors.append(str(error))
                connection.execute("ROLLBACK")
            finally:
                connection.close()

        threads = [threading.Thread(target=sell) for _ in range(2)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        return errors

    assert run("DEFERRED")  # the old behaviour: one writer gets "database is locked"
    assert run("IMMEDIATE") == []
