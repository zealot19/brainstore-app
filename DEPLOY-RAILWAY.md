# Brainstore SaaS — Railway deployment

Railway runs the platform as **one service** (web, worker, backup scheduler and
Transvia automations together) with **one volume**, plus Railway's PostgreSQL.
Railway cannot share a volume between services, which is why everything runs in
one. The start script is `erp/deploy/railway/start.sh`; `erp/railway.json`
tells Railway to build `erp/Dockerfile` and run it.

For a server of your own, use [DEPLOY-DOCKER.md](DEPLOY-DOCKER.md) instead.

## 1. Create the project

1. **New Project → Deploy PostgreSQL.** This adds the `Postgres` service.
2. **+ Create → GitHub Repo →** `zealot19/brainstore-app`, branch `main`.
3. In that service's **Settings**:
   - **Root Directory**: `/erp`
   - **Config-as-code → Railway Config File**: `/erp/railway.json` (if not picked up by itself)
   - **Networking → Generate Domain** (or add your own domain, see 4).
4. Right-click the service → **Attach volume**, mount path **`/data`**.

## 2. Variables of the application service

| Variable | Value |
|----------|-------|
| `PGHOST` | `${{Postgres.PGHOST}}` |
| `PGPORT` | `${{Postgres.PGPORT}}` |
| `PGUSER` | `${{Postgres.PGUSER}}` |
| `PGPASSWORD` | `${{Postgres.PGPASSWORD}}` |
| `PGDATABASE` | `${{Postgres.PGDATABASE}}` |
| `RAILWAY_RUN_UID` | `0` (the volume belongs to root) |
| `BRAINSTORE_DOMAIN` | Your own domain, e.g. `brainstoregroup.com` (optional; the Railway domain is always allowed) |
| `BRAINSTORE_ADMIN_USERNAME` | First General Administrator, e.g. `genadmin` |
| `BRAINSTORE_ADMIN_EMAIL` | Their email |
| `BRAINSTORE_ADMIN_PASSWORD` | Their password. **Delete this variable after the first successful start.** |

Nothing else is needed. On the first start the script:

- generates `DJANGO_SECRET_KEY`, `LICENCE_SECRET`, `FIELD_ENCRYPTION_KEY`,
  `BACKUP_ENCRYPTION_KEY` and the two database account passwords, and keeps
  them in `/data/.secrets` (a variable of the same name, if set, wins);
- creates the `brainstore_control` database and the non-superuser accounts
  `brainstore_control` and `brainstore_provisioner`, as `docker/initdb` does;
- creates the platform and the General Administrator.

The application itself never receives the PostgreSQL superuser password.

**`/data/.secrets` must never be lost**: encrypted fields, backups and issued
licences depend on it. Download a copy once the first start has succeeded
(see 5).

## 3. First start

Deploy. The logs show `General Administrator initialized.` and then gunicorn
listening. Delete `BRAINSTORE_ADMIN_PASSWORD`, open
`https://<domain>/platform/connexion/`, sign in and turn on MFA.

## 4. Your own domain

**Settings → Networking → Custom Domain**, enter the domain, then create the
DNS record Railway shows at your DNS provider. A bare domain
(`brainstoregroup.com`, no `www`) needs a provider that supports CNAME
flattening or ALIAS records.

## 5. Operations

| Task | How |
|------|-----|
| Logs | Service → **Deployments → View logs** |
| Upgrade | Push to `main`; Railway rebuilds and restarts |
| Schema upgrade after an update | Set `BRAINSTORE_MIGRATE=control` (platform only) or `all` (platform and every company, only after verified backups) and redeploy; the upgrade runs before the service starts. Then delete the variable. |
| Copy of the secrets | `railway ssh` then `tar czf - -C /data .secrets` to a private place |

One service, one gunicorn process: do **not** add replicas (rights and licence
changes are cached inside the process).
