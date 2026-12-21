from django.core.management.base import BaseCommand,CommandError
from apps.tenancy.commands import TenantCommand
from apps.core.models import Company
from apps.sync import services

class Command(TenantCommand):
    help="Bootstrap one explicitly selected company's scoped branch snapshot."
    def add_arguments(self,parser):parser.add_argument('--company',required=True)
    def handle(self,*args,**options):
        company=Company.objects.filter(code=options['company']).first()
        if company is None:raise CommandError('Unknown company')
        try:n=services.bootstrap(company)
        except services.SyncUnavailable as error:raise CommandError(str(error)) from error
        self.stdout.write(f'Bootstrap terminé : {n} enregistrement(s) appliqués.')
