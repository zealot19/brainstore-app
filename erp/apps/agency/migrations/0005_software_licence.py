from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("agency", "0004_branch_licensing")]
    operations = [
        migrations.AddField(model_name="agencyinstallation", name="software_licence_enc",
                            field=models.BinaryField(null=True, editable=False)),
    ]
