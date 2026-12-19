import json
from django.core.management.base import BaseCommand,CommandError
from apps.core.models import Company
from apps.plateforme.services.recovery import recovery_status

class Command(BaseCommand):
    help='Report recovery gaps without exposing credentials. Exit nonzero with --strict if gaps exist.'
    def add_arguments(self,parser):
        parser.add_argument('--company',required=True,help='Company code')
        parser.add_argument('--strict',action='store_true')
    def handle(self,*args,**options):
        company=Company.objects.filter(code=options['company']).first()
        if company is None:raise CommandError('Unknown company')
        report=recovery_status(company)
        self.stdout.write(json.dumps(report,ensure_ascii=False,indent=2))
        if options['strict'] and not report['ready']:raise CommandError('Recovery readiness gaps remain')
