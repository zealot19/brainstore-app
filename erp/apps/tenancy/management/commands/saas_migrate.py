"""Explicit existing-deployment upgrades using the established schema worker role."""
from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand,CommandError
from django.db import DatabaseError
from apps.core import context
from apps.tenancy.capture import company_operation
from apps.tenancy.context import current_scope,TenantScope,tenant_scope
from apps.tenancy.databases import register_database
from apps.tenancy.infrastructure import migrate_company_schema,read_manifest
from apps.tenancy.models import PlatformAuthority,Tenant
from apps.tenancy.workers import system_context


class Command(BaseCommand):
    help='Upgrade explicitly selected existing SaaS schemas after operator backups; never runs on agency nodes.'

    def add_arguments(self,parser):
        targets=parser.add_mutually_exclusive_group(required=True)
        targets.add_argument('--control',action='store_true',help='Upgrade the initialized central control database only.')
        targets.add_argument('--tenant',metavar='SLUG',help='Upgrade one READY company using its protected deployment manifest.')
        targets.add_argument('--all-tenants',action='store_true',help='Upgrade every READY company; stop on first failure.')
        parser.add_argument('--backup-confirmed',action='store_true',help='Attest that writes are stopped and native database/files/keys backups are verified.')

    def handle(self,*args,**options):
        if not getattr(settings,'SAAS_ENABLED',False) or getattr(settings,'AGENCY_MODE',False):
            raise CommandError('Use dedicated online SaaS settings, never agency settings.')
        scope=current_scope()
        if (scope is not None and scope.mode!='control') or context.get_request() is not None:
            raise CommandError('Schema upgrades require an operator command outside employee/HTTP scope.')
        selected=sum(bool(options.get(name)) for name in ('control','tenant','all_tenants'))
        if selected!=1:
            raise CommandError('Select exactly one of --control, --tenant or --all-tenants.')
        if not options.get('control') and not options.get('backup_confirmed'):
            raise CommandError('Tenant upgrades require --backup-confirmed after verified backups and stopped writes.')
        with system_context(),tenant_scope(TenantScope.control()):
            try:
                initialized=PlatformAuthority.objects.using('default').filter(pk=1).exists()
            except DatabaseError:
                raise CommandError('The control database must already be initialized with saas_init.') from None
            if not initialized:
                raise CommandError('Initialize the designated PlatformAuthority before upgrading an existing deployment.')
            if options.get('control'):
                try:
                    call_command('migrate',database='default',interactive=False,verbosity=0)
                except Exception as error:
                    raise CommandError('Control schema upgrade failed ('+type(error).__name__+'); services must remain stopped.') from None
                self.stdout.write(self.style.SUCCESS('Control schema upgraded. Tenant schemas have not been changed.'))
                return
            tenants=Tenant.objects.filter(status=Tenant.Status.READY).order_by('slug')
            if options.get('tenant'):
                tenants=tenants.filter(slug=options['tenant'])
            identifiers=list(tenants.values_list('pk',flat=True))
            if options.get('tenant') and not identifiers:
                raise CommandError('No READY company matches the selected slug.')
            for identifier in identifiers:
                try:
                    tenant=Tenant.objects.get(pk=identifier,status=Tenant.Status.READY)
                    alias=register_database(tenant)
                    with tenant_scope(TenantScope(tenant.pk,tenant.slug,alias,cache_epoch=tenant.cache_epoch)),company_operation(exclusive=True):
                        # Existing infrastructure selects its privileged schema
                        # alias and restores least-authority application grants.
                        migrate_company_schema(tenant,read_manifest(tenant))
                except Exception as error:
                    raise CommandError('Company '+str(identifier)+' schema upgrade failed ('+type(error).__name__+'); services must remain stopped.') from None
                self.stdout.write(self.style.SUCCESS('Company '+str(identifier)+' schema upgraded.'))
            self.stdout.write('Upgraded '+str(len(identifiers))+' READY company schema(s). Other states were not upgraded.')
