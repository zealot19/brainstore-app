import time
from django.conf import settings

from django.core.management.base import BaseCommand, CommandError
from apps.plateforme.services import jobs


class Command(BaseCommand):
    help = 'Run durable jobs once, or poll for a bounded number of seconds.'

    def add_arguments(self, parser):
        parser.add_argument('--once', action='store_true')
        parser.add_argument('--max-seconds', type=float, default=60)
        parser.add_argument('--poll-seconds', type=float, default=2)

    def handle(self, *args, **options):
        if options['max_seconds'] <= 0 or not 0 < options['poll_seconds'] <= 60:
            raise CommandError('Use positive max-seconds and poll-seconds in (0, 60].')
        deadline = time.monotonic() + options['max_seconds']
        count = 0
        def cycle(_tenant=None):
            job = jobs.claim_next()
            if job:
                jobs.execute(job)
                return 1
            return 0
        while True:
            if getattr(settings, "SAAS_ENABLED", False):
                from apps.tenancy.workers import for_each_tenant
                processed = sum(value or 0 for value in for_each_tenant(cycle, continue_on_error=True))
            else:
                processed = cycle()
            count += processed
            if options['once'] or time.monotonic() >= deadline:
                break
            if not processed:
                time.sleep(min(options['poll_seconds'], max(0, deadline - time.monotonic())))
        self.stdout.write(f'{count} job(s) processed')
