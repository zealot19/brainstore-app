from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("core", "0005_companysettings_cnps_number_and_more")]
    operations = [
        migrations.AddField(model_name="companysettings", name="phone_calling_code",
            field=models.CharField(default="+237", max_length=4, validators=[RegexValidator(r"^\+[1-9][0-9]{0,2}$", "Indicatif international invalide")], verbose_name="Indicatif téléphonique")),
        migrations.AddField(model_name="companysettings", name="phone_national_digits",
            field=models.PositiveSmallIntegerField(default=9, validators=[MinValueValidator(1), MaxValueValidator(14)], verbose_name="Chiffres du numéro national")),
        migrations.AddField(model_name="companysettings", name="country_profile_version",
            field=models.CharField(blank=True, editable=False, max_length=40)),
        migrations.AddField(model_name="companysettings", name="country_profile_data",
            field=models.JSONField(blank=True, default=dict, editable=False)),
    ]
