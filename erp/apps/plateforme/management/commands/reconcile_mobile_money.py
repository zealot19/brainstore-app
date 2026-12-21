"""Bounded polling; never invent or resubmit a payment reference."""
import json
from django.core.management.base import BaseCommand,CommandError
from apps.tenancy.commands import TenantCommand
from django.utils import timezone
from apps.core.models import Company
from apps.treasury.models import MobileMoneyIntent
from apps.treasury.momo import reconcile

class Command(TenantCommand):
    help='Verify due Mobile Money references with the authenticated provider; no automatic new charges.'
    def add_arguments(self,parser):
        parser.add_argument('--company',required=True)
        parser.add_argument('--limit',type=int,default=50)
    def handle(self,*args,**options):
        if not 1<=options['limit']<=500:raise CommandError('Limit must be between 1 and 500')
        company=Company.objects.filter(code=options['company']).first()
        if company is None:raise CommandError('Unknown company')
        rows=MobileMoneyIntent.objects.filter(company=company,state__in=['PENDING','REVIEW'],next_check_at__lte=timezone.now()).order_by('next_check_at')[:options['limit']]
        totals={}
        for row in rows:
            result=reconcile(row)
            totals[result.state]=totals.get(result.state,0)+1
        self.stdout.write(json.dumps(totals,sort_keys=True))
