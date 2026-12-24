# Brainstore SaaS image. Build from the erp/ directory:
#   docker build -f deploy/docker/Dockerfile -t brainstore .
FROM python:3.14-slim-trixie

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DJANGO_SETTINGS_MODULE=config.settings.saas

# pg_dump/psql are used by native company backups and restore checks.
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-client \
    && rm -rf /var/lib/apt/lists/*

RUN useradd --system --uid 10001 --home-dir /app --shell /usr/sbin/nologin brainstore

WORKDIR /app
COPY requirements.txt requirements-postgres.txt ./
RUN pip install -r requirements-postgres.txt gunicorn==23.0.0

COPY --chown=brainstore:brainstore . .

# /data holds private company data (connection manifests, media, backups);
# the application refuses to start provisioning unless it is 0700.
RUN mkdir -p /data /app/var/static /app/var/publisher \
    && chown -R brainstore:brainstore /data /app/var \
    && chmod 700 /data

USER brainstore
VOLUME ["/data"]
EXPOSE 8000

# One process, several threads: privilege and licence invalidation lives in an
# in-process cache, so several gunicorn processes would serve stale rights.
CMD ["sh", "-c", "python manage.py collectstatic --noinput --clear -v 0 && exec gunicorn config.wsgi:application --bind 0.0.0.0:8000 --workers 1 --threads ${WEB_THREADS:-8} --timeout 120 --forwarded-allow-ips='*' --access-logfile -"]
