"""Offline native recovery verification into a new isolated destination."""
import json
import os
from pathlib import Path
import stat
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.restore_verify import verify_company_export


class Command(BaseCommand):
    help = "Verify a company export into a new directory; never activate it."

    def add_arguments(self, parser):
        parser.add_argument("archive")
        parser.add_argument("destination")
        parser.add_argument("--recovery-file", required=True)
        parser.add_argument("--postgres-config", help="Private dedicated verifier connection JSON")

    def handle(self, **options):
        definition = None
        if options.get("postgres_config"):
            path = Path(options["postgres_config"])
            if path.is_symlink() or (os.name != "nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
                raise CommandError("Verifier credentials must be private")
            definition = json.loads(path.read_text())
        report = verify_company_export(options["archive"], options["destination"], recovery_file=options["recovery_file"], postgres=definition)
        self.stdout.write(json.dumps({key: report[key] for key in ("verified", "company_id", "state", "completeness")}))
