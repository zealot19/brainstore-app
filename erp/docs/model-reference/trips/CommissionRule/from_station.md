# trips.CommissionRule.from_station

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this trips.CommissionRule record to its associated station (transport.Station). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A percentage commission rule selected for a matching trip/route/vehicle context.

## Definition

- Display label: **Départ**.
- Django type: `ForeignKey`.
- Model attribute: `from_station`; stored value attribute: `from_station_id`.
- Database column: `from_station_id` in `trips_commissionrule`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [transport.Station](../../transport/Station/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L19).
- Declared on `trips.RuleCriteria`; included here because the concrete model inherits/clones the field.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
from_station = models.ForeignKey("transport.Station", null=True, blank=True, on_delete=models.CASCADE,
                                     related_name="+", verbose_name="Départ")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
