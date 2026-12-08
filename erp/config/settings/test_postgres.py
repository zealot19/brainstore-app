"""Disposable PostgreSQL test database; no production connection fallback."""
import os
import getpass
from .test import *  # noqa: F403,F401

DATABASES = {'default': {
    'ENGINE': 'django.db.backends.postgresql',
    'NAME': os.environ.get('BRAINSTORE_TEST_PG_DATABASE', 'brainstore_test'),
    'USER': os.environ.get('BRAINSTORE_TEST_PG_USER', getpass.getuser()),
    'PASSWORD': os.environ.get('BRAINSTORE_TEST_PG_PASSWORD', ''),
    'HOST': os.environ.get('BRAINSTORE_TEST_PG_HOST', '127.0.0.1'),
    'PORT': os.environ.get('BRAINSTORE_TEST_PG_PORT', '55439'),
    'CONN_MAX_AGE': 0,
    'OPTIONS': {'options': '-c lock_timeout=10000 -c statement_timeout=120000'},
    'TEST': {'NAME': os.environ.get('BRAINSTORE_TEST_PG_TEST_DATABASE', 'test_brainstore_test')},
}}
