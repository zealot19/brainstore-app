"""QA-LOCAL-20261223-A DEF-014: an employee cannot be born in the future."""
from datetime import timedelta

from django.utils import timezone

from django.test import RequestFactory

from apps.hr.forms import PersonForm
from apps.iam.models import User


def test_future_birth_date_is_refused_on_the_field(seeded):
    request = RequestFactory().get('/')
    request.company, request.user = seeded, User.objects.get(company=seeded, username='admin')
    form = PersonForm(request=request, data={'last_name': 'QA', 'first_name': 'Futur', 'sex': 'M',
                            'birth_date': (timezone.localdate() + timedelta(days=1)).isoformat()})
    form.is_valid()
    assert 'birth_date' in form.errors
