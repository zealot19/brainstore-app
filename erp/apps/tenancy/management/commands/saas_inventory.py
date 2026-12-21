"""Produce a read-only legacy company inventory, never a live migration."""
import json
import os
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.migration import inventory_company, register_legacy_source


class Command(BaseCommand):
    help = "Inventory a legacy company without writing to the source database."

    def add_arguments(self, parser):
        selector = parser.add_mutually_exclusive_group(required=True)
        selector.add_argument("--source-config", help="Private legacy connection JSON")
        selector.add_argument("--source-alias", help="Explicit deployment-configured legacy alias")
        parser.add_argument("--company", required=True, help="Existing company UUID")
        parser.add_argument("--output", required=True, help="New private JSON report path")

    def handle(self, **options):
        alias = options.get("source_alias")
        if options.get("source_config"):
            alias, _ = register_legacy_source(options["source_config"])
        report = inventory_company(alias, options["company"])
        path = Path(options["output"])
        with os.fdopen(os.open(path, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600), "w") as stream:
            json.dump(report, stream, ensure_ascii=False, sort_keys=True, indent=2)
        self.stdout.write(json.dumps({"company_id": report["company_id"], "state": report["state"],
                                     "blockers": len(report["blockers"]), "activation_allowed": False}))
