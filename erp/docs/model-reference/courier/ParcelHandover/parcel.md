# courier.ParcelHandover.parcel

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shipment whose received-piece balance this particular handover reduces.

**Model context:** One actual handover of some/all received pieces, including recipient identity and home-delivery fee.

## Definition

- Display label: **parcel**.
- Django type: `ForeignKey`.
- Model attribute: `parcel`; stored value attribute: `parcel_id`.
- Database column: `parcel_id` in `courier_parcelhandover`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [courier.Parcel](../Parcel/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"handovers"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L127).
- ORM reference: [create()](../../../../apps/courier/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parcel = models.ForeignKey(Parcel, on_delete=models.PROTECT, related_name='handovers')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
