"""QA-LOCAL-20261223-A DEF-007: a duplicate article or warehouse code is a field message, not a server error."""
import pytest

from apps.business import models as M
from apps.business.services import assign_code, numbering
from apps.core.errors import BusinessError
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


@pytest.mark.parametrize('mode', ['AUTO', 'SEMI', 'MANUAL'])
@pytest.mark.parametrize('key, model, field', [('article', M.Article, 'ref'), ('magasin', M.Warehouse, 'code')])
def test_typed_existing_code_is_refused_in_every_numbering_mode(biz, mode, key, model, field):
    company = biz['admin'].company
    existing = getattr(model.objects.filter(company=company).first(), field)
    n = numbering(company, key)
    n.mode = mode
    n.save()
    obj = model(company=company)
    setattr(obj, field, existing)
    exists = lambda value: model.objects.filter(company=company, **{field: value}).exists()
    typed = existing if mode == 'AUTO' else existing.lower()
    with pytest.raises(BusinessError) as error:
        assign_code(company, key, obj, field, typed, exists=exists)
    assert error.value.code == 'CODE_EXISTS' and error.value.field == field
