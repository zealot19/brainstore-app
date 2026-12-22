import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('agency', '0001_initial'),
        ('core', '0009_supportaccess'),
        ('sync', '0004_conflict_review_privilege'),
    ]

    operations = [
        migrations.AddField(
            model_name='agencyinstallation',
            name='reference_namespace',
            field=models.CharField(blank=True, default='', editable=False, max_length=10, validators=[django.core.validators.RegexValidator('^[A-Z0-9]{1,10}$')]),
        ),
        migrations.AddConstraint(
            model_name='agencyinstallation',
            constraint=models.UniqueConstraint(condition=models.Q(('reference_namespace', ''), _negated=True), fields=('company', 'reference_namespace'), name='uniq_agency_reference_namespace'),
        ),
    ]
