"""Country setup is repeatable; contact validation never rewrites old history."""
from types import SimpleNamespace

import pytest
from django.core.exceptions import ValidationError

from apps.core.models import Company, CompanySettings, Currency


@pytest.mark.parametrize("value,expected", [
    ("690 00 00 01", "+237690000001"),
    ("222-12-34-56", "+237222123456"),
    ("00237 690000001", "+237690000001"),
    ("237690000001", "+237690000001"),
    ("+33 1 23 45 67 89", "+33123456789"),
    ("", ""),
])
def test_cameroon_contact_normalization(value, expected):
    from apps.tenancy.phones import normalize_phone
    assert normalize_phone(value) == expected


@pytest.mark.parametrize("value", ["69000000", "6900000000", "+23769000000", "+2376900000000", "call690000001", "++237690000001"])
def test_invalid_regular_contact_is_rejected(value):
    from apps.tenancy.phones import normalize_phone
    with pytest.raises(ValidationError):
        normalize_phone(value)


def test_only_supported_country_pack_is_available():
    from apps.tenancy.countries import country_profile
    profile = country_profile("CM")
    assert profile["calling_code"] == "+237"
    assert profile["national_digits"] == 9
    assert profile["languages"] == ["fr-FR", "en-GB"]
    assert profile["statutory_review"] == "REQUIRED"
    assert profile["sector_defaults"] == []
    with pytest.raises(ValueError):
        country_profile("FR")


@pytest.fixture
def configured_company(db):
    company = Company.objects.create(code="CMTEST")
    CompanySettings.objects.create(company=company, name="Amour Mezam", legal_name="Amour Mezam")
    return company


@pytest.mark.django_db
def test_initial_pack_installs_defaults_without_demo_users_or_people(configured_company):
    from apps.tenancy.countries import apply_country, country_profile
    from apps.iam.models import User
    from apps.hr.models import Person
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    settings = CompanySettings.objects.get(company=company)
    assert settings.local_currency_code == "XAF"
    assert settings.timezone == "Africa/Douala"
    assert settings.default_language == "fr-FR"
    assert settings.phone_calling_code == "+237"
    assert settings.phone_national_digits == 9
    assert settings.country_profile_version == country_profile("CM")["version"]
    assert Currency.objects.get(company=company, code="XAF").is_local
    assert not User.objects.exists() and not Person.objects.exists()


@pytest.mark.django_db
def test_rerun_preserves_company_overrides_and_payroll_rule_versions(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.hr.models import Rule, RuleVersion
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    settings = CompanySettings.objects.get(company=company)
    settings.timezone = "Europe/Paris"
    settings.default_language = "en-GB"
    settings.phone_national_digits = 8
    settings.save()
    rule = Rule.objects.create(company=company, code="HISTORY", label="Previously approved", source="return 42000")
    history = RuleVersion.objects.create(rule=rule, version=1, source="return 39000")
    before = list(RuleVersion.objects.values())
    apply_country(company, "CM", actor=None, initial=True)
    settings.refresh_from_db()
    rule.refresh_from_db()
    assert settings.timezone == "Europe/Paris" and settings.default_language == "en-GB"
    assert settings.phone_national_digits == 8
    assert rule.source == "return 42000"
    assert list(RuleVersion.objects.values()) == before
    assert Currency.objects.filter(company=company).count() == 1


@pytest.mark.django_db
def test_legacy_adoption_preserves_existing_regional_settings(configured_company):
    from apps.tenancy.countries import apply_country
    company = configured_company
    settings = CompanySettings.objects.get(company=company)
    settings.timezone = "Europe/Paris"
    settings.default_language = "en-GB"
    settings.local_currency_code = "EUR"
    settings.save()
    apply_country(company, "CM", actor=None, initial=False)
    settings.refresh_from_db()
    assert settings.timezone == "Europe/Paris" and settings.local_currency_code == "EUR"
    assert settings.default_language == "en-GB"


@pytest.mark.django_db
def test_branch_and_hr_forms_normalize_phone_fields_including_phone1(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.core.forms import BranchForm
    from apps.hr.forms import PersonForm
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    request = SimpleNamespace(company=company, user=SimpleNamespace(is_superuser=True))
    data = {"code": "DLA", "name": "Douala", "country_code": "CM", "city": "Douala", "phone": "222 12 34 56"}
    form = BranchForm(data=data, request=request)
    assert form.is_valid(), form.errors
    assert form.save(commit=False).phone == "+237222123456"
    data["phone"] = "69000000"
    assert "phone" in BranchForm(data=data, request=request).errors
    person = PersonForm(data={"phone1": "690 00 00 01"}, request=request)
    person.is_valid()  # Other employee fields are deliberately absent.
    assert person.cleaned_data["phone1"] == "+237690000001"


@pytest.mark.django_db
def test_import_uses_same_phone_rules_as_forms(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.dataio.services import _save_record
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    target = SimpleNamespace(model_label="core.Branch", fields=["code", "name", "country_code", "city", "phone"], natural_key="code")
    data = {"code": "DLA", "name": "Douala", "country_code": "CM", "city": "Douala", "phone": "222 12 34 56"}
    branch = _save_record(target, None, data, {}, company)
    assert branch.phone == "+237222123456"
    data.update(code="BAD", phone="69000000")
    with pytest.raises(ValidationError):
        _save_record(target, None, data, {}, company)


@pytest.mark.django_db
def test_existing_phone_stays_unchanged_until_user_edits_it(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.core.models import Branch
    from apps.core.forms import BranchForm
    company = configured_company
    branch = Branch.objects.create(company=company, code="OLD", name="Existing", city="Douala", phone="12345678")
    apply_country(company, "CM", actor=None, initial=True)
    request = SimpleNamespace(company=company)
    form = BranchForm(data={"code": "OLD", "name": "Renamed", "city": "Douala", "country_code": "CM", "phone": "12345678"},
                      instance=branch, request=request)
    assert form.is_valid(), form.errors
    assert form.save().phone == "12345678"


@pytest.mark.django_db
def test_import_preserves_unchanged_historical_phone_and_requires_foreign_prefix(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.core.models import Branch
    from apps.dataio.services import _save_record
    company = configured_company
    existing = Branch.objects.create(company=company, code="OLD", name="Old branch", country_code="CM", city="Douala", phone="12345678")
    apply_country(company, "CM", actor=None, initial=True)
    target = SimpleNamespace(model_label="core.Branch", fields=["code", "name", "country_code", "city", "phone"], natural_key="code")
    saved = _save_record(target, None, {"code": "OLD", "name": "Renamed"}, {}, company)
    assert saved.phone == "12345678"
    with pytest.raises(ValidationError):
        _save_record(target, None, {"code": "FR", "name": "Paris", "city": "Paris", "country_code": "FR", "phone": "123456789"}, {}, company)
    saved = _save_record(target, None, {"code": "FR", "name": "Paris", "city": "Paris", "country_code": "FR", "phone": "+33 1 23 45 67 89"}, {}, company)
    assert saved.phone == "+33123456789"


@pytest.mark.django_db
def test_ticket_customer_service_uses_country_validation(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.ticketing.services import upsert_customer
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    customer = upsert_customer(company, "Camille", "690 00 00 01")
    assert customer.phone == "+237690000001"
    with pytest.raises(ValidationError):
        upsert_customer(company, "Invalid", "69000000")


@pytest.mark.django_db
def test_country_seed_does_not_assume_a_driver_rotation_or_mutual_scheme(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.hr.seeds import seed_company
    from apps.hr.models import WorkSchedule, Partner, Deduction
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    seed_company(company)
    assert not WorkSchedule.objects.filter(company=company, code="ROUL").exists()
    assert not Partner.objects.filter(company=company, code="SYND").exists()
    assert not Deduction.objects.filter(company=company, code="MUTUELLE").exists()
    assert CompanySettings.objects.get(company=company).country_profile_data["statutory_review"] == "REQUIRED"


@pytest.mark.django_db
@pytest.mark.parametrize("kind", ["BAGGAGE", "PARCEL"])
def test_courier_registration_checks_phone_before_recording_business_effects(seeded, kind):
    from tests_support.booking import setup_booking
    from apps.tenancy.countries import apply_country
    from apps.courier.models import Baggage, Parcel
    from apps.courier.services import register_baggage, register_parcel
    from apps.transport.models import ParcelType
    booking = setup_booking(seeded)
    apply_country(seeded, "CM", actor=None, initial=False)
    parcel_type = ParcelType.objects.get(company=seeded, code="STD")
    if kind == "BAGGAGE":
        instance = Baggage(company=seeded, trip=booking["trip"], type=parcel_type,
                           owner_name="Camille", phone="69000000", weight_kg=1,
                           treasury=booking["desk"], payment_mode="CASH")
        action = register_baggage
    else:
        instance = Parcel(company=seeded, route=booking["route"], to_station=booking["stations"]["YDE"],
                          type=parcel_type, sender_name="Camille", recipient_name="Dominique",
                          sender_phone="690000001", recipient_phone="69000000", weight=1,
                          treasury=booking["desk"], payment_mode="CASH")
        action = register_parcel
    with pytest.raises(ValidationError):
        action(instance, user=booking["admin"], branch=booking["branch"])
    assert not Baggage.objects.exists() and not Parcel.objects.exists()


@pytest.mark.django_db
def test_import_preview_reports_invalid_phone_before_import(configured_company):
    from apps.tenancy.countries import apply_country
    from apps.dataio.models import ImportRoutine, ImportRoutineField
    from apps.dataio.services import validate_rows
    company = configured_company
    apply_country(company, "CM", actor=None, initial=True)
    routine = ImportRoutine.objects.create(company=company, module_code="ADMIN", label="Branches", main_table="core_branch",
                                          headers="Code,Name,Country,City,Phone")
    for position, (column, field) in enumerate(zip(["Code", "Name", "Country", "City", "Phone"], ["code", "name", "country_code", "city", "phone"])):
        ImportRoutineField.objects.create(routine=routine, position=position, source_column=column, target_field=field)
    records, errors, _ = validate_rows(routine, routine.header_list, [["DLA", "Douala", "CM", "Douala", "69000000"]])
    assert any(error["field"] == "Phone" for error in errors)
    records, errors, _ = validate_rows(routine, routine.header_list, [["DLA", "Douala", "CM", "Douala", "690 00 00 01"]])
    assert not errors
    assert records[0][2]["phone"] == "+237690000001"


@pytest.mark.django_db
def test_invalid_sale_phone_is_a_field_error_and_does_not_record_a_ticket(seeded, admin_client):
    from tests_support.booking import setup_booking
    from apps.tenancy.countries import apply_country
    from apps.ticketing.models import Ticket
    booking = setup_booking(seeded)
    apply_country(seeded, "CM", actor=None, initial=False)
    response = admin_client.post("/transport/billetterie/vente/encaisser/", {
        "trip": booking["trip"].pk, "seat": "1", "dest": booking["stations"]["YDE"].pk,
        "desk": booking["desk"].pk, "name": "Camille", "phone": "69000000", "received": "6000", "mode": "CASH",
    }, HTTP_X_REQUESTED_WITH="fetch")
    assert response.status_code == 422
    assert response.json()["field"] == "phone"
    assert not Ticket.objects.exists()


@pytest.mark.django_db
def test_derived_old_ticket_phone_reports_inline_error_on_new_baggage(seeded, admin_client):
    from tests_support.booking import setup_booking
    from apps.tenancy.countries import apply_country
    from apps.ticketing.services import sell
    from apps.courier.models import Baggage
    from apps.transport.models import ParcelType
    booking = setup_booking(seeded)
    ticket, _ = sell(user=booking["admin"], trip=booking["trip"], seat=1, to_station=booking["stations"]["YDE"],
                     trip_type="ONE_WAY", passenger={"name": "Camille", "phone": "690000001"},
                     payment_mode="CASH", treasury=booking["desk"], amount_received=6000)
    ticket.phone = "12345678"  # An unchanged historical source value.
    ticket.save(update_fields=["phone"])
    apply_country(seeded, "CM", actor=None, initial=False)
    response = admin_client.post("/transport/bagages/bagages/nouveau/", {
        "trip": booking["trip"].pk, "ticket": ticket.pk,
        "type": ParcelType.objects.get(company=seeded, code="STD").pk, "count": 1,
        "declared_value": 0, "weight_kg": "1", "payment_mode": "CASH", "treasury": booking["desk"].pk,
    }, HTTP_X_REQUESTED_WITH="fetch")
    assert response.status_code == 422
    assert "phone" in response.context["form"].errors
    assert not Baggage.objects.exists()
