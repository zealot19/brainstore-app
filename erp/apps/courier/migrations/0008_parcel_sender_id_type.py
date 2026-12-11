from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('courier', '0007_backfill_delivered_count')]

    operations = [
        migrations.AddField(
            model_name='parcel',
            name='sender_id_type',
            field=models.CharField(
                blank=True, default='', max_length=12,
                choices=[('CNI', 'CNI'), ('PASSPORT', 'Passeport'), ('RESIDENCE', 'Carte de séjour'),
                         ('CNI_RECEIPT', 'Récépissé CNI'), ('STUDENT', "Carte d'élève"), ('CHILD', 'Enfant'),
                         ('LOSS_CERT', 'Certificat de perte'), ('NONE', 'Aucune pièce')],
                verbose_name='Type de pièce de l’expéditeur',
            ),
        ),
    ]
