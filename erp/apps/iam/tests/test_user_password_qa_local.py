"""QA-LOCAL-20261223-A DEF-018: a new user needs a password or an address for the activation link."""
import pytest

from apps.core.errors import BusinessError
from apps.core.models import Branch
from apps.iam.models import User
from apps.iam.services.users import save_user


def test_new_user_without_password_or_email_is_refused(seeded):
    admin = User.objects.get(company=seeded, username='admin')
    user = User(company=seeded, username='qa.nopass', last_name='QA', default_branch=Branch.objects.filter(company=seeded).first())
    with pytest.raises(BusinessError) as error:
        save_user(user, actor=admin, is_new=True)
    assert error.value.code == 'PASSWORD_OR_EMAIL' and error.value.field == 'new_password'
    assert not User.objects.filter(username='qa.nopass').exists()
