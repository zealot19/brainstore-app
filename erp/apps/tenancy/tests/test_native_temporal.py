"""Native PostgreSQL inventories include time and interval business columns."""
from datetime import time, timedelta
import json
from apps.tenancy.native import canonical, json_bytes


def test_temporal_business_values_can_be_fingerprinted_without_losing_precision():
    values = [time(8, 15, 30, 123456), timedelta(days=2, seconds=7, microseconds=9)]
    result = json.loads(json_bytes(canonical(values)))
    assert result[0]["value"] == "08:15:30.123456"
    assert result[1]["value"] == "2 days, 0:00:07.000009"
