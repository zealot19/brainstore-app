"""User-facing approvals and the machine enrollment endpoint have distinct authority."""
import json
import re
import uuid
import pytest
from django.test import Client
from apps.core.models import Branch
from apps.sync.schema import schema_fingerprint
from apps.tenancy.tests.test_owner_support import owned_company
from apps.tenancy.tests.test_handover import PASSWORD


@pytest.fixture(autouse=True)
def licensed_company(owned_company):
    from apps.plateforme.models import InstalledModule
    from apps.plateforme.services import licences
    from apps.core.crypto import encrypt
    company=owned_company[3].company
    InstalledModule.objects.create(company=company,code="BOOKING",name="Transport",semver="3.1.0",
        licence_key_enc=encrypt(licences.issue(company.code,"BOOKING")))

pytestmark=pytest.mark.django_db(databases="__all__",transaction=True)


def test_owner_issues_a_once_visible_code_and_empty_machine_redeems_it(owned_company):
    from apps.agency.models import PairingCode,AgencyInstallation
    owner=owned_company[3]
    branch=Branch.objects.create(company=owner.company,code="DLA",name="Douala agency",city="Douala")
    owner.default_branch=branch;owner.save(update_fields=["default_branch"])
    client=Client(HTTP_HOST="erp.example.test")
    assert client.post("/amour-mezam/connexion/",{"username":"admin","password":PASSWORD},secure=True).status_code==302
    url="/amour-mezam/configuration/installations/"
    assert client.get(url,secure=True).status_code==200
    response=client.post(url,{"action":"issue","branch":str(branch.pk),"password":PASSWORD,"expires_minutes":15,"offline_hours":72},secure=True)
    assert response.status_code==200
    assert response["Cache-Control"]=="private, no-store"
    code=re.search(rb'[A-Z2-7]{4}(?:-[A-Z2-7]{4}){7}',response.content).group().decode()
    assert code.encode() not in client.get(url,secure=True).content
    assert PairingCode.objects.count()==1
    machine=Client(HTTP_HOST="erp.example.test")
    body={"company_url":"https://erp.example.test/amour-mezam/","code":code,
        "node_identity":{"node_id":str(uuid.uuid4()),"label":"Douala server","version":"3.0.0","schema":schema_fingerprint()}}
    endpoint="/amour-mezam/api/v1/agency/pair/"
    from apps.plateforme.services import licences
    for key in ("", licences.issue(owner.company.code,"BOOKING"), licences.issue("OTHER","ADMIN")):
        body["licence_code"]=key
        assert machine.post(endpoint,json.dumps(body),content_type="application/json",secure=True).status_code==403
        assert not AgencyInstallation.objects.exists()
    body["licence_code"]=licences.issue(owner.company.code,"ADMIN")
    response=machine.post(endpoint,json.dumps(body),content_type="application/json",secure=True)
    assert response.status_code==200,response.content
    assert response.json()["company_id"]==str(owner.company_id)
    assert response.json()["state"]=="ENROLLED" and response.json()["credential"]
    assert response["Cache-Control"]=="private, no-store"
    assert machine.get(endpoint,secure=True).status_code==405
    assert machine.post(endpoint,json.dumps(body),content_type="application/json",secure=True).status_code==403
    assert AgencyInstallation.objects.count()==1


def test_pairing_write_requires_fresh_password(owned_company):
    from apps.agency.models import PairingCode
    client=Client(HTTP_HOST="erp.example.test")
    client.post("/amour-mezam/connexion/",{"username":"admin","password":PASSWORD},secure=True)
    branch=Branch.objects.create(company=owned_company[3].company,code="DLA",name="Douala agency",city="Douala")
    response=client.post("/amour-mezam/configuration/installations/",{"action":"issue","branch":str(branch.pk),"password":"wrong","expires_minutes":15,"offline_hours":72},secure=True)
    assert response.status_code==200 and not PairingCode.objects.exists()
