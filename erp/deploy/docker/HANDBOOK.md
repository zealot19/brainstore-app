# Brainstore SaaS — Docker deployment handbook

This handbook installs and runs the hosted (SaaS) Brainstore platform on one
Linux server with Docker. Every command is run **on the server**, from the
folder `erp/deploy/docker` of the repository, unless stated otherwise.

---

## 1. What gets installed

```
Internet ──HTTPS──▶ caddy ──▶ web (gunicorn, Django)
                     │            │
                 /static/*        ├─▶ db (PostgreSQL 17)
                                  │     ├─ brainstore_control  (platform: companies, licences, General Administrator)
          worker ─────────────────┤     └─ bs_t_<id>           (one private database per company)
          scheduler ──────────────┤
          transvia ───────────────┘
```

| Service     | Role |
|-------------|------|
| `caddy`     | Public entry point. Gets and renews the HTTPS certificate automatically, redirects HTTP to HTTPS, serves `/static/`. |
| `web`       | The application (one process, 8 threads by default). |
| `worker`    | Creates company databases, runs company exports and backup jobs. The only service holding the database-creation password. |
| `scheduler` | Every minute, queues the backups that are due for each company. |
| `transvia`  | Every minute, runs the Transvia automations for each company. |
| `db`        | PostgreSQL. Never exposed to the Internet. |

Data lives in Docker volumes:

| Volume                 | Contents | Back it up? |
|------------------------|----------|-------------|
| `brainstore_pgdata`    | All PostgreSQL databases | **Yes** |
| `brainstore_data`      | Company connection files (contain each company's database password), uploaded files, in-app backups | **Yes** |
| `brainstore_caddy_data`| HTTPS certificates | Optional (re-issued automatically) |
| `brainstore_static`    | CSS/JS, rebuilt at every start | No |

---

## 2. Prerequisites

**Server**
- Ubuntu 24.04 LTS (or Debian 12+), 64-bit.
- Minimum 2 vCPU, 4 GB RAM, 40 GB SSD. Plan more disk if companies upload many files: in-app backups are stored on the same disk.
- Public IPv4 address.

**DNS**
- A domain name, for example `erp.example.cm`.
- An **A record** pointing that name to the server's IP. It must resolve **before** the first start, otherwise the HTTPS certificate cannot be issued.

**Network**
- Inbound ports 80 and 443 open (TCP; also UDP 443 for HTTP/3). Port 22 for SSH. Nothing else.

**Files you must have ready**
- The repository (branch `main`).
- The publisher **public** key `public.pem` used to sign module packages (only needed to install signed module packages from the platform).

---

## 3. Prepare the server (once)

```bash
# 3.1 Updates and base tools
sudo apt update && sudo apt -y upgrade
sudo apt -y install ca-certificates curl git openssl ufw

# 3.2 Docker Engine + Compose plugin (official repository)
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt update
sudo apt -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker $USER      # log out and back in afterwards

# 3.3 Firewall
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw allow 443/udp
sudo ufw enable
```

Check: `docker version` and `docker compose version` both answer.

> Docker publishes ports by writing its own firewall rules. Only `caddy`
> publishes ports (80/443) in this stack; never add a `ports:` entry to `db`.

---

## 4. Get the code

```bash
sudo mkdir -p /opt/brainstore && sudo chown $USER: /opt/brainstore
git clone https://github.com/zealot19/brainstore-app.git /opt/brainstore/app
cd /opt/brainstore/app
git checkout main
cd erp/deploy/docker
```

All following commands are run from `/opt/brainstore/app/erp/deploy/docker`.

---

## 5. Configure

### 5.1 Infrastructure settings — `.env`

```bash
cp env.example .env
chmod 600 .env
openssl rand -hex 32     # run three times, one value per password below
nano .env
```

| Variable | Value |
|----------|-------|
| `BRAINSTORE_DOMAIN` | Your domain **without** `https://`, e.g. `erp.example.cm` |
| `ACME_EMAIL` | Email that receives certificate notices |
| `PG_SUPERUSER_PASSWORD` | Random value (PostgreSQL administrator, not used by the app) |
| `CONTROL_DB_PASSWORD` | Random value (platform database) |
| `PROVISION_DB_PASSWORD` | Random value (creates company databases) |

Use only the hex values produced by `openssl rand -hex 32`.

The database passwords are applied **only when the database volume is first
created**. Changing them later in `.env` does not change them in PostgreSQL
(see §10).

### 5.2 Application secrets — `app.env`

```bash
cp app.env.example app.env
chmod 600 app.env
nano app.env
```

| Variable | Value | Warning |
|----------|-------|---------|
| `DJANGO_SECRET_KEY` | `openssl rand -hex 32` | Changing it logs everyone out. |
| `LICENCE_SECRET` | `openssl rand -hex 32` | **Never change it** once licences are issued: every existing licence would become invalid. If licences were already generated with a given secret, reuse that exact value. |
| `FIELD_ENCRYPTION_KEY` | `openssl rand -hex 32` | **Never lose it**: encrypted fields become unreadable. |
| `BACKUP_ENCRYPTION_KEY` | `openssl rand -hex 32` | **Never lose it**: in-app backups become unreadable. |
| `DEFAULT_FROM_EMAIL` | Sender address | |
| `LOG_LEVEL` | `WARNING` (or `INFO` while starting) | |

**Immediately** store a copy of `.env` and `app.env` in a password manager or
an encrypted offline location. Without them, a restored server cannot read its
own data.

Do not add `DJANGO_DEBUG` or `BRAINSTORE_LOCAL_HTTP`: they are for local tests
only.

### 5.3 Publisher public key

```bash
cp /path/to/public.pem publisher/public.pem
chmod 644 publisher/public.pem
```

This is the **public** key only. Never put the publisher's private signing key
on the server.

---

## 6. First start

```bash
# 6.1 Build the image (5–10 minutes the first time)
docker compose build

# 6.2 Start PostgreSQL alone; the first start creates the roles and the platform database
docker compose up -d db
docker compose logs db | grep -i "ready to accept connections"

# 6.3 Create the General Administrator (asks for the password twice, shows nothing)
docker compose run --rm worker python manage.py saas_init \
  --username genadmin --email you@example.cm
#   → "General Administrator initialized. Open /platform/connexion/."

# 6.4 Start everything
docker compose up -d
docker compose ps
```

`saas_init` creates the platform tables and the first administrator. It
refuses to run twice; that is expected.

The username uses 3–30 characters among `a-z 0-9 . _ -`. Choose a strong
password (8–256 characters) and keep it in your password manager.

### 6.5 Check

```bash
curl -I https://erp.example.cm/          # HTTP/2 302 → /platform/
docker compose logs --tail=50 caddy       # certificate obtained, no errors
docker compose logs --tail=50 web worker scheduler transvia
```

Then open `https://<your domain>/platform/connexion/` and sign in as the
General Administrator. Turn on MFA for this account at once.

### 6.6 Create the first company

From the platform: create the company, select its modules. The `worker`
creates its private database within a few seconds (watch
`docker compose logs -f worker`: `Provisioning …: READY`). Then issue the
owner invitation and the licence from the platform, as in the QA procedures.

---

## 7. Daily operations

| Task | Command |
|------|---------|
| Status | `docker compose ps` |
| Follow logs | `docker compose logs -f web worker` |
| Restart one service | `docker compose restart web` |
| Stop everything | `docker compose stop` |
| Start everything | `docker compose up -d` |
| Django shell (careful) | `docker compose exec web python manage.py shell` |
| Disk usage | `docker system df -v` and `df -h` |

The services restart by themselves after a crash or a server reboot
(`restart: unless-stopped`).

**Capacity.** `web` runs one process with 8 threads. Raise the threads by
adding `WEB_THREADS=16` to `app.env`, then `docker compose up -d web`. Do
**not** run several web processes or several `web` replicas: rights and
licence changes are cached inside the process, and other processes would keep
serving the old rights for up to 10 minutes.

---

## 8. Backups and restore

The platform makes in-app backups per company (Sécurité › Sauvegardes). They
are stored **on the same server** in `brainstore_data`. They do not protect
against losing the server. Also take the server backup below.

### 8.1 Nightly server backup

Create `/opt/brainstore/backup.sh`:

```bash
#!/bin/sh
set -eu
cd /opt/brainstore/app/erp/deploy/docker
OUT=/opt/brainstore/backups/$(date +%Y%m%d-%H%M)
mkdir -p "$OUT"
docker compose exec -T db pg_dumpall -U postgres | gzip > "$OUT/postgres.sql.gz"
docker run --rm -v brainstore_data:/data:ro -v "$OUT":/out alpine \
  tar czf /out/data.tgz -C /data .
# keep 14 days locally
find /opt/brainstore/backups -mindepth 1 -maxdepth 1 -mtime +14 -exec rm -rf {} +
```

```bash
chmod 700 /opt/brainstore/backup.sh
sudo mkdir -p /opt/brainstore/backups && sudo chmod 700 /opt/brainstore/backups
( crontab -l 2>/dev/null; echo "30 2 * * * /opt/brainstore/backup.sh >> /opt/brainstore/backup.log 2>&1" ) | crontab -
```

Then copy `/opt/brainstore/backups` **off the server** every day (rclone,
restic, an object storage bucket…). The archives contain company data and
database passwords; keep them encrypted and private.

Test a restore at least once a month (§8.2) on a separate machine.

### 8.2 Full restore on a new server

1. Do §3 and §4. Put back the **same** `.env`, `app.env` and `publisher/public.pem`.
2. `docker compose build && docker compose up -d db` and wait until it is ready.
3. Load the databases:
   ```bash
   gunzip -c postgres.sql.gz | docker compose exec -T db psql -U postgres -d postgres
   ```
   Messages like `role "…" already exists` or `database "brainstore_control" already exists` are expected (the first start already created them). Any other error must be investigated.
4. Restore the data volume:
   ```bash
   docker compose run --rm --no-deps --entrypoint sh -v "$PWD":/in worker \
     -c 'tar xzf /in/data.tgz -C /data'
   ```
   (Put `data.tgz` in the current folder first.)
5. `docker compose up -d` and check §6.5.

Do **not** run `saas_init` on a restored server.

---

## 9. Upgrading to a new version

Do this outside working hours. Users must not be working during the upgrade.

```bash
cd /opt/brainstore/app
git fetch origin && git checkout main && git pull --ff-only
cd erp/deploy/docker

docker compose build                               # 1. new image (site still running)
docker compose stop web worker scheduler transvia  # 2. stop all writes
/opt/brainstore/backup.sh                          # 3. fresh server backup — check it finished
docker compose run --rm worker python manage.py saas_migrate --control
docker compose run --rm worker python manage.py saas_migrate --all-tenants --backup-confirmed
docker compose up -d                               # 4. restart on the new version
docker compose ps && curl -I https://erp.example.cm/
```

`--backup-confirmed` is your statement that step 3 succeeded. If a migration
fails, the command stops at the first failing company: leave the services
stopped, keep the logs, and restore from step 3 if needed.

Tag the images if you want quick rollback: set `BRAINSTORE_VERSION=2026-12-24`
in `.env` before `docker compose build`. To roll back the code you also need
the matching database backup.

Clean old images from time to time: `docker image prune`.

---

## 10. Troubleshooting

| Symptom | Cause / fix |
|---------|-------------|
| Browser shows a certificate error, Caddy logs `challenge failed` | DNS not pointing to the server yet, or ports 80/443 closed. Fix DNS/firewall, then `docker compose restart caddy`. |
| `CSRF verification failed` at login | `BRAINSTORE_DOMAIN` does not exactly match the address in the browser (including `www.`). Fix `.env`, then `docker compose up -d`. |
| `Bad Request (400)` | Same cause: host not in `DJANGO_ALLOWED_HOSTS`. |
| `web` restarts in a loop with `ImproperlyConfigured` | A required value in `app.env` is missing (`DJANGO_SECRET_KEY` must be 32+ characters, `LICENCE_SECRET` must be set). |
| `password authentication failed for user "brainstore_control"` | `.env` passwords changed after the database was first created. Put the old value back, or change it in PostgreSQL: `docker compose exec db psql -U postgres -c "ALTER ROLE brainstore_control PASSWORD '<new>'"` |
| A new company stays in "queued" | `worker` not running: `docker compose logs worker`. |
| `must be private to the service account` | Permissions of `/data` were changed. Fix: `docker compose run --rm --no-deps --user root --entrypoint sh worker -c 'chown -R 10001:10001 /data && chmod 700 /data'` |
| Backups stay "running" or fail | `docker compose logs worker scheduler`; check disk space with `df -h`. |
| `saas_init`: "Control database is already initialized" | Normal on an existing server. Never empty the database to re-run it. |

---

## 11. Security checklist

- [ ] `.env` and `app.env` are `chmod 600`, not in git, and copied to an offline safe place.
- [ ] Only ports 22, 80 and 443 are reachable from the Internet.
- [ ] SSH uses keys only (`PasswordAuthentication no`).
- [ ] General Administrator has MFA on, and no other account has General Administrator rights unless needed.
- [ ] Nightly backup runs and is copied off the server; a restore has been tested.
- [ ] Ubuntu security updates are applied (`sudo apt install unattended-upgrades`).
- [ ] The publisher private signing key is **not** on the server.

---

## 12. Known limits of this setup

- **Email**: there is no SMTP configuration in the application yet. Emails are written to the `web` logs instead of being sent. Share invitations from the platform screens.
- **HR daily tasks and IMAP mailbox sync** (`hr_daily`, `mail_sync`) are not scheduled: these commands do not yet run per company in SaaS mode.
- **Single server**: PostgreSQL, files and backups are on one machine. The off-server backup (§8.1) is mandatory.
- **Not yet qualified in production**: PostgreSQL under heavy concurrent use, live Mobile Money, printers and offline agency sync. Watch these closely during the first days.
- **Agency (Windows) installers** connecting to this server must be built with this server's HTTPS address; that is a separate procedure.
