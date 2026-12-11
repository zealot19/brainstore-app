"""Freeze legacy retention before new vehicle category rates can alter old totals."""
from collections import defaultdict
from decimal import Decimal

from django.db import migrations


CRITERIA = ('route', 'from_station', 'to_station', 'fare_class', 'partner', 'seat_map', 'vehicle')


def snapshot_rates(apps, schema_editor):
    Trip = apps.get_model('trips', 'Trip')
    Rule = apps.get_model('trips', 'CommissionRule')
    rules = defaultdict(list)
    for rule in Rule.objects.filter(active=True, is_deleted=False):
        rules[rule.company_id].append(rule)
    for company_rules in rules.values():
        company_rules.sort(key=lambda rule: (rule.priority, -sum(bool(getattr(rule, field + '_id')) for field in CRITERIA), rule.created_at))
    for trip in Trip.objects.select_related('vehicle__partner', 'route').all().iterator():
        if trip.revenue_rates:
            continue
        vehicle = trip.vehicle
        rate = Decimal(0)
        if vehicle and not vehicle.partner.is_own_fleet:
            values = {'route':trip.route_id, 'from_station':trip.route.from_station_id, 'to_station':trip.route.to_station_id,
                'fare_class':trip.fare_class_id, 'partner':vehicle.partner_id, 'seat_map':trip.seat_map_id, 'vehicle':vehicle.pk}
            match = next((r for r in rules[trip.company_id] if all(not getattr(r, f + '_id') or getattr(r, f + '_id') == values[f] for f in CRITERIA)), None)
            if match:
                rate = match.rate
            else:
                rate = next((r for r in (trip.retention_rate, vehicle.retention_rate, vehicle.partner.retention_rate) if r is not None), Decimal(0))
        Trip.objects.filter(pk=trip.pk).update(revenue_rates={kind: f'{rate:.3f}' for kind in ('TICKET', 'BAGGAGE', 'PARCEL')})


class Migration(migrations.Migration):
    dependencies = [('trips', '0002_scheduleslot_time_band_scheduleslot_valid_from_and_more')]
    operations = [migrations.RunPython(snapshot_rates, migrations.RunPython.noop)]
