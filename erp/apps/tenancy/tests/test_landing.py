import pytest
from django.test import Client, override_settings


@pytest.mark.django_db
@override_settings(SAAS_ENABLED=True)
def test_root_shows_the_product_landing_with_login_and_portal():
    response = Client().get('/')
    html = response.content.decode()
    assert response.status_code == 200 and 'Brainstore' in html
    assert 'data-company-login' in html and 'name="entreprise"' in html
    assert 'href="/platform/connexion/"' in html and '>Portail<' in html
    assert html.index('Portail') > html.index('data-company-login')


@pytest.mark.django_db
@override_settings(SAAS_ENABLED=True)
def test_company_identifier_leads_to_its_own_login_page():
    from apps.tenancy.models import Tenant
    from unittest.mock import patch
    with patch.object(Tenant.objects, 'filter', return_value=Tenant.objects.none()) as found:
        found.return_value.exists = lambda: True
        response = Client().get('/', {'entreprise': ' Amour-Mezam/ '})
    assert response.status_code == 302 and response['Location'] == '/amour-mezam/connexion/'
    for bad in ('platform', '../x', 'a b', ''):
        response = Client().get('/', {'entreprise': bad})
        assert response.status_code == 200 and 'Identifiant invalide' in response.content.decode()


@pytest.mark.django_db
@override_settings(SAAS_ENABLED=True)
def test_unknown_company_is_reported_on_the_landing_page():
    response = Client().get('/', {'entreprise': 'inconnue'})
    html = response.content.decode()
    assert response.status_code == 200 and 'Aucune entreprise active ne porte l’identifiant « inconnue »' in html
    assert 'No active company uses the identifier' in html
