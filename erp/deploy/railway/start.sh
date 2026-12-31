#!/bin/sh
# Railway: the whole platform in one service, with one volume and the Railway
# PostgreSQL service. Web, worker, scheduler and Transvia share the volume,
# which Railway cannot share between separate services.
#
# Secrets are generated on the first start and kept in <volume>/.secrets, so
# nobody has to type them anywhere. Variables set on the service win.
set -eu
umask 077

: "${PGHOST:?Reference the Railway PostgreSQL variables PGHOST, PGPORT, PGUSER and PGPASSWORD}"
: "${PGPASSWORD:?Reference the Railway PostgreSQL variable PGPASSWORD}"

data="${RAILWAY_VOLUME_MOUNT_PATH:-/data}"
mkdir -p "$data/.secrets"
chmod 700 "$data" "$data/.secrets"
secret() {
    [ -s "$data/.secrets/$1" ] || python -c 'import secrets; print(secrets.token_hex(32))' > "$data/.secrets/$1"
    cat "$data/.secrets/$1"
}
# Encryption keys are 32 random bytes, URL-safe base64 (Fernet format).
key() {
    [ -s "$data/.secrets/$1" ] || python -c 'import base64, os; print(base64.urlsafe_b64encode(os.urandom(32)).decode())' > "$data/.secrets/$1"
    cat "$data/.secrets/$1"
}
export DJANGO_SECRET_KEY="${DJANGO_SECRET_KEY:-$(secret django_secret_key)}"
export LICENCE_SECRET="${LICENCE_SECRET:-$(secret licence_secret)}"
export FIELD_ENCRYPTION_KEY="${FIELD_ENCRYPTION_KEY:-$(key field_key)}"
export BACKUP_ENCRYPTION_KEY="${BACKUP_ENCRYPTION_KEY:-$(key backup_key)}"
control_pw=$(secret control_db_password)
provision_pw=$(secret provision_db_password)

# Same accounts as docker/initdb: the control owner and the provisioner, neither
# a superuser. Passwords are re-applied at each start so they always match.
PGDATABASE="${PGDATABASE:-railway}" PGSSLMODE="${PGSSLMODE:-prefer}" \
psql -v ON_ERROR_STOP=1 -q -v control_pw="$control_pw" -v provision_pw="$provision_pw" <<'SQL'
SELECT 'CREATE ROLE brainstore_control LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE'
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'brainstore_control')\gexec
SELECT format('ALTER ROLE brainstore_control PASSWORD %L', :'control_pw')\gexec
SELECT 'CREATE DATABASE brainstore_control OWNER brainstore_control ENCODING ''UTF8'' TEMPLATE template0'
 WHERE NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'brainstore_control')\gexec
REVOKE ALL ON DATABASE brainstore_control FROM PUBLIC;
SELECT 'CREATE ROLE brainstore_provisioner LOGIN NOSUPERUSER CREATEDB CREATEROLE'
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'brainstore_provisioner')\gexec
SELECT format('ALTER ROLE brainstore_provisioner PASSWORD %L', :'provision_pw')\gexec
SQL

# The application never sees the superuser account.
db_host=$PGHOST
db_port=${PGPORT:-5432}
unset PGHOST PGPORT PGUSER PGPASSWORD PGDATABASE PGSSLMODE DATABASE_URL DATABASE_PUBLIC_URL
export POSTGRES_HOST="$db_host" POSTGRES_PORT="$db_port"
export POSTGRES_DB=brainstore_control POSTGRES_USER=brainstore_control POSTGRES_PASSWORD="$control_pw"
export POSTGRES_SSLMODE="${POSTGRES_SSLMODE:-prefer}"
export BRAINSTORE_SAAS_DATA="$data" BRAINSTORE_SERVE_STATIC=1

hosts=""
for h in ${BRAINSTORE_DOMAIN:-} ${RAILWAY_PUBLIC_DOMAIN:-}; do hosts="$hosts${hosts:+,}$h"; done
export DJANGO_ALLOWED_HOSTS="${DJANGO_ALLOWED_HOSTS:-$hosts}"
origins=""
for h in $(echo "$DJANGO_ALLOWED_HOSTS" | tr ',' ' '); do origins="$origins${origins:+,}https://$h"; done
export DJANGO_CSRF_TRUSTED_ORIGINS="${DJANGO_CSRF_TRUSTED_ORIGINS:-$origins}"

# First start: the platform tables and the General Administrator.
if ! python - <<'PY'
import sys
import django
django.setup()
from django.db import connection
from apps.tenancy.context import TenantScope, tenant_scope
with tenant_scope(TenantScope.control()):
    if "iam_user" not in connection.introspection.table_names():
        sys.exit(3)
    from apps.iam.models import User
    sys.exit(0 if User.objects.exists() else 3)
PY
then
    : "${BRAINSTORE_ADMIN_USERNAME:?Set BRAINSTORE_ADMIN_USERNAME for the first start}"
    : "${BRAINSTORE_ADMIN_EMAIL:?Set BRAINSTORE_ADMIN_EMAIL for the first start}"
    : "${BRAINSTORE_ADMIN_PASSWORD:?Set BRAINSTORE_ADMIN_PASSWORD for the first start}"
    pw_file=$(mktemp)
    printf '%s' "$BRAINSTORE_ADMIN_PASSWORD" > "$pw_file"
    python manage.py saas_init --username "$BRAINSTORE_ADMIN_USERNAME" \
        --email "$BRAINSTORE_ADMIN_EMAIL" --password-file "$pw_file"
    rm -f "$pw_file"
    echo "Delete the BRAINSTORE_ADMIN_PASSWORD variable now that the platform is initialized."
fi
unset BRAINSTORE_ADMIN_PASSWORD

# Schema upgrade after an update, before anything serves or writes:
# BRAINSTORE_MIGRATE=control, or =all once backups are verified (as
# --backup-confirmed attests). Remove the variable afterwards.
case "${BRAINSTORE_MIGRATE:-}" in
    "") ;;
    control) python manage.py saas_migrate --control ;;
    all) python manage.py saas_migrate --control
         # Company schemas are altered with the provisioning account, given to this step only.
         (
             export PROVISION_POSTGRES_USER=brainstore_provisioner PROVISION_POSTGRES_PASSWORD="$provision_pw"
             export PROVISION_POSTGRES_DB=postgres PROVISION_POSTGRES_HOST="$db_host" PROVISION_POSTGRES_PORT="$db_port"
             export PROVISION_POSTGRES_SSLMODE="$POSTGRES_SSLMODE"
             python manage.py saas_migrate --all-tenants --backup-confirmed
         ) || exit 1 ;;
    *) echo "BRAINSTORE_MIGRATE must be control or all" >&2; exit 1 ;;
esac

python manage.py collectstatic --noinput --clear -v 0

# Once: online changes made while the change log was off still reach the agencies.
if [ ! -e "$data/.sync-backfill-1" ]; then
    if python manage.py sync_backfill; then touch "$data/.sync-backfill-1"
    else echo "sync_backfill failed; it is retried at the next start" >&2; fi
fi

# Background jobs, each restarted if it stops. Only the worker gets the
# database-creation account, as in docker-compose.yml.
forever() { while true; do "$@" || true; sleep 5; done; }
(
    export PROVISION_POSTGRES_USER=brainstore_provisioner PROVISION_POSTGRES_PASSWORD="$provision_pw"
    export PROVISION_POSTGRES_DB=postgres PROVISION_POSTGRES_HOST="$db_host" PROVISION_POSTGRES_PORT="$db_port"
    export PROVISION_POSTGRES_SSLMODE="$POSTGRES_SSLMODE"
    forever python manage.py saas_worker --poll 5
) &
forever sh -c 'python manage.py schedule_due_backups; sleep 55' &
forever python manage.py booking_tick --loop --every 60 &
unset provision_pw

# One process, several threads (see erp/Dockerfile).
exec gunicorn config.wsgi:application --bind "0.0.0.0:${PORT:-8000}" --workers 1 \
    --threads "${WEB_THREADS:-8}" --timeout 120 --forwarded-allow-ips='*' --access-logfile -
