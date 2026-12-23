"""Restore real tombstones without widening the original access boundary."""
import pytest
from django.test import Client, RequestFactory, TestCase, override_settings
from django.core.exceptions import PermissionDenied
from django.http import Http404
from apps.core import context
from apps.core.errors import BusinessError
from apps.core.models import Branch, Company, CompanySettings, Currency
from apps.iam.models import Profile, ProfileFunction, ProfileModule, ProfilePrivilege, PrivilegeCatalog, User
from apps.iam.services import profiles, users
from apps.plateforme.manifests import all_manifests
from apps.plateforme.models import InstalledModule
from apps.plateforme.services.catalogue import sync_catalog


class RecoveryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.company = Company.objects.create(code='RECOVERY')
        CompanySettings.objects.create(company=cls.company, name='Recovery', legal_name='Recovery Ltd')
        cls.branch = Branch.objects.create(company=cls.company, code='A', name='A', city='Douala')
        cls.other_branch = Branch.objects.create(company=cls.company, code='B', name='B', city='Bamenda')
        cls.admin = User.objects.create(username='recoveryadmin', must_change_password=False, company=cls.company,
            work_email='admin@recovery.example', last_name='ADMIN', is_superuser=True, default_branch=cls.branch)
        cls.clerk = User.objects.create(username='recoveryclerk', must_change_password=False, company=cls.company,
            work_email='clerk@recovery.example', last_name='CLERK', default_branch=cls.branch)
        cls.clerk.branches.add(cls.branch)
        for code, manifest in all_manifests().items():
            sync_catalog(manifest)
            InstalledModule.objects.create(company=cls.company, code=code, name=manifest['name'], semver=manifest['version'])

    def request(self, user=None):
        r = RequestFactory().get('/securite/corbeille/')
        r.user, r.company, r.branch = user or self.admin, self.company, self.branch
        r.session = {}
        return r

    def grant(self, user, *codes):
        p = Profile.objects.create(company=self.company, name='RECOVERY '+str(Profile.objects.count()))
        for code in codes:
            module, function, verb = code.split('.')
            pv = PrivilegeCatalog.objects.get(function__module_code=module, function__code=function, code=verb)
            ProfileModule.objects.get_or_create(profile=p, module_code=module)
            ProfileFunction.objects.get_or_create(profile=p, function=pv.function)
            ProfilePrivilege.objects.get_or_create(profile=p, privilege=pv)
        user.profiles.add(p)
        return p

    def deleted_currency(self):
        o = Currency.objects.create(company=self.company, code='USD', name='Test currency')
        with context.acting_as(self.admin):o.soft_delete()
        return o

    def restore(self, key, o, user=None, version=None):
        from apps.core.services.recycle_bin import restore
        return restore(self.request(user), key, o.pk, reason='Deleted by mistake',
                       expected_version=o.version if version is None else version)

    def test_restore_preserves_identity_and_audits(self):
        from apps.audit.models import AuditEvent
        o = self.deleted_currency();r = self.restore('conf-devises', o)
        assert r.pk == o.pk and not r.is_deleted and r.deleted_at is None
        ev = AuditEvent.objects.get(object_id=str(o.pk), function='restore')
        assert ev.user_id == self.admin.pk and ev.params['reason'] == 'Deleted by mistake'

    def test_restore_reuse_of_code_names_the_value_not_the_constraint(self):
        """QA DEF-16: restoring a currency whose code is used again explains the clash in plain words."""
        o = self.deleted_currency()
        Currency.objects.create(company=self.company, code='USD', name='Replacement')
        with pytest.raises(BusinessError) as caught:
            self.restore('conf-devises', o)
        assert '« USD »' in caught.value.message and 'uniq_' not in caught.value.message
        o.refresh_from_db()
        assert o.is_deleted

    def test_permission_denied_and_read_does_not_grant_restore(self):
        from apps.core.services.recycle_bin import deleted_queryset
        o = self.deleted_currency()
        with pytest.raises(PermissionDenied):deleted_queryset(self.request(self.clerk), 'conf-devises')
        self.grant(self.clerk, 'ADMIN.corbeille.read', 'ADMIN.devises.read')
        assert deleted_queryset(self.request(self.clerk), 'conf-devises').get().pk == o.pk
        with pytest.raises(PermissionDenied):self.restore('conf-devises', o, self.clerk)
        self.grant(self.clerk, 'ADMIN.corbeille.restore')
        with pytest.raises(PermissionDenied):self.restore('conf-devises', o, self.clerk)

    def test_foreign_company_and_stale_or_active_record_are_rejected(self):
        c = Company.objects.create(code='OTHER')
        other = Currency.objects.create(company=c, code='USD', name='Other');other.soft_delete()
        with pytest.raises(Http404):self.restore('conf-devises', other)
        o = self.deleted_currency()
        with pytest.raises(BusinessError):self.restore('conf-devises', o, version=o.version-1)
        self.restore('conf-devises', o)
        with pytest.raises(Http404):self.restore('conf-devises', o)

    def test_unique_conflict_is_atomic(self):
        o = self.deleted_currency()
        live = Currency.objects.create(company=self.company, code='USD', name='Replacement')
        with pytest.raises(BusinessError):self.restore('conf-devises', o)
        o.refresh_from_db()
        assert o.is_deleted and Currency.objects.get(code='USD').pk == live.pk

    def test_dependency_must_be_restored_first(self):
        from apps.transport.models import Station
        o = Station.objects.create(company=self.company, branch=self.other_branch, code='REMOTE', label='Remote')
        o.soft_delete();self.other_branch.soft_delete()
        with pytest.raises(BusinessError):self.restore('bk-stations', o)
        self.restore('conf-agences', self.other_branch);self.restore('bk-stations', o)

    def test_partner_manager_scope_is_preserved(self):
        from apps.business.models import Partner
        from apps.core.services.recycle_bin import deleted_queryset
        self.grant(self.clerk, 'ADMIN.corbeille.read', 'ADMIN.corbeille.restore', 'BUSINESS.clients.read', 'BUSINESS.clients.delete')
        o = Partner.objects.create(company=self.company, role='CUSTOMER', code='PRIVATE', name='Private')
        o.managers.add(self.admin);o.soft_delete()
        assert not deleted_queryset(self.request(self.clerk), 'biz-clients').exists()
        with pytest.raises(Http404):self.restore('biz-clients', o, self.clerk)

    def test_branch_scope_is_preserved(self):
        from apps.treasury.models import Treasury
        from apps.core.services.recycle_bin import deleted_queryset
        self.grant(self.clerk, 'ADMIN.corbeille.read', 'ADMIN.corbeille.restore', 'BOOKING.tresoreries.read', 'BOOKING.tresoreries.delete')
        o = Treasury.objects.create(company=self.company, branch=self.other_branch, code='REMOTE', label='Remote')
        o.soft_delete()
        assert not deleted_queryset(self.request(self.clerk), 'bk-caisses').exists()
        with pytest.raises(Http404):self.restore('bk-caisses', o, self.clerk)

    def test_private_contacts_and_public_edit_guard(self):
        from apps.espace.models import Contact
        self.grant(self.clerk, 'ADMIN.corbeille.read', 'ADMIN.corbeille.restore')
        o = Contact.objects.create(company=self.company, owner=self.admin, scope='PRIVATE', last_name='Private', personal_phone='699000001')
        o.soft_delete()
        with pytest.raises(Http404):self.restore('perso-contacts', o, self.clerk)
        o.scope='PUBLIC';o.save()
        with pytest.raises(PermissionDenied):self.restore('perso-contacts', o, self.clerk)
        o.owner=self.clerk;o.save();self.restore('perso-contacts', o, self.clerk)

    def test_user_identity_retained_and_restored_inactive(self):
        o = User.objects.create(username='recoverme', password='!unusable', company=self.company,
            work_email='recover@recovery.example', last_name='Recover', default_branch=self.branch)
        p = self.grant(o, 'ADMIN.corbeille.read')
        with context.acting_as(self.admin):users.delete_user(o)
        assert o.username=='recoverme' and o.work_email=='recover@recovery.example' and o.deleted_at
        r = self.restore('sec-utilisateurs', o)
        assert r.status==User.INACTIVE and r.must_change_password and r.profiles.filter(pk=p.pk).exists()

    def test_legacy_anonymized_user_is_blocked(self):
        o = User.objects.create(company=self.company, username='old~12345678', work_email='deleted+old@invalid', last_name='Old', is_deleted=True, status='INACTIVE')
        with pytest.raises(BusinessError):self.restore('sec-utilisateurs', o)

    def test_profile_grants_retained_and_restored_inactive(self):
        o = Profile.objects.create(company=self.company, name='RECOVER ROLE')
        pv = PrivilegeCatalog.objects.get(function__module_code='ADMIN', function__code='devises', code='read')
        ProfileModule.objects.create(profile=o, module_code='ADMIN');ProfileFunction.objects.create(profile=o, function=pv.function)
        ProfilePrivilege.objects.create(profile=o, privilege=pv)
        with context.acting_as(self.admin):profiles.delete_profile(o)
        assert o.privilege_grants.count()==1
        r = self.restore('sec-profils', o)
        assert r.status==Profile.INACTIVE and r.privilege_grants.count()==1

    def test_superuser_restore_requires_superuser(self):
        self.grant(self.clerk, 'ADMIN.corbeille.read', 'ADMIN.corbeille.restore', 'ADMIN.utilisateurs.read', 'ADMIN.utilisateurs.delete', 'ADMIN.utilisateurs.edit')
        o = User.objects.create(company=self.company, username='superdeleted', work_email='super@recovery.example', last_name='Super', is_superuser=True, is_deleted=True, status='INACTIVE')
        with pytest.raises(PermissionDenied):self.restore('sec-utilisateurs', o, self.clerk)

    @override_settings(SYNC_ENABLED=True, NODE_ROLE='master')
    def test_restore_is_captured_for_replication(self):
        from apps.sync.models import ChangeLog
        o=self.deleted_currency();ChangeLog.objects.filter(object_id=o.pk).delete()
        self.restore('conf-devises', o)
        change=ChangeLog.objects.get(object_id=o.pk, entity='core.currency')
        assert change.op=='upsert' and change.payload['is_deleted'] is False

    def test_financial_recovery_does_not_repost_money(self):
        from apps.treasury.models import Operation,Treasury
        t=Treasury.objects.create(company=self.company, code='CASH', label='Cash')
        o=Operation.objects.create(company=self.company, treasury=t, kind='RECEIPT', amount=1000, status='VALIDATED')
        o.soft_delete()
        with pytest.raises(BusinessError):self.restore('bk-operations', o)
        assert Operation.all_objects.count()==1

    def test_personal_task_and_special_adapters(self):
        from apps.espace.models import Task
        from apps.core.services.recycle_bin import registry
        assert 'pay-items' in registry() and 'account-mappings' in registry()
        o=Task.objects.create(company=self.company, user=self.admin, title='Recover task', status='DONE')
        o.soft_delete();assert self.restore('personal-tasks',o).status=='DONE'

    def attach_session(self, client):
        from apps.iam.models import UserSession
        session = client.session
        app = UserSession.objects.create(user=self.admin, branch=self.branch, session_key_hash=UserSession.hash_key(session.session_key))
        session['app_session_id'] = str(app.pk)
        session.save()

    def test_post_reason_csrf_and_preview(self):
        o=self.deleted_currency();self.client.force_login(self.admin)
        self.attach_session(self.client)
        url=f'/securite/corbeille/conf-devises/{o.pk}/restaurer/'
        assert self.client.get(url).status_code==405
        assert self.client.post(url, {'_version':o.version}).status_code==400
        secure=Client(enforce_csrf_checks=True);secure.force_login(self.admin);self.attach_session(secure)
        assert secure.post(url, {'_version':o.version,'reason':'Mistake'}).status_code==403
        page=self.client.get('/securite/corbeille/?type=conf-devises')
        assert page.status_code==200 and b'USD' in page.content
        assert self.client.get(f'/securite/corbeille/conf-devises/{o.pk}/').status_code==200
        assert self.client.post(url, {'_version':o.version,'reason':'Mistake'}).status_code==302

    def test_successful_delegated_restore(self):
        self.grant(self.clerk,'ADMIN.corbeille.read','ADMIN.corbeille.restore','ADMIN.devises.read','ADMIN.devises.delete')
        assert not self.restore('conf-devises',self.deleted_currency(),self.clerk).is_deleted

    def test_audit_failure_rolls_back_recovery(self):
        from unittest.mock import patch
        o=self.deleted_currency()
        with patch('apps.audit.services.emit',return_value=None),pytest.raises(BusinessError):
            self.restore('conf-devises',o)
        o.refresh_from_db();assert o.is_deleted

    def test_module_read_only_blocks_restore(self):
        from apps.core.services.recycle_bin import deleted_queryset
        o=self.deleted_currency()
        module=InstalledModule.objects.get(company=self.company,code='ADMIN')
        module.status='READ_ONLY';module.save()
        assert deleted_queryset(self.request(),'conf-devises').filter(pk=o.pk).exists()
        with pytest.raises(PermissionDenied):self.restore('conf-devises',o)

    def test_profile_restore_cannot_escalate_privileges(self):
        self.grant(self.clerk,'ADMIN.corbeille.read','ADMIN.corbeille.restore','ADMIN.profils.read','ADMIN.profils.delete','ADMIN.profils.edit_privileges')
        role=Profile.objects.create(company=self.company,name='SECRET ROLE')
        pv=PrivilegeCatalog.objects.get(function__module_code='ADMIN',function__code='utilisateurs',code='edit')
        ProfilePrivilege.objects.create(profile=role,privilege=pv)
        role.soft_delete()
        with pytest.raises(PermissionDenied):self.restore('sec-profils',role,self.clerk)

    def test_unknown_resources_and_foreign_owner_task_hidden(self):
        from apps.core.services.recycle_bin import deleted_queryset
        from apps.espace.models import Task
        self.grant(self.clerk,'ADMIN.corbeille.read','ADMIN.corbeille.restore')
        o=Task.objects.create(company=self.company,user=self.admin,title='Private');o.soft_delete()
        assert not deleted_queryset(self.request(self.clerk),'personal-tasks').exists()
        with pytest.raises(Http404):deleted_queryset(self.request(),'iam.user')

    def test_all_registered_query_shapes_preserve_soft_delete_guard(self):
        from apps.core.services.recycle_bin import available,deleted_queryset
        for item in available(self.request()):
            qs=deleted_queryset(self.request(),item.key)
            list(qs[:1])

    def test_closed_payroll_assignment_is_blocked_before_validation(self):
        from apps.payroll.models import PayItemAssignment,PayPeriod
        from apps.core.services.recycle_bin import _prepare,registry
        PayPeriod.objects.create(company=self.company,period='2026-12',year=2026,month=12,
            start_date='2026-12-01',end_date='2026-12-31',status='CLOSED')
        obj=PayItemAssignment(company=self.company,period='2026-12',kind='VARIABLE',amount=5000,is_deleted=True)
        with pytest.raises(BusinessError,match='clôturée'):_prepare(self.request(),registry()['pay-items'],obj)

    def test_new_user_deletion_revokes_old_activation_links(self):
        from apps.iam.services.passwords import make_token,use_token
        user=User.objects.create(company=self.company,username='oldlink',password='!',work_email='oldlink@recovery.example',last_name='Old',default_branch=self.branch)
        token=make_token(user)
        with context.acting_as(self.admin):users.delete_user(user)
        assert use_token(token) is None
