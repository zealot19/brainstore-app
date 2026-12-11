from django.db import migrations
from django.db.models import Case, F, IntegerField, Value, When
from django.db.models.functions import Greatest


def backfill_delivered_count(apps, schema_editor):
    Parcel = apps.get_model('courier', 'Parcel')
    # Completed handovers before partial withdrawals had no separate counter.
    # Do not invent individual receipts or alter any current partial handover.
    Parcel.objects.using(schema_editor.connection.alias).filter(
        status='DELIVERED', delivered_count=0,
    ).update(delivered_count=Case(
        When(received_count__gt=0, then=F('received_count')),
        default=Greatest(Value(0), F('count') - F('lost_count') - F('damaged_count')),
        output_field=IntegerField(),
    ))


class Migration(migrations.Migration):
    dependencies = [('courier', '0006_alter_baggage_payment_mode_alter_parcel_payment_mode')]

    operations = [migrations.RunPython(backfill_delivered_count, migrations.RunPython.noop)]
