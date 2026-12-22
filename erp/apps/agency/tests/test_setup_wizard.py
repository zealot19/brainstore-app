from unittest.mock import patch
from django.test import RequestFactory, SimpleTestCase
from apps.agency.setup_views import setup, SetupForm


class SetupWizardTests(SimpleTestCase):
    def test_setup_refuses_lan_and_forwarded_loopback_claims(self):
        request = RequestFactory().get('/setup/', REMOTE_ADDR='192.168.1.4', HTTP_X_FORWARDED_FOR='127.0.0.1')
        self.assertEqual(setup(request).status_code, 403)

    def test_setup_form_has_exactly_two_secret_fields(self):
        form = SetupForm({'licence_code': 'private-licence', 'sync_token': 'private-token'})
        self.assertEqual(set(form.fields), {'licence_code', 'sync_token'})
        self.assertNotIn('private-licence', form.as_p())
        self.assertNotIn('private-token', form.as_p())

    def test_setup_post_requires_csrf(self):
        request = RequestFactory().post('/setup/', {'licence_code': 'private', 'sync_token': 'private'}, REMOTE_ADDR='127.0.0.1')
        self.assertEqual(setup(request).status_code, 403)

    @patch("apps.agency.setup_views.enroll")
    @patch("apps.agency.setup_views.load_instance")
    def test_operator_cannot_replace_or_set_origin_in_browser(self, load, enroll):
        factory = RequestFactory()
        for origin in ('', 'https://approved.example'):
            load.return_value = {'state': 'UNPAIRED', 'uplink_base_url': origin}
            request = factory.post('/setup/', {'licence_code': 'licence', 'sync_token': 'sync',
                                               'uplink_base_url': 'https://other.example'},
                                   REMOTE_ADDR='127.0.0.1')
            request._dont_enforce_csrf_checks = True
            with self.settings(AGENCY_DATA_DIR='/unused'):
                response = setup(request)
            self.assertNotIn(b'other.example', response.content)
            if origin:
                enroll.assert_called_once_with('/unused', 'sync', 'licence')
            else:
                enroll.assert_not_called()
