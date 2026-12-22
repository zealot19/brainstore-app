from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('iam', '0004_mfadevice'),
    ]

    operations = [
        migrations.AddField(
            model_name='user',
            name='is_replica_reference',
            field=models.BooleanField(default=False, editable=False),
        ),
    ]
