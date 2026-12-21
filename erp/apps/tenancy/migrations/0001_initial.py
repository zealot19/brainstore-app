import uuid

from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Tenant",
            fields=[
                ("id", models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ("slug", models.SlugField(max_length=80, unique=True)),
                ("name", models.CharField(max_length=200)),
                ("database_alias", models.CharField(max_length=80, unique=True)),
                ("company_id", models.UUIDField(unique=True)),
                ("owner_id", models.UUIDField(blank=True, null=True)),
                ("country_code", models.CharField(default="CM", max_length=2)),
                ("country_version", models.CharField(blank=True, max_length=40)),
                ("status", models.CharField(choices=[("PROVISIONING", "Provisioning"), ("READY", "Ready"), ("SUSPENDED", "Suspended"), ("FAILED", "Failed")], default="PROVISIONING", max_length=16)),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now, editable=False)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
    ]
