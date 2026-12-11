from decimal import Decimal

import pytest
from django.core.management import call_command
from django.core.management.base import CommandError
from django.urls import reverse

from apps.core.models import Company, CompanySettings
from apps.iam.models import User

pytestmark = pytest.mark.django_db


def operator(client):
    from apps.plateforme.models import PlatformOperatorGrant
    PlatformOperatorGrant.bind_credentials(User.objects.get(username="admin"))
    return client


def package_data(**changes):
    data = dict(code="GROWTH", name="Croissance", currency_code="XAF", price_monthly="25000", price_yearly="250000",
                max_users="15", max_agencies="3", has_api_access="on", is_active="on")
    return {**data, **changes}


def institution_data(**changes):
    data = dict(code="SECOND", name="Seconde société", legal_name="Seconde SARL", city="Douala", country_code="CM",
                admin_username="second-admin", admin_email="second@example.test", admin_last_name="ADMIN",
                admin_password="StrongPassword#2026", is_active="on", slogan="Voyagez bien", legal_form="SARL",
                cnps_number="CNPS22", vat_number="TVA22", postal_code="12345")
    return {**data, **changes}


def test_company_superuser_cannot_read_or_create_global_records(admin_client, seeded):
    assert not getattr(User.objects.get(username="admin"), "is_platform_operator", False)
    for name in ("institutions", "institution-new", "packages", "package-new"):
        url = reverse("plateforme:" + name)
        assert admin_client.get(url).status_code == 403
        assert admin_client.post(url, institution_data(is_platform_operator="on")).status_code == (403 if name.endswith("-new") else 405)
    assert Company.objects.count() == 1


def test_package_editor_has_real_commercial_fields_without_touching_licences(admin_client, seeded):
    from apps.plateforme.models import CommercialPackage, InstalledModule
    client = operator(admin_client)
    before = list(InstalledModule.objects.values("id", "licence_key_enc", "licence_max_users"))
    response = client.post(reverse("plateforme:package-new"), package_data())
    assert response.status_code == 302
    package = CommercialPackage.objects.get(code="GROWTH")
    listing = client.get(reverse("plateforme:packages"))
    assert listing.status_code == 200 and "Croissance" in listing.content.decode()
    assert package.price_monthly == Decimal("25000")
    assert package.price_yearly == Decimal("250000")
    assert (package.max_users, package.max_agencies, package.has_api_access) == (15, 3, True)
    assert list(InstalledModule.objects.values("id", "licence_key_enc", "licence_max_users")) == before
    assert client.post(reverse("plateforme:package-edit", args=[package.pk]), package_data(price_monthly="-1")).status_code == 200
    package.refresh_from_db()
    assert package.price_monthly == Decimal("25000")


def test_operator_can_provision_and_manage_institution_without_signed_business_licence(admin_client, seeded):
    from apps.plateforme.models import CommercialPackage, InstitutionCommercialProfile, InstalledModule
    client = operator(admin_client)
    package = CommercialPackage.objects.create(**{k: v for k, v in dict(code="PLAN", name="Plan").items()})
    response = client.post(reverse("plateforme:institution-new"), institution_data(package=str(package.pk)))
    assert response.status_code == 302, response.context["form"].errors
    company = Company.objects.get(code="SECOND")
    listing = client.get(reverse("plateforme:institutions"))
    assert listing.status_code == 200 and "Seconde société" in listing.content.decode()
    assert company.settings.cnps_number == "CNPS22"
    assert company.settings.slogan == "Voyagez bien"
    assert InstitutionCommercialProfile.objects.get(company=company).package == package
    admin = User.objects.get(username="second-admin")
    assert admin.company == company and admin.default_branch.company == company
    assert admin.is_superuser and not admin.is_platform_operator and admin.must_change_password
    assert admin.check_password("StrongPassword#2026")
    assert list(InstalledModule.objects.filter(company=company).values_list("code", flat=True)) == ["ADMIN"]
    edit = reverse("plateforme:institution-edit", args=[company.pk])
    assert client.get(edit).status_code == 200
    response = client.post(edit, institution_data(name="Nouveau nom", package=str(package.pk), is_platform_operator="on"))
    assert response.status_code == 302
    company.settings.refresh_from_db()
    assert company.settings.name == "Nouveau nom"
    assert company.settings.versions.count() == 1
    admin.refresh_from_db()
    assert not admin.is_platform_operator


def test_provision_validation_creates_no_partial_institution(admin_client, seeded):
    client = operator(admin_client)
    response = client.post(reverse("plateforme:institution-new"), institution_data(admin_username="admin"))
    assert response.status_code == 200
    assert not Company.objects.filter(code="SECOND").exists()


def test_company_settings_form_exposes_legal_metadata(seeded):
    from apps.core.forms import SettingsForm
    form = SettingsForm(instance=seeded.settings, company=seeded)
    assert {"slogan", "legal_form", "cnps_number", "vat_number", "postal_code"} <= set(form.fields)


def test_operator_assignment_requires_explicit_command(admin_client, seeded):
    user = User.objects.get(username="admin")
    call_command("platform_operator", user.username, grant=True)
    user.refresh_from_db()
    assert user.is_platform_operator
    call_command("platform_operator", user.username, revoke=True)
    user.refresh_from_db()
    assert not user.is_platform_operator
    with pytest.raises(CommandError):
        call_command("platform_operator", user.username)


def test_inactive_institution_blocks_new_and_existing_sessions(admin_client, seeded):
    from apps.iam.backends import UsernameOrEmailBackend
    user = User.objects.get(username="admin")
    Company.objects.filter(pk=seeded.pk).update(is_active=False)
    assert UsernameOrEmailBackend().get_user(user.pk) is None
    assert admin_client.get(reverse("plateforme:dashboard")).status_code == 302
    from django.test import Client
    fresh_client = Client()
    response = fresh_client.post("/connexion/", {"username": "admin", "password": "Brainstore@2026"})
    assert response.status_code == 200
    assert "_auth_user_id" not in fresh_client.session
    Company.objects.filter(pk=seeded.pk).update(is_active=True)
    response = admin_client.post("/connexion/", {"username": "admin", "password": "Brainstore@2026"})
    assert response.status_code == 302
    assert "_auth_user_id" in admin_client.session


def test_synced_user_payload_cannot_grant_platform_authority(seeded):
    from apps.sync.apply import apply_change
    from apps.sync.registry import is_syncable
    from apps.iam.forms import UserForm
    user = User.objects.get(username="admin")
    result = apply_change(dict(entity="iam.user", object_id=str(user.pk), op="upsert",
                               payload={"is_platform_operator": True, "first_name": "Synced"}))
    assert result == "applied"
    user.refresh_from_db()
    assert user.first_name == "Synced"
    assert not user.is_platform_operator
    assert "is_platform_operator" not in UserForm.base_fields
    assert not is_syncable("plateforme.platformoperatorgrant")


def test_operator_cannot_disable_own_home_institution(admin_client, seeded):
    client = operator(admin_client)
    response = client.post(reverse("plateforme:institution-edit", args=[seeded.pk]),
                           institution_data(code=seeded.code, is_active=""))
    assert response.status_code == 200
    assert response.context["form"].non_field_errors()
    seeded.refresh_from_db()
    assert seeded.is_active


def test_global_administration_models_are_excluded_from_actual_sync_membership():
    from apps.sync.membership import is_syncable
    assert not is_syncable("plateforme.CommercialPackage")
    assert not is_syncable("plateforme.InstitutionCommercialProfile")
    assert not is_syncable("plateforme.PlatformOperatorGrant")


def test_tenant_password_change_cannot_inherit_existing_operator_grant(admin_client, seeded):
    operator(admin_client)
    user = User.objects.get(username="admin")
    assert user.is_platform_operator
    user.set_password("TenantChosenPassword#2026")
    user.save(update_fields=["password"])
    user.refresh_from_db()
    assert not user.is_platform_operator


def test_valid_operator_self_password_change_preserves_authority(admin_client, seeded):
    operator(admin_client)
    response = admin_client.post("/mot-de-passe/changer/", {"old": "Brainstore@2026", "new": "OperatorChanged#2026",
                                                           "confirm": "OperatorChanged#2026"})
    assert response.status_code == 302
    assert User.objects.get(username="admin").is_platform_operator


def test_tenant_admin_cannot_edit_or_reset_granted_operator_identity(admin_client, seeded):
    from django.core.exceptions import PermissionDenied
    from apps.iam.services import users
    operator(admin_client)
    actor = User.objects.get(username="samsam")
    actor.is_superuser = True
    actor.save(update_fields=["is_superuser"])
    target = User.objects.get(username="admin")
    original_email = target.work_email
    target.work_email = "tenant-controlled@example.test"
    with pytest.raises(PermissionDenied):
        users.save_user(target, actor=actor, password="TenantChosenPassword#2026")
    target.refresh_from_db()
    assert target.work_email == original_email and target.check_password("Brainstore@2026")
    with pytest.raises(PermissionDenied):
        users.reset_password(target, actor=actor)



def test_synced_password_cannot_take_over_locally_granted_operator(admin_client, seeded):
    from apps.sync.apply import apply_change
    from django.contrib.auth.hashers import make_password
    operator(admin_client)
    user = User.objects.get(username="admin")
    assert user.is_platform_operator
    apply_change(dict(entity="iam.user", object_id=str(user.pk), op="upsert",
                      payload={"password": make_password("SyncedChosenPassword#2026")}))
    user.refresh_from_db()
    assert user.check_password("SyncedChosenPassword#2026")
    assert not user.is_platform_operator
