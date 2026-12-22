from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('agency', '0002_reference_namespace'),
    ]

    operations = [
        migrations.AddField(
            model_name='agencyinstallation',
            name='authorized_user_ids',
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name='agencyinstallation',
            name='bootstrap_sha256',
            field=models.CharField(blank=True, max_length=64),
        ),
    ]
