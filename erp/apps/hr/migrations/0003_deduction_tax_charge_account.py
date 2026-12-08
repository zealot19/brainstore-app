"""Part patronale des impôts et taxes sur salaires (Crédit foncier, FNE…) : compte 6413 au lieu de 664 (SYSCOHADA)."""
from django.db import migrations


def forward(apps, schema_editor):
    Deduction = apps.get_model("hr", "Deduction")
    Deduction.objects.filter(is_system=True, kind__in=["TAX", "LEVY"], gl_charge1="664").update(gl_charge1="6413")


def backward(apps, schema_editor):
    Deduction = apps.get_model("hr", "Deduction")
    Deduction.objects.filter(is_system=True, kind__in=["TAX", "LEVY"], gl_charge1="6413").update(gl_charge1="664")


class Migration(migrations.Migration):
    dependencies = [("hr", "0002_alter_contracttype_renewals")]
    operations = [migrations.RunPython(forward, backward)]
