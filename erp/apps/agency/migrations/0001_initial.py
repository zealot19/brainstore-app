import django.db.models.deletion
import django.utils.timezone
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('core', '0009_supportaccess'),
        ('sync', '0004_conflict_review_privilege'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='AgencyInstallation',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('label', models.CharField(max_length=100)),
                ('app_version', models.CharField(max_length=40)),
                ('schema_version', models.CharField(max_length=64)),
                ('state', models.CharField(default='ENROLLED', max_length=20)),
                ('offline_hours', models.PositiveSmallIntegerField(default=72)),
                ('enrolled_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('credential_rotated_at', models.DateTimeField(blank=True, null=True)),
                ('last_contact_at', models.DateTimeField(blank=True, null=True)),
                ('last_reported_pending', models.PositiveIntegerField(blank=True, null=True)),
                ('revoked_at', models.DateTimeField(blank=True, null=True)),
                ('revocation_reason', models.CharField(blank=True, max_length=500)),
                ('branch', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='core.branch')),
                ('company', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='core.company')),
                ('peer', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='installation', to='sync.syncpeer')),
            ],
        ),
        migrations.CreateModel(
            name='PairingCode',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('company_url', models.CharField(max_length=300)),
                ('code_digest', models.CharField(editable=False, max_length=64, unique=True)),
                ('purpose', models.CharField(default='ENROLL', max_length=10)),
                ('offline_hours', models.PositiveSmallIntegerField(default=72)),
                ('read_entities', models.JSONField(default=list)),
                ('write_entities', models.JSONField(default=list)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('expires_at', models.DateTimeField()),
                ('consumed_at', models.DateTimeField(blank=True, null=True)),
                ('revoked_at', models.DateTimeField(blank=True, null=True)),
                ('branch', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='core.branch')),
                ('company', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='core.company')),
                ('created_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('installation', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='agency.agencyinstallation')),
            ],
        ),
        migrations.AddConstraint(
            model_name='agencyinstallation',
            constraint=models.UniqueConstraint(condition=models.Q(('revoked_at__isnull', True)), fields=('branch',), name='uniq_live_agency_installation'),
        ),
    ]
