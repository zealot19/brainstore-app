"""QA-LOCAL-20261223-A DEF-013: a warehouse keeper moves stock only in their own branch's warehouses."""
import pytest
from django.test import RequestFactory

from apps.business import models as M
from apps.business.views import operable_warehouses
from apps.core.models import Branch
from tests_support.business import setup_business


@pytest.fixture
def biz(seeded):
    return setup_business(seeded)


def as_keeper(user, *branches):
    rq = RequestFactory().get('/')
    user.is_superuser = False
    user.has_priv = lambda code: code != 'BOOKING.portee.all_branches'
    user.branches.set(branches)
    rq.user, rq.company = user, user.company
    return rq


def test_keeper_cannot_operate_another_branch_warehouse(biz):
    company = biz['admin'].company
    other = Branch.objects.create(company=company, code='BDA', name='Bamenda')
    bamenda = M.Warehouse.objects.create(company=company, code='MAG-BDA', name='Bamenda', branch=other)
    douala = biz['wh']
    douala.branch = biz['branch']
    douala.save(update_fields=['branch'])
    keeper = as_keeper(biz['admin'], biz['branch'])
    allowed = set(operable_warehouses(keeper))
    assert douala in allowed and bamenda not in allowed


def test_assigned_managers_restrict_a_warehouse_to_them(biz):
    company = biz['admin'].company
    from apps.iam.models import User
    manager = User.objects.exclude(pk=biz['admin'].pk).filter(company=company).first()
    biz['wh'].managers.add(manager)
    keeper = as_keeper(biz['admin'], biz['branch'])
    assert biz['wh'] not in set(operable_warehouses(keeper))


def test_warehouse_keeper_receives_orders_with_the_stock_right(biz):
    """DEF-012: receiving goods needs the stock entry right, not the buyer's commercial rights."""
    from apps.business.docscreens import SCREENS, screen_id
    screens = {screen.id: screen for screen in SCREENS}
    screen_by_id = screens.__getitem__
    rq = as_keeper(biz['admin'], biz['branch'])
    rights = {'BUSINESS.achats.read', 'BUSINESS.inventaire.entry'}
    rq.user.has_priv = lambda code: code in rights
    order = screen_by_id(screen_id('PURCHASE', 'ORDER'))
    delivery = screen_by_id(screen_id('PURCHASE', 'DELIVERY'))
    assert order.has(rq, '.convert:DELIVERY') and not order.has(rq, '.convert:INVOICE')
    assert delivery.has(rq, '.create') and delivery.has(rq, '.validate')
    assert not delivery.has(rq, '.cancel') and not order.has(rq, '.create')
    sale_delivery = screen_by_id(screen_id('SALE', 'DELIVERY'))
    assert not sale_delivery.has(rq, '.validate')  # delivering to customers needs the exit right
