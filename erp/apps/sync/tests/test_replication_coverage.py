"""Every branch-owned table reaches the agency: a scope refusal silently drops it."""
import uuid

from django.apps import apps
from django.core.exceptions import PermissionDenied

from apps.sync import membership
from apps.sync.models import SyncPeer
from apps.sync.security import _BRANCH_PATH, scope_queryset

# Company-level records with no branch owner; deliberately kept online.
COMPANY_ONLY = {'core.attachment', 'hr.partner', 'payroll.payperiod', 'payroll.payrun', 'payroll.payment',
                'payroll.dipedeclaration', 'business.numbering'}


def _peer():
    return SyncPeer(company_id=uuid.uuid4(), branch_id=uuid.uuid4())


def test_every_branch_owned_table_has_a_replication_scope():
    refused = []
    for model in membership.syncable_models():
        label = model._meta.label_lower
        if label in COMPANY_ONLY:
            continue
        owned = label in _BRANCH_PATH or any(f.name == 'branch' for f in model._meta.concrete_fields)
        if not owned:
            continue
        try:
            scope_queryset(model, _peer())
        except PermissionDenied:
            refused.append(label)
    assert refused == []


def test_child_rows_follow_their_named_parent():
    for label, parent in [('business.documentline', 'business_document'), ('ticketing.loyaltymove', 'ticketing_customer'),
                          ('courier.parcelevent', 'courier_parcel'), ('business.allocation', 'business_settlement')]:
        sql = str(scope_queryset(apps.get_model(label), _peer()).query)
        assert f'"{parent}"."company_id"' in sql
