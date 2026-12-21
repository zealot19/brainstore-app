"""Initialize a dedicated empty control database without printing credentials."""
import getpass
import os
from pathlib import Path
import stat

from django.core.exceptions import ImproperlyConfigured, ValidationError
from django.core.management.base import BaseCommand, CommandError

from apps.core.errors import BusinessError
from apps.tenancy.bootstrap import initialize_platform


class Command(BaseCommand):
    help = "Initialize the General Administrator in an empty dedicated SaaS control database."

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)
        parser.add_argument("--email", required=True)
        parser.add_argument("--last-name", default="GENERAL ADMINISTRATOR")
        parser.add_argument("--password-file", help="Private UTF-8 password file; otherwise prompt securely.")

    def handle(self, *args, **options):
        if options.get("password_file"):
            path = Path(options["password_file"]).resolve()
            try:
                if os.name != "nt" and stat.S_IMODE(path.stat().st_mode) & 0o077:
                    raise CommandError("Password file must be private to its owner (0600).")
                password = path.read_text(encoding="utf-8").rstrip("\r\n")
            except OSError:
                raise CommandError("Cannot read the private password file.") from None
        else:
            password = getpass.getpass("General Administrator password: ")
            if password != getpass.getpass("Confirm password: "):
                raise CommandError("Passwords do not match.")
        try:
            initialize_platform(options["username"], options["email"], password, options["last_name"])
        except (ValidationError, ImproperlyConfigured, BusinessError) as error:
            details = getattr(error, "messages", None)
            raise CommandError("; ".join(details) if details else str(error)) from None
        self.stdout.write(self.style.SUCCESS("General Administrator initialized. Open /platform/connexion/."))
