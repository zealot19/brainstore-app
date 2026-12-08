from django.db import migrations, models

import apps.core.models


class Migration(migrations.Migration):
    dependencies = [("core", "0003_alter_companysettings_default_language")]

    operations = [
        migrations.AlterField(
            model_name="attachment",
            name="file",
            field=models.FileField(max_length=500, upload_to=apps.core.models.attachment_path),
        ),
    ]
