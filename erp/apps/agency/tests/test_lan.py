"""A paired agency serves its branch's other computers on the LAN, and only there."""
from django.http import HttpResponse
from django.test import RequestFactory, override_settings

from apps.agency import lan


def test_private_addresses_and_own_names_are_allowed():
    for host in ('192.168.1.20:8790', '10.0.0.5', '172.16.4.2:8790', '127.0.0.1:8790', 'localhost:8790', '[::1]:8790'):
        assert lan.allowed(host), host
    for host in ('erp.example.com', '8.8.8.8:8790', 'evil.example:8790', ''):
        assert not lan.allowed(host), host


@override_settings(ALLOWED_HOSTS=['*'])
def test_middleware_refuses_public_names():
    middleware = lan.LanHostMiddleware(lambda request: HttpResponse('ok'))
    rf = RequestFactory()
    assert middleware(rf.get('/', HTTP_HOST='192.168.1.20:8790')).status_code == 200
    assert middleware(rf.get('/', HTTP_HOST='rebind.attacker.example')).status_code == 400


@override_settings(AGENCY_LAN=True, AGENCY_INSTANCE={'port': 8790})
def test_server_login_page_shows_addresses_only_to_the_server_itself(monkeypatch):
    monkeypatch.setattr(lan, 'lan_addresses', lambda: ['192.168.1.20'])
    rf = RequestFactory()
    assert lan.context(rf.get('/', REMOTE_ADDR='127.0.0.1')) == {'agency_lan_urls': ['http://192.168.1.20:8790/']}
    assert lan.context(rf.get('/', REMOTE_ADDR='192.168.1.33')) == {}


def test_new_installation_is_a_branch_server_unless_local_only(monkeypatch):
    from apps.agency.runtime_setup import new_instance
    monkeypatch.delenv('BRAINSTORE_LAN', raising=False)
    assert new_instance()['lan'] is True
    monkeypatch.setenv('BRAINSTORE_LAN', '0')
    assert new_instance()['lan'] is False


def test_only_a_paired_server_listens_on_the_network(monkeypatch, tmp_path):
    from apps.agency import runtime
    seen = {}
    class Server:
        def run(self): raise SystemExit
    def create_server(app, host, port, **kw):
        seen['host'] = host
        return Server()
    import sys, types
    monkeypatch.setitem(sys.modules, 'waitress', types.SimpleNamespace(create_server=create_server))
    monkeypatch.setattr('django.core.wsgi.get_wsgi_application', lambda: (lambda e, s: []))
    import threading
    monkeypatch.setattr(threading, 'Thread', lambda *a, **k: type('T', (), {'start': lambda self: None})())
    for state, expected in (('UNPAIRED', '127.0.0.1'), ('READY', '0.0.0.0')):
        monkeypatch.setattr(runtime, 'configure', lambda root, s=state: {'state': s, 'lan': True, 'port': 8790})
        try:
            runtime.web(tmp_path)
        except SystemExit:
            pass
        assert seen['host'] == expected
