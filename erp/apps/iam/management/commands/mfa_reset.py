"""Emergency recovery requires local server access, an administrator and a reason."""
from django.core.exceptions import PermissionDenied
from django.core.management.base import BaseCommand,CommandError
from apps.tenancy.commands import TenantCommand
from apps.tenancy import db as transaction
from apps.iam.models import User,MfaDevice
from apps.iam.services.sessions import end_user_sessions
from apps.iam.services.users import _protect_operator_identity
from apps.audit.services import emit


class Command(TenantCommand):
    allow_control = True

    help='Reset a lost authenticator after independent identity verification; closes all sessions.'

    def add_arguments(self,parser):
        parser.add_argument('--username',required=True)
        parser.add_argument('--actor',required=True)
        parser.add_argument('--reason',required=True)

    @transaction.atomic
    def handle(self,*args,**options):
        reason=options['reason'].strip()
        if not reason or len(reason)>500:raise CommandError('A reason of 1–500 characters is required.')
        try:
            user=User.objects.select_for_update().get(username=options['username'])
            actor=User.objects.get(username=options['actor'],status='ACTIVE',is_superuser=True)
        except User.DoesNotExist:raise CommandError('Account or authorized administrator not found.')
        if actor.company_id!=user.company_id and not actor.is_platform_operator:raise CommandError('Cross-company recovery is forbidden.')
        try:_protect_operator_identity(user,actor)
        except PermissionDenied:raise CommandError('A platform operator must recover this account.')
        MfaDevice.objects.filter(user=user).delete()
        end_user_sessions(user,'PASSWORD_CHANGED')
        event=emit('ADMIN','authentification','mfa_reset',obj=user,user=actor,company=user.company,
            label='Récupération MFA · '+user.username,params={'reason':reason,'channel':'local-console'},security=True)
        if event is None:raise CommandError('Audit failed; recovery rolled back.')
        self.stdout.write('Authenticator reset; all sessions closed. Verify identity before supervised re-enrolment.')
