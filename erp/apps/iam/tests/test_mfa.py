"""Privileged access requires offline-capable possession proof, including old sessions."""
from django.apps import apps
from django.test import TestCase,override_settings
from django.utils import timezone
from apps.core.models import Company,CompanySettings,Branch
from apps.iam.models import User
from apps.plateforme.models import InstalledModule
from apps.plateforme.manifests import ADMIN
from apps.plateforme.services.catalogue import sync_catalog

@override_settings(REQUIRE_PRIVILEGED_MFA=True)
class MfaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.company=Company.objects.create(code='MFA')
        CompanySettings.objects.create(company=cls.company,name='MFA',legal_name='MFA',require_mfa=True)
        cls.branch=Branch.objects.create(company=cls.company,code='HQ',name='HQ',city='Douala')
        cls.user=User.objects.create(company=cls.company,username='secureadmin',work_email='secure@example.test',last_name='Admin',
            is_superuser=True,default_branch=cls.branch)
        cls.user.set_password('Password@2026');cls.user.save()
        sync_catalog(ADMIN)
        InstalledModule.objects.create(company=cls.company,code='ADMIN',name=ADMIN['name'],semver=ADMIN['version'])

    def login(self):
        return self.client.post('/connexion/',{'username':'secureadmin','password':'Password@2026'})

    def device(self):
        self.assertIn('mfadevice',apps.all_models['iam'],'An encrypted local factor is required')
        from apps.core.crypto import encrypt
        from apps.iam.mfa import new_recovery_codes
        codes,hashes=new_recovery_codes()
        obj=apps.get_model('iam','MfaDevice').objects.create(user=self.user,secret_enc=encrypt('GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ'),
            enabled_at=timezone.now(),recovery_hashes=hashes)
        return obj,codes

    def test_privileged_password_login_requires_enrolment(self):
        response=self.login()
        assert response.status_code==302 and response.url=='/moi/securite/mfa/'
        assert self.client.get('/securite/profils/').url=='/moi/securite/mfa/'

    def test_session_locked_at_code_step_can_be_unlocked_then_still_needs_code(self):
        """QA DEF-13: a session that locks on the code page must accept the password to unlock."""
        self.device()
        assert self.login().url=='/moi/securite/mfa/'
        from apps.iam.models import UserSession
        UserSession.objects.filter(user=self.user,ended_at__isnull=True).update(locked_at=timezone.now())
        assert self.client.get('/moi/session/etat/',HTTP_X_REQUESTED_WITH='fetch').json()=={'locked':True}
        response=self.client.post('/moi/session/deverrouiller/',{'password':'Password@2026'},HTTP_X_REQUESTED_WITH='fetch')
        assert response.status_code==200 and response.json()['ok']
        assert self.client.get('/securite/profils/').url=='/moi/securite/mfa/'

    def test_totp_matches_rfc6238_six_digit_vector(self):
        from apps.iam.mfa import totp
        assert totp('GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ',1)=='287082'

    def test_enrolment_requires_code_and_shows_recovery_codes_once(self):
        from apps.iam.mfa import totp,current_counter
        self.login()
        page=self.client.get('/moi/securite/mfa/')
        secret=page.context['secret']
        assert secret and 'otpauth://' in page.context['uri']
        result=self.client.post('/moi/securite/mfa/',{'otp_code':totp(secret,current_counter()),'action':'enable'})
        assert result.status_code==200 and len(result.context['recovery_codes'])==10
        device=apps.get_model('iam','MfaDevice').objects.get(user=self.user)
        assert device.enabled_at and secret not in str(device.secret_enc)
        for code in result.context['recovery_codes']:assert code not in str(device.recovery_hashes)
        assert self.client.get('/securite/profils/').status_code==200
        again=self.client.get('/moi/securite/mfa/')
        assert not again.context or not again.context.get('recovery_codes')

    def test_totp_replay_and_recovery_reuse_are_rejected(self):
        from apps.iam.mfa import totp,current_counter,verify
        device,codes=self.device()
        code=totp('GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ',current_counter())
        assert verify(self.user,code)
        assert not verify(self.user,code)
        assert verify(self.user,codes[0]) and not verify(self.user,codes[0])
        device.refresh_from_db();assert len(device.recovery_hashes)==9

    def test_password_reset_does_not_remove_possession_requirement(self):
        device,codes=self.device()
        self.login()
        assert self.client.get('/securite/profils/').url=='/moi/securite/mfa/'
        self.user.set_password('AnotherPassword@2026');self.user.save()
        assert apps.get_model('iam','MfaDevice').objects.get(pk=device.pk).enabled_at

    def test_old_session_cannot_enrol_without_fresh_password(self):
        self.login();session=self.client.session
        session.pop('mfa_password_at',None);session.save()
        page=self.client.get('/moi/securite/mfa/')
        assert page.status_code==200 and not page.context.get('secret')
        result=self.client.post('/moi/securite/mfa/',{'password':'wrong','action':'password'})
        assert result.status_code==400

    def test_factor_is_local_and_cannot_be_replicated(self):
        from apps.sync.membership import is_syncable_model
        device,_=self.device()
        assert not is_syncable_model(type(device))

    def test_bad_codes_lock_account_using_existing_failure_policy(self):
        self.device();self.login()
        for _ in range(5):self.client.post('/moi/securite/mfa/',{'otp_code':'invalid','action':'verify'})
        self.user.refresh_from_db();assert self.user.status==User.LOCKED

    def test_role_elevation_forces_existing_session_through_mfa(self):
        self.user.is_superuser=False;self.user.save()
        self.login()
        self.user.is_superuser=True;self.user.save()
        assert self.client.get('/securite/profils/').url=='/moi/securite/mfa/'

    def test_recovery_login_audit_redacts_the_one_use_code(self):
        from apps.audit.models import AuditEvent
        device,codes=self.device();self.login()
        response=self.client.post('/moi/securite/mfa/',{'otp_code':codes[0],'action':'verify'})
        assert response.status_code==302
        event=AuditEvent.objects.filter(user=self.user,function='mfa_verified').latest('pk')
        assert event.params['otp_code']=='***' and codes[0] not in str(event.params)
        assert self.client.get('/securite/profils/').status_code==200

    def test_financial_approval_permission_requires_mfa_without_admin_rights(self):
        from apps.iam.models import Profile,ProfileModule,ProfileFunction,ProfilePrivilege,PrivilegeCatalog
        from apps.plateforme.manifests import all_manifests
        from apps.iam.mfa import requires_mfa
        manifest=all_manifests()['BOOKING'];sync_catalog(manifest)
        InstalledModule.objects.create(company=self.company,code='BOOKING',name=manifest['name'],semver=manifest['version'])
        self.user.is_superuser=False;self.user.save()
        role=Profile.objects.create(company=self.company,name='REFUND APPROVER')
        privilege=PrivilegeCatalog.objects.get(function__module_code='BOOKING',function__code='billets',code='refund')
        ProfileModule.objects.create(profile=role,module_code='BOOKING');ProfileFunction.objects.create(profile=role,function=privilege.function)
        ProfilePrivilege.objects.create(profile=role,privilege=privilege);self.user.profiles.add(role)
        assert requires_mfa(self.user)

    def test_expired_password_proof_does_not_accept_a_valid_second_factor(self):
        from apps.iam.mfa import current_counter,totp
        import time
        self.device();self.login();session=self.client.session
        session['mfa_password_at']=time.time()-301;session.save()
        code=totp('GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ',current_counter())
        response=self.client.post('/moi/securite/mfa/',{'otp_code':code,'action':'verify'})
        assert response.status_code==400 and self.client.get('/securite/profils/').status_code==302

    def test_repeating_password_step_does_not_reset_otp_failure_budget(self):
        self.device();self.login()
        for _ in range(4):self.client.post('/moi/securite/mfa/',{'otp_code':'invalid','action':'verify'})
        self.client.post('/deconnexion/')
        self.login();self.client.post('/moi/securite/mfa/',{'otp_code':'invalid','action':'verify'})
        self.user.refresh_from_db();assert self.user.status==User.LOCKED

    def test_login_is_not_audited_as_complete_before_mfa(self):
        from apps.audit.models import AuditEvent
        self.login()
        assert not AuditEvent.objects.filter(user=self.user,function='login').exists()

    def test_console_recovery_ends_sessions_and_preserves_audit(self):
        import io
        from django.core.management import call_command
        from apps.iam.models import UserSession
        from apps.audit.models import AuditEvent
        self.device();self.login()
        call_command('mfa_reset',username=self.user.username,actor=self.user.username,reason='Identity verified in person',stdout=io.StringIO())
        assert not apps.get_model('iam','MfaDevice').objects.filter(user=self.user).exists()
        assert not UserSession.objects.filter(user=self.user,ended_at__isnull=True).exists()
        assert AuditEvent.objects.filter(user=self.user,function='mfa_reset',params__reason='Identity verified in person').exists()

    def test_mfa_action_labels_are_available_in_english(self):
        from apps.ui.i18n import catalog
        translator=catalog('en')
        assert translator('Vérifier')=='Verify'
        assert translator('Continuer')=='Continue'

    def test_pending_mfa_can_switch_language_and_load_catalog_without_access_to_app(self):
        from django.urls import reverse
        self.login()
        response=self.client.post(reverse('ui:set_language'),{'lang':'en','next':'/moi/securite/mfa/'})
        assert response.status_code==302 and response.url=='/moi/securite/mfa/'
        self.user.refresh_from_db();assert self.user.language.startswith('en')
        catalog=self.client.get(reverse('ui:i18n_js',args=['en']))
        assert catalog.status_code==200 and 'javascript' in catalog['Content-Type']
        assert self.client.get('/securite/profils/').status_code==302

    def test_payroll_rule_editor_requires_possession_proof(self):
        from unittest.mock import patch
        from apps.iam.mfa import requires_mfa
        self.user.is_superuser=False
        with patch('apps.iam.services.privileges.effective',return_value={'HRPAYROLL.reglementations.edit'}):
            assert requires_mfa(self.user)
