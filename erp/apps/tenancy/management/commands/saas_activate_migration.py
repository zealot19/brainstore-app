"""Explicit approval of an independently verified final company copy."""
import getpass
import json
import os
from pathlib import Path
import stat

from django.core.exceptions import PermissionDenied,ValidationError
from django.core.management.base import BaseCommand,CommandError
from django.views.decorators.debug import sensitive_variables

from apps.iam.models import User
from apps.tenancy.context import TenantScope,tenant_scope
from apps.tenancy.migration import register_legacy_source


def private_text(filename,label):
    path=Path(filename)
    if path.is_symlink() or not path.is_file() or (os.name!="nt" and stat.S_IMODE(path.stat().st_mode)&0o077):
        raise CommandError(label+" must be a private file")
    return path.read_text(encoding="utf-8").rstrip("\r\n")


class Command(BaseCommand):
    help="Approve a final source-quiesced migration; never use against a live writable source."

    def add_arguments(self,parser):
        selector=parser.add_mutually_exclusive_group(required=True)
        selector.add_argument("--source-config")
        selector.add_argument("--source-alias")
        parser.add_argument("--report",required=True)
        parser.add_argument("--general-username",required=True)
        parser.add_argument("--slug",required=True)
        parser.add_argument("--confirm-company-code",required=True)
        parser.add_argument("--reason",required=True)
        parser.add_argument("--source-quiesced",action="store_true")
        parser.add_argument("--source-media-root")
        parser.add_argument("--legacy-field-key-file")
        parser.add_argument("--owner-review-file")
        parser.add_argument("--password-file",help="Private password file; otherwise secure prompt")
        parser.add_argument("--mfa-code-file",help="Private current MFA code file; otherwise secure prompt when required")

    @sensitive_variables("password","code","key")
    def handle(self,**options):
        from apps.tenancy import adoption
        from apps.iam import mfa
        alias,record=options.get("source_alias"),{}
        if options.get("source_config"):
            alias,record=register_legacy_source(options["source_config"])
        key_file=options.get("legacy_field_key_file") or record.get("field_key_file")
        key=private_text(key_file,"Legacy field key") if key_file else None
        review=json.loads(private_text(options["owner_review_file"],"Owner review")) if options.get("owner_review_file") else None
        password=private_text(options["password_file"],"Password") if options.get("password_file") else getpass.getpass("General Administrator password: ")
        with tenant_scope(TenantScope.control()):
            try:
                actor=User.objects.get(username=options["general_username"])
            except User.DoesNotExist:
                raise CommandError("General Administrator authentication required") from None
            code=private_text(options["mfa_code_file"],"MFA code") if options.get("mfa_code_file") else None
            if code is None and mfa.requires_mfa(actor):
                code=getpass.getpass("Current General Administrator MFA code: ")
            try:
                result=adoption.activate_migration(options["report"],actor,source_alias=alias,slug=options["slug"],
                    confirmation=options["confirm_company_code"],reason=options["reason"],password=password,mfa_code=code,
                    source_media_root=options.get("source_media_root") or record.get("media_root"),legacy_field_key=key,
                    owner_review=review,source_quiesced=options["source_quiesced"])
            except (ValidationError,PermissionDenied) as error:
                raise CommandError("; ".join(getattr(error,"messages",None) or [str(error)])) from None
        self.stdout.write(json.dumps({"activation_id":str(result.pk),"tenant_id":str(result.tenant_id),"state":result.status}))
