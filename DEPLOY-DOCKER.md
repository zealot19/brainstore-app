# Brainstore SaaS — Docker deployment handbook

One server, one command. `docker compose up -d --build` starts the whole
platform: the application, its PostgreSQL database, the background workers and
HTTPS. You do not need a database anywhere else: PostgreSQL runs in the stack
and holds the platform database plus one private database per company, which
the platform creates by itself.

All commands are run **on the server**, from the repository folder
(`/opt/brainstore/app` in this guide).

## Files

| File | Purpose |
|------|---------|
| `docker-compose.yml` | The whole stack (repository root). |
| `.env.example` | Every setting; copy it to `.env`. |
| `erp/Dockerfile` | Builds the application image. |
| `docker/Caddyfile` | HTTPS and static files. |
| `docker/initdb/10-brainstore-roles.sh` | Creates the database accounts the first time PostgreSQL starts. |
| `docker/init.sh` | Creates the platform and the General Administrator the first time the stack starts. |
| `docker/publisher/` | Put the publisher **public** key `public.pem` here. |

---

## 1. What runs

```
Internet ──HTTPS──▶ caddy ──▶ web ──────────────┐
                                                ├──▶ db (PostgreSQL 17)
              worker / scheduler / transvia ────┘      ├─ brainstore_control   platform
                                                       └─ bs_t_<id>            one per company
```

| Service | Role |
|---------|------|
| `db` | PostgreSQL. Never exposed to the Internet. |
| `init` | Runs at start then exits. First start: creates the platform tables and the General Administrator. Later: does nothing. |
| `web` | The application (one process, 8 threads). |
| `worker` | Creates company databases, runs exports and backups. Only service holding the database-creation password. |
| `scheduler` | Every minute, queues the backups that are due. |
| `transvia` | Every minute, runs the Transvia automations of every company. |
| `caddy` | Gets and renews the HTTPS certificate, redirects HTTP to HTTPS, serves `/static/`. |

Data is kept in Docker volumes:

| Volume | Contents | Back up |
|--------|----------|---------|
| `brainstore_pgdata` | All databases | **Yes** |
| `brainstore_data` | Company connection files (with each company's database password), uploaded files, in-app backups | **Yes** |
| `brainstore_caddy_data` | HTTPS certificates | Optional |
| `brainstore_static` | CSS/JS, rebuilt at each start | No |

---

## 2. Before you start

- **Server**: Ubuntu 24.04 LTS (or Debian 12+), 2 vCPU, 4 GB RAM, 40 GB SSD minimum, public IPv4.
- **Domain**: e.g. `erp.example.cm`, with a DNS **A record** pointing to the server IP. It must resolve before the first start, otherwise the HTTPS certificate cannot be issued.
- **Ports**: 80 and 443 open (plus 22 for SSH). Nothing else.
- **Publisher public key** `public.pem`, needed to install signed module packages.

---

## 3. Prepare the server (once)

```bash
sudo apt update && sudo apt -y upgrade
sudo apt -y install ca-certificates curl git openssl ufw

# Docker Engine + Compose plugin
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" \
  | sudo tee /etc/apt/sources.list.d/docker.list >/dev/null
sudo apt update
sudo apt -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker $USER        # then log out and back in

# Firewall
sudo ufw allow OpenSSH && sudo ufw allow 80/tcp && sudo ufw allow 443/tcp && sudo ufw allow 443/udp
sudo ufw enable
```

Check: `docker version` and `docker compose version` both answer.

---

## 4. Get the code

```bash
sudo mkdir -p /opt/brainstore && sudo chown $USER: /opt/brainstore
git clone https://github.com/zealot19/brainstore-app.git /opt/brainstore/app
cd /opt/brainstore/app
git checkout main
```

---

## 5. Configure — one file, `.env`

```bash
cp .env.example .env
chmod 600 .env
nano .env
```

Generate each password and secret with `openssl rand -hex 32` (a new value
each time), except the two encryption keys: see the table.

| Variable | What to put |
|----------|-------------|
| `BRAINSTORE_DOMAIN` | Domain **without** `https://` |
| `ACME_EMAIL` | Email for certificate notices |
| `PG_SUPERUSER_PASSWORD`, `CONTROL_DB_PASSWORD`, `PROVISION_DB_PASSWORD` | Random values |
| `DJANGO_SECRET_KEY` | Random value |
| `LICENCE_SECRET` | Random value. **Never change it later**: every licence issued would become invalid. If licences were already generated with a secret, reuse that exact value. |
| `FIELD_ENCRYPTION_KEY`, `BACKUP_ENCRYPTION_KEY` | **Not** `openssl rand -hex`: 32 random bytes in URL-safe base64, each from `python3 -c "import base64,os;print(base64.urlsafe_b64encode(os.urandom(32)).decode())"`. The application refuses to start otherwise. **Never lose them**: encrypted fields and backups become unreadable. |
| `BRAINSTORE_ADMIN_USERNAME` | First General Administrator (3–30 chars: `a-z 0-9 . _ -`) |
| `BRAINSTORE_ADMIN_EMAIL` | Their email |
| `BRAINSTORE_ADMIN_PASSWORD` | Their password (8–256 chars). Used only at the first start. |

Then copy the public key:

```bash
cp /path/to/public.pem docker/publisher/public.pem
```

**Store a copy of `.env` in a password manager or an encrypted offline place
now.** A restored server cannot read its data without it.

---

## 6. Start everything

```bash
docker compose up -d --build
```

The first time takes 5–10 minutes (image build). Then:

```bash
docker compose ps
docker compose logs init        # "General Administrator initialized."
```

Expected: `db`, `web`, `worker`, `scheduler`, `transvia`, `caddy` **running**;
`init` **exited (0)**.

Then:

1. **Remove the line** `BRAINSTORE_ADMIN_PASSWORD=…` from `.env`.
2. Open `https://<your domain>/platform/connexion/`, sign in as the General Administrator and turn on MFA.
3. Create the first company from the platform. The worker creates its database within seconds (`docker compose logs -f worker` shows `Provisioning …: READY`). Then issue the owner invitation and the licence from the platform.

Quick check from the server: `curl -I https://<your domain>/` answers `302`.

---

## 7. Daily operations

| Task | Command |
|------|---------|
| Status | `docker compose ps` |
| Logs | `docker compose logs -f web worker` |
| Restart a service | `docker compose restart web` |
| Stop / start everything | `docker compose stop` / `docker compose up -d` |
| Database console | `docker compose exec db psql -U postgres` |

Services restart by themselves after a crash or a reboot.

**Capacity**: raise `WEB_THREADS` in `.env` (e.g. `16`), then
`docker compose up -d web`. Do **not** scale `web` to several containers or
processes: rights and licence changes are cached inside the process, and other
processes would keep serving old rights for up to 10 minutes.

---

## 8. Backups

In-app backups (Sécurité › Sauvegardes) stay on the same server. Also back up
the server itself, and copy that backup **off the server**.

### 8.1 Nightly server backup

`/opt/brainstore/backup.sh`:

```bash
#!/bin/sh
set -eu
cd /opt/brainstore/app
OUT=/opt/brainstore/backups/$(date +%Y%m%d-%H%M)
mkdir -p "$OUT"
docker compose exec -T db pg_dumpall -U postgres | gzip > "$OUT/postgres.sql.gz"
docker run --rm -v brainstore_data:/data:ro -v "$OUT":/out alpine tar czf /out/data.tgz -C /data .
find /opt/brainstore/backups -mindepth 1 -maxdepth 1 -mtime +14 -exec rm -rf {} +
```

```bash
chmod 700 /opt/brainstore/backup.sh
mkdir -p /opt/brainstore/backups && chmod 700 /opt/brainstore/backups
( crontab -l 2>/dev/null; echo "30 2 * * * /opt/brainstore/backup.sh >> /opt/brainstore/backup.log 2>&1" ) | crontab -
```

Copy `/opt/brainstore/backups` off the server every day (rclone, restic,
object storage). These archives contain company data and database passwords:
keep them encrypted and private. Test a restore every month on another machine.

### 8.2 Full restore on a new server

1. Do §3 and §4. Put back the **same** `.env` and `docker/publisher/public.pem`.
2. Build and start only the database:
   ```bash
   docker compose build && docker compose up -d db
   ```
3. Load the databases (expect harmless `already exists` messages for the roles and `brainstore_control`):
   ```bash
   gunzip -c postgres.sql.gz | docker compose exec -T db psql -U postgres -d postgres
   ```
4. Restore the files (put `data.tgz` in the current folder):
   ```bash
   docker run --rm -v brainstore_data:/data -v "$PWD":/in alpine \
     sh -c 'tar xzf /in/data.tgz -C /data && chown -R 10001:10001 /data && chmod 700 /data'
   ```
5. `docker compose up -d`. `init` sees the restored platform and does nothing.

---

## 9. Upgrading

Outside working hours; users must not be working.

```bash
cd /opt/brainstore/app
git pull --ff-only
docker compose build                                  # 1. new image, site still up
docker compose stop web worker scheduler transvia     # 2. stop writes
/opt/brainstore/backup.sh                             # 3. fresh backup — check it finished
docker compose run --rm --no-deps worker python manage.py saas_migrate --control
docker compose run --rm --no-deps worker python manage.py saas_migrate --all-tenants --backup-confirmed
docker compose up -d                                  # 4. restart on the new version
```

`--backup-confirmed` states that step 3 succeeded. If a migration fails, it
stops at the first failing company: keep the services stopped, keep the logs,
and restore from step 3 if needed.

For quick rollback, set `BRAINSTORE_VERSION=<date>` in `.env` before building,
so each version keeps its own image. Rolling back code also needs the matching
database backup. Remove old images with `docker image prune`.

---

## 10. Troubleshooting

| Symptom | Fix |
|---------|-----|
| `docker compose up` says `set XXX in .env` | That variable is empty in `.env`. |
| `init` exited with an error | `docker compose logs init`. On a first start, check the three `BRAINSTORE_ADMIN_*` values (username format, password length). Fix `.env`, then `docker compose up -d`. |
| Certificate error, Caddy logs `challenge failed` | DNS not pointing to the server, or ports 80/443 closed. Fix, then `docker compose restart caddy`. |
| `CSRF verification failed` or `Bad Request (400)` | The address in the browser differs from `BRAINSTORE_DOMAIN` (e.g. `www.`). Fix `.env`, then `docker compose up -d`. |
| `password authentication failed` | Database passwords in `.env` were changed after the first start. Put the old values back, or change them in PostgreSQL: `docker compose exec db psql -U postgres -c "ALTER ROLE brainstore_control PASSWORD '<new>'"` |
| A new company stays queued | `docker compose logs worker`. |
| `must be private to the service account` | `docker run --rm -v brainstore_data:/data alpine sh -c 'chown -R 10001:10001 /data && chmod 700 /data'` |
| Backups fail | `docker compose logs worker scheduler`; check `df -h`. |

To start over **on a test server only** (this deletes all data):
`docker compose down -v`.

---

## 11. Security checklist

- [ ] `.env` is `chmod 600`, not in git, and copied to a safe offline place.
- [ ] `BRAINSTORE_ADMIN_PASSWORD` removed from `.env` after the first start.
- [ ] Only ports 22, 80, 443 reachable; never add `ports:` to `db`.
- [ ] SSH with keys only.
- [ ] General Administrator uses MFA.
- [ ] Nightly backup runs, is copied off the server, and a restore was tested.
- [ ] Automatic security updates (`sudo apt install unattended-upgrades`).
- [ ] The publisher **private** signing key is not on the server.

---

## 12. Known limits

- **Email**: the application has no SMTP settings yet; emails go to the `web` logs. Share invitations from the platform screens.
- **HR daily tasks and IMAP sync** (`hr_daily`, `mail_sync`) are not scheduled: they do not run per company in SaaS mode yet.
- **Single server**: databases, files and backups are on one machine, so the off-server backup is mandatory.
- **Not yet qualified in production**: PostgreSQL under heavy concurrent use, live Mobile Money, printers, offline agency sync.
- **Agency (Windows) installers** need no rebuild: during setup, enter this server's address (`https://<your domain>`) on the "BrainStore HTTPS uplink" page, or pass `/UPLINK=https://<your domain>` for a silent install. Pairing then uses the company's own address, e.g. `https://<your domain>/<company>/`. Install it on the branch's server PC: once paired it serves the branch's other computers over the local network at `http://<server PC>:8790/` (the address is shown on the server's sign-in page; Windows Firewall is opened for private/domain networks only). Use `/LOCAL_ONLY` to keep a single-PC agency. The installer is unsigned (Windows SmartScreen warns); its automated Windows install/pairing/sync qualification passes.
