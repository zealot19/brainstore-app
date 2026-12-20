# treasury.Operation.trip

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this treasury.Operation record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Voyage**.
- Django type: `ForeignKey`.
- Model attribute: `trip`; stored value attribute: `trip_id`.
- Database column: `trip_id` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [trips.Trip](../../trips/Trip/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"operations"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L158).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).
- ORM reference: [filter()](../../../../apps/trips/services.py#L125).
- ORM reference: [filter()](../../../../apps/trips/services.py#L218).
- ORM reference: [filter()](../../../../apps/trips/services.py#L298).
- ORM reference: [filter()](../../../../apps/trips/services.py#L353).
- ORM reference: [filter()](../../../../apps/trips/services.py#L422).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
trip = models.ForeignKey("trips.Trip", null=True, blank=True, on_delete=models.SET_NULL, related_name="operations",
                             verbose_name="Voyage")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
