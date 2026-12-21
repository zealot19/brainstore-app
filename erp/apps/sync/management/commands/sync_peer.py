"""Provisioning is local-only; replica tokens can never create more peer authority."""
import hashlib
import secrets
from datetime import timedelta
from django.apps import apps
from django.core.exceptions import ValidationError, PermissionDenied
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.commands import TenantCommand
from apps.tenancy import db as transaction
from django.utils import timezone
from apps.core.models import Branch
from apps.sync.models import SyncPeer
from apps.sync import registry
from apps.sync.security import scope_queryset, _WRITABLE


class Command(TenantCommand):
    help='Provision/revoke a company and branch scoped replica; prints a new credential once.'

    def add_arguments(self,parser):
        parser.add_argument('--node',required=True)
        parser.add_argument('--branch')
        parser.add_argument('--read',nargs='+',default=[])
        parser.add_argument('--write',nargs='*',default=[])
        parser.add_argument('--expires-days',type=int,default=90)
        parser.add_argument('--revoke',action='store_true')

    @transaction.atomic
    def handle(self,*args,**options):
        if options['revoke']:
            count=SyncPeer.objects.filter(node_id=options['node'],revoked_at__isnull=True).update(revoked_at=timezone.now())
            self.stdout.write(f'{count} peer revoked.');return
        if not 1<=options['expires_days']<=365:raise CommandError('Expiry must be 1–365 days.')
        try:branch=Branch.objects.select_related('company').get(pk=options['branch'])
        except (Branch.DoesNotExist,ValidationError,ValueError):raise CommandError('A valid branch UUID is required.')
        if SyncPeer.objects.filter(node_id=options['node']).exists():raise CommandError('Node already exists; revoke it and provision a new node identity.')
        raw=secrets.token_urlsafe(48)
        peer=SyncPeer(company=branch.company,branch=branch,node_id=options['node'],
            token_digest=hashlib.sha256(raw.encode()).hexdigest(),read_entities=options['read'],write_entities=options['write'],
            expires_at=timezone.now()+timedelta(days=options['expires_days']))
        try:
            peer.full_clean()
            for label in peer.read_entities:scope_queryset(apps.get_model(label),peer)
            for label in peer.write_entities:
                spec=registry.spec_for(label)
                if label not in _WRITABLE or (spec and spec.direction==registry.DOWN):raise PermissionDenied
        except (ValidationError,LookupError,PermissionDenied):raise CommandError('Invalid peer scope or writable configuration entity.')
        peer.save()
        self.stdout.write(f'NODE_ID={peer.node_id}\nNODE_AGENCY_ID={branch.pk}\nSYNC_TOKEN={raw}')
        self.stdout.write('Store this credential securely. It will not be displayed again.')
