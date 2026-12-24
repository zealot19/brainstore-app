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
    response = Client().get('/', {'entreprise': ' Amour-Mezam/ '})
    assert response.status_code == 302 and response['Location'] == '/amour-mezam/connexion/'
    for bad in ('platform', '../x', 'a b', ''):
        response = Client().get('/', {'entreprise': bad})
        assert response.status_code == 200 and 'Identifiant invalide' in response.content.decode()
