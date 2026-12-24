#!/bin/sh
# One-shot service run before the application starts.
# First start: creates the platform tables and the General Administrator.
# Later starts: does nothing (the platform is never re-initialized).
set -eu

if python - <<'PY'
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
    echo "Platform already initialized; nothing to do."
    exit 0
fi

: "${BRAINSTORE_ADMIN_USERNAME:?Set BRAINSTORE_ADMIN_USERNAME in .env for the first start}"
: "${BRAINSTORE_ADMIN_EMAIL:?Set BRAINSTORE_ADMIN_EMAIL in .env for the first start}"
: "${BRAINSTORE_ADMIN_PASSWORD:?Set BRAINSTORE_ADMIN_PASSWORD in .env for the first start}"

umask 077
secret=$(mktemp)
trap 'rm -f "$secret"' EXIT
printf '%s' "$BRAINSTORE_ADMIN_PASSWORD" > "$secret"
python manage.py saas_init --username "$BRAINSTORE_ADMIN_USERNAME" \
    --email "$BRAINSTORE_ADMIN_EMAIL" --password-file "$secret"
echo "Remove BRAINSTORE_ADMIN_PASSWORD from .env now that the platform is initialized."
