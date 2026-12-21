import django.db.models.deletion
import django.utils.timezone
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('tenancy', '0006_company_export_jobs'),
    ]

    operations = [
        migrations.CreateModel(
            name='MigrationActivation',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('report_sha256', models.CharField(max_length=64, unique=True)),
                ('source_fingerprint', models.CharField(max_length=64)),
                ('actor_id', models.UUIDField()),
                ('owner_id', models.UUIDField()),
                ('reason', models.CharField(max_length=500)),
                ('status', models.CharField(default='PREPARING', max_length=20)),
                ('lease_token', models.UUIDField(blank=True, null=True)),
                ('lease_expires_at', models.DateTimeField(blank=True, null=True)),
                ('local_receipt_id', models.UUIDField(blank=True, null=True)),
                ('last_error', models.CharField(blank=True, max_length=160)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('tenant', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='migration_activation', to='tenancy.tenant')),
            ],
        ),
    ]
