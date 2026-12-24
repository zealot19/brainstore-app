#!/bin/sh
# Runs once, when the PostgreSQL volume is first created.
# - brainstore_control owns the central control database (web and jobs).
# - brainstore_provisioner creates one database and one role per company
#   (worker only). Neither is a superuser.
set -eu

psql -v ON_ERROR_STOP=1 --username postgres --dbname postgres \
	-v control_pw="$CONTROL_DB_PASSWORD" -v provision_pw="$PROVISION_DB_PASSWORD" <<'SQL'
CREATE ROLE brainstore_control LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'control_pw';
CREATE DATABASE brainstore_control OWNER brainstore_control ENCODING 'UTF8' TEMPLATE template0;
REVOKE ALL ON DATABASE brainstore_control FROM PUBLIC;
CREATE ROLE brainstore_provisioner LOGIN NOSUPERUSER CREATEDB CREATEROLE PASSWORD :'provision_pw';
SQL
