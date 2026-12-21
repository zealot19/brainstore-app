import json
from pathlib import Path
from django.core.management.base import BaseCommand,CommandError
from apps.tenancy.commands import TenantCommand
from apps.core.models import Company
from apps.plateforme.services.recovery import recovery_inventory,compare_inventory

class Command(TenantCommand):
    help='Read-only recovery inventory; --compare verifies restored records and referenced files.'
    def add_arguments(self,parser):
        parser.add_argument('--company',required=True)
        parser.add_argument('--output',required=True)
        parser.add_argument('--compare',help='Expected inventory captured before the snapshot')
    def handle(self,*args,**options):
        company=Company.objects.filter(code=options['company']).first()
        if company is None:raise CommandError('Unknown company')
        inventory=recovery_inventory(company)
        target=Path(options['output'])
        if target.exists():raise CommandError('Output already exists; choose a new file')
        target.write_text(json.dumps(inventory,sort_keys=True,indent=2))
        self.stdout.write('Read-only inventory written: '+str(target))
        if options['compare']:
            expected=json.loads(Path(options['compare']).read_text())
            result=compare_inventory(expected,inventory)
            self.stdout.write(json.dumps(result))
            if not result['matches']:raise CommandError('Recovery inventory differs; review before resuming service')
