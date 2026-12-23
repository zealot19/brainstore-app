"""QA-LOCAL-20261223-A DEF-017: a business-module licence's agency and user caps are enforced."""
import pytest

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.core.services.references import save_branch
from apps.iam.models import User
from apps.iam.services.users import check_user_licence
from apps.plateforme.models import InstalledModule


def test_business_module_agency_cap_blocks_an_extra_agency(seeded):
    from tests_support.booking import setup_booking
    setup_booking(seeded)
    booking = InstalledModule.objects.get(company=seeded, code='BOOKING')
    active = Branch.objects.filter(company=seeded, status=Branch.ACTIVE).count()
    booking.licence_max_branches = active
    booking.save(update_fields=['licence_max_branches'])
    with pytest.raises(BusinessError) as error:
        save_branch(Branch(company=seeded, code='QA3', name='Troisième'), True)
    assert error.value.code == 'LICENCE_MODULE_LIMIT' and booking.display_name in error.value.message
    booking.licence_max_branches = active + 1
    booking.save(update_fields=['licence_max_branches'])
    save_branch(Branch(company=seeded, code='QA3', name='Troisième'), True)


def test_business_module_user_cap_blocks_an_extra_user(seeded):
    from tests_support.booking import setup_booking
    setup_booking(seeded)
    booking = InstalledModule.objects.get(company=seeded, code='BOOKING')
    booking.licence_max_users = User.objects.filter(company=seeded, status__in=[User.ACTIVE, User.LOCKED]).count()
    booking.save(update_fields=['licence_max_users'])
    with pytest.raises(BusinessError) as error:
        check_user_licence(seeded)
    assert error.value.code == 'LICENCE_MODULE_LIMIT'
