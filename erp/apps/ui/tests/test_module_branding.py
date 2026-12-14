import pytest

from apps.core.module_names import module_label
from apps.iam.models import ModuleCatalog
from apps.plateforme import manifests
from apps.plateforme.models import InstalledModule
from apps.ui import i18n
from apps.ui.registry import MODULES


@pytest.mark.parametrize("code,label", [
    ("ADMIN", "Pilotis · Administration"),
    ("BOOKING", "Transvia · Transport"),
    ("HRPAYROLL", "Talencia · RH & Paie"),
    ("ACCOUNTING", "Equilibra · Comptabilité"),
    ("BUSINESS", "Mercantis · Commerce & Stock"),
])
def test_navigation_manifests_and_restored_records_use_current_names(code, label):
    assert dict(MODULES)[code] == label
    assert manifests.get(code)["name"] == label
    # Legacy rows restored after the data migration still render the current brand.
    installed = InstalledModule(code=code, name="Legacy publisher name")
    assert str(installed) == label
    assert installed.short == label[:2]
    assert str(ModuleCatalog(code=code, name="Legacy catalog name")) == label
    assert installed.name == "Legacy publisher name"


def test_unknown_extension_keeps_its_publisher_name():
    assert str(InstalledModule(code="EXTENSION", name="Partner Analytics")) == "Partner Analytics"
    assert module_label("EXTENSION") == "EXTENSION"


def test_brand_descriptions_translate_and_import_codes_stay_compatible():
    from apps.accounting.models import ImportBatch
    assert [code for code, _ in ImportBatch.MODULES] == ["G_BOOKING", "G_HR", "G_BUSINESS"]
    assert i18n.catalog("en")("Talencia · RH & Paie") == "Talencia · HR & Payroll"
    assert i18n.catalog("en")("Equilibra · Comptabilité") == "Equilibra · Accounting"
    assert i18n.catalog("en")("Mercantis · Commerce & Stock") == "Mercantis · Commerce & Inventory"


@pytest.mark.parametrize("code,english", [
    ("HRPAYROLL", "Talencia · HR & Payroll"),
    ("ACCOUNTING", "Equilibra · Accounting"),
    ("BUSINESS", "Mercantis · Commerce & Inventory"),
])
def test_typed_confirmation_accepts_the_users_translated_label(code, english):
    from types import SimpleNamespace
    from apps.plateforme.services.names import matches_module_name
    module = InstalledModule(code=code, name="Old name")
    user = SimpleNamespace(language="en")
    assert matches_module_name(module, english, user)
    assert matches_module_name(module, module.display_name, user)
    assert not matches_module_name(module, "Old name", user)
    assert not matches_module_name(module, "Another module", user)
    assert not matches_module_name(module, english)
