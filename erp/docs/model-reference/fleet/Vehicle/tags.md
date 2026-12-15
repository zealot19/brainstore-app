# fleet.Vehicle.tags

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this fleet.Vehicle record to its associated vehicle tag (fleet.VehicleTag). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Étiquettes**.
- Django type: `ManyToManyField`.
- Model attribute: `tags`; stored value attribute: `tags`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [fleet.VehicleTag](../VehicleTag/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- Intermediate model: [fleet.Vehicle_tags](../Vehicle_tags/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L72).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
tags = models.ManyToManyField(VehicleTag, verbose_name='Étiquettes', blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
