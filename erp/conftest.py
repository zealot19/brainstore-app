import pytest

H = {"HTTP_X_REQUESTED_WITH": "fetch"}
PWD = "Brainstore@2026"


@pytest.fixture
def seeded(db):
    from tests_support.demo_seed import Command
    Command().handle(demo=True, password=PWD, no_backup=True)
    from apps.core.models import Company
    return Company.objects.get()


@pytest.fixture
def admin_client(seeded, client):
    r = client.post("/connexion/", {"username": "admin", "password": PWD})
    assert r.status_code == 302, r.content[:400]
    return client


def login(client, username, password=PWD):
    return client.post("/connexion/", {"username": username, "password": password})
