"""Request-boundary regressions discovered in the project-wide review."""
import pytest
from django.core.exceptions import PermissionDenied
from django.test import RequestFactory

from apps.core.models import Attachment, Currency
from apps.core.screens import CurrencyScreen
from conftest import H, login


def test_bulk_rejects_malformed_identifiers_without_changes(admin_client, seeded):
    currency = Currency.objects.filter(company=seeded, is_local=False).first()
    response = admin_client.post("/configuration/devises/groupe/", {
        "action": "__del", "ids": [str(currency.pk), "not-a-uuid"]}, **H)
    assert response.status_code == 400
    assert Currency.objects.filter(pk=currency.pk).exists()


def test_disabled_edit_endpoint_cannot_be_called_directly(admin_client, seeded):
    from apps.iam.models import User
    request = RequestFactory().get("/", **H)
    request.user = User.objects.get(username="admin")
    request.company = seeded
    screen = CurrencyScreen()
    screen.can_edit = False
    currency = Currency.objects.filter(company=seeded).first()
    with pytest.raises(PermissionDenied):
        screen.edit_view(request, currency.pk)


def test_calculation_requires_write_permission(seeded, client):
    assert login(client, "samsam").status_code == 302
    response = client.post("/rh/conges/calcul/", {}, **H)
    assert response.status_code == 403


def test_attachments_respect_parent_permissions(seeded, client):
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.core.files.storage import default_storage
    from apps.iam.models import User
    target = User.objects.get(username="admin")
    attachment = Attachment(company=seeded, object_type="iam.user", object_id=target.pk,
                            file_name="private.txt", size=7, uploaded_by=target)
    attachment.file = default_storage.save("private.txt", SimpleUploadedFile("private.txt", b"private"))
    attachment.save()
    assert login(client, "samsam").status_code == 302
    assert client.get(f"/ui/pieces-jointes/{attachment.pk}/").status_code == 403
    response = client.post(f"/ui/pieces-jointes/iam.user/{target.pk}/", {
        "file": SimpleUploadedFile("injected.txt", b"injected")}, **H)
    assert response.status_code == 403
    assert Attachment.objects.filter(object_type="iam.user", object_id=target.pk).count() == 1


def test_attachment_target_cannot_be_arbitrary_django_model(admin_client, seeded):
    from django.core.files.uploadedfile import SimpleUploadedFile
    response = admin_client.post(f"/ui/pieces-jointes/core.company/{seeded.pk}/", {
        "file": SimpleUploadedFile("injected.txt", b"injected")}, **H)
    assert response.status_code == 404


def test_attachment_upload_accepts_uuid_path_and_long_filename(admin_client, seeded):
    from django.core.files.uploadedfile import SimpleUploadedFile
    currency = Currency.objects.filter(company=seeded).first()
    name = "evidence-" + "a" * 130 + ".txt"
    response = admin_client.post(f"/ui/pieces-jointes/core.currency/{currency.pk}/", {
        "file": SimpleUploadedFile(name, b"audit evidence")}, **H)
    assert response.status_code == 200
    item = Attachment.objects.get(object_type="core.currency", object_id=currency.pk)
    assert item.file_name == name
    with item.file.open("rb") as stored:
        assert stored.read() == b"audit evidence"
