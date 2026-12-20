# treasury.Payment.parcel

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this treasury.Payment record to its associated parcel (courier.Parcel). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender.

## Definition

- Display label: **parcel**.
- Django type: `ForeignKey`.
- Model attribute: `parcel`; stored value attribute: `parcel_id`.
- Database column: `parcel_id` in `treasury_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [courier.Parcel](../../courier/Parcel/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"payments"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L195).
- ORM reference: [create()](../../../../apps/courier/services.py#L225).
- ORM reference: [filter()](../../../../apps/trips/services.py#L421).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parcel = models.ForeignKey("courier.Parcel", null=True, blank=True, on_delete=models.CASCADE, related_name="payments")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
