import csv
import io
from datetime import date

from django.urls import reverse

from apps.business.models import Document
from tests_support.business import setup_business


def test_aged_csv_does_not_execute_stored_formula_names(seeded, admin_client):
    b = setup_business(seeded)
    b['customer'].name = '=HYPERLINK("https://example.invalid")'
    b['customer'].save()
    Document.objects.create(company=seeded, branch=b['branch'], partner=b['customer'],
                            direction='SALE', kind='INVOICE', number='=1+1', total_ttc=100,
                            date=date(2026, 1, 1), payment_days=0)
    response = admin_client.get(reverse('business:aged'), {'au': '2026-02-01', 'fmt': 'csv'})
    assert response.status_code == 200
    row = list(csv.reader(io.StringIO(response.content.decode('utf-8-sig'))))[1]
    assert row[0] == "'=1+1"
    assert row[1].startswith("'=HYPERLINK")
