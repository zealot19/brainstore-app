from urllib.parse import parse_qs, urlsplit
from types import SimpleNamespace

from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory
from django.urls import set_script_prefix, get_script_prefix

from apps.tenancy.company_admin import owner_licences
from apps.iam.mfa_views import _destination


def test_agency_link_keeps_branch_and_module_through_tenant_login():
    path = '/agency-one/configuration/licences/?agency=4d004d08-853a-446e-b2ad-c9b8fcaaeee0&module=BOOKING'
    request = RequestFactory().get(path, secure=True)
    request.company_prefix = '/agency-one/'
    request.user = AnonymousUser()
    previous = get_script_prefix()
    try:
        set_script_prefix(request.company_prefix)
        target = urlsplit(owner_licences(request)['Location'])
    finally:
        set_script_prefix(previous)
    assert target.path == '/agency-one/connexion/'
    assert parse_qs(target.query)['next'] == [path]


def test_mfa_retains_scoped_licence_destination_through_password_rotation(monkeypatch):
    request = RequestFactory().get('/agency-one/moi/securite/mfa/', secure=True)
    request.company_prefix = '/agency-one/'
    request.user = SimpleNamespace()
    path = '/agency-one/configuration/licences/?agency=abc&module=BOOKING'
    monkeypatch.setattr('apps.iam.services.passwords.is_expired', lambda user: True)
    for target in (path, '/agency-two/configuration/licences/', 'https://other.example/'):
        request.session = {'mfa_next': target}
        assert 'mot-de-passe' in _destination(request)
        assert request.session.get('password_change_next') == (path if target == path else None)
