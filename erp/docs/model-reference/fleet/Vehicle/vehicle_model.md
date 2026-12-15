# fleet.Vehicle.vehicle_model

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this fleet.Vehicle record to its associated vehicle model (fleet.VehicleModel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Modèle**.
- Django type: `ForeignKey`.
- Model attribute: `vehicle_model`; stored value attribute: `vehicle_model_id`.
- Database column: `vehicle_model_id` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [fleet.VehicleModel](../VehicleModel/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `null` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L66).
- Model behavior: [clean()](../../../../apps/fleet/models.py#L92).
- Model behavior: [save()](../../../../apps/fleet/models.py#L97).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
vehicle_model = models.ForeignKey(VehicleModel, verbose_name='Modèle', null=True, blank=True, on_delete=models.PROTECT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
