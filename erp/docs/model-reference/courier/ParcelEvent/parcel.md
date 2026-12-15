# courier.ParcelEvent.parcel

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this courier.ParcelEvent record to its associated parcel (courier.Parcel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A chronological freight tracking event for a parcel.

## Definition

- Display label: **parcel**.
- Django type: `ForeignKey`.
- Model attribute: `parcel`; stored value attribute: `parcel_id`.
- Database column: `parcel_id` in `courier_parcelevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [courier.Parcel](../Parcel/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"events"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L112).
- ORM reference: [create()](../../../../apps/courier/services.py#L15).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parcel = models.ForeignKey(Parcel, on_delete=models.CASCADE, related_name="events")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
