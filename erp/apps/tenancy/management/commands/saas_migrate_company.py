"""Prepare a company copy; never publish a live company URL implicitly."""
import json
import os
from pathlib import Path
import stat
from django.core.management.base import BaseCommand, CommandError
from apps.tenancy.migration import register_legacy_source, migrate_company


class Command(BaseCommand):
    help = "Prepare and reconcile an unpublished legacy-company migration dry run."

    def add_arguments(self, parser):
        selector = parser.add_mutually_exclusive_group(required=True)
        selector.add_argument("--source-config")
        selector.add_argument("--source-alias")
        parser.add_argument("--company", required=True)
        parser.add_argument("--destination", required=True, help="New private report directory")
        parser.add_argument("--source-media-root")
        parser.add_argument("--legacy-field-key-file", help="Private legitimate legacy field key; never a password argument")
        parser.add_argument("--owner-review-file", help="Private owner and former-administrator profile decisions JSON")
        parser.add_argument("--source-quiesced", action="store_true", help="Operator attests that source company writes have been stopped")

    def handle(self, **options):
        alias, record = options.get("source_alias"), {}
        if options.get("source_config"):
            alias, record = register_legacy_source(options["source_config"])
        key = None
        key_file = options.get("legacy_field_key_file") or record.get("field_key_file")
        if key_file:
            path = Path(key_file)
            if path.is_symlink() or not path.is_file() or (os.name != "nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
                raise CommandError("Legacy field key must be a private legitimate recovery file")
            key = path.read_bytes().strip()
        decision = None
        if options.get("owner_review_file"):
            path = Path(options["owner_review_file"])
            if path.is_symlink() or not path.is_file() or (os.name != "nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
                raise CommandError("Owner review must be a private file")
            decision = json.loads(path.read_text())
        report = migrate_company(alias, options["company"], options["destination"],
            source_media_root=options.get("source_media_root") or record.get("media_root"),
            legacy_field_key=key, source_quiesced=options.get("source_quiesced",False), owner_review=decision)
        self.stdout.write(json.dumps({"state":report["state"],"company_id":report["company_id"],
            "activation_allowed":False,"blockers":len(report["blockers"]),"reused":report.get("reused",False)}))
