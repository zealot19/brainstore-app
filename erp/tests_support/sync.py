"""Explicit identities for protocol tests; never a global-token bypass."""
import hashlib
from datetime import timedelta
from django.utils import timezone
from apps.sync.models import SyncPeer


def provision_peer(company,branch,token='test-scoped-peer-credential'):
    return SyncPeer.objects.create(company=company,branch=branch,node_id='test-peer',
        token_digest=hashlib.sha256(token.encode()).hexdigest(),read_entities=['core.company','core.branch'],
        write_entities=[],expires_at=timezone.now()+timedelta(days=1))
