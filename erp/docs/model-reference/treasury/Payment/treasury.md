# treasury.Payment.treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow.

**Model context:** A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender.

## Definition

- Display label: **treasury**.
- Django type: `ForeignKey`.
- Model attribute: `treasury`; stored value attribute: `treasury_id`.
- Database column: `treasury_id` in `treasury_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"payments"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L197).
- ORM reference: [filter()](../../../../apps/business/reconciliation.py#L87).
- ORM reference: [filter()](../../../../apps/business/reports.py#L144).
- ORM reference: [filter()](../../../../apps/business/screens.py#L252).
- ORM reference: [create()](../../../../apps/courier/services.py#L225).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L32).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L33).
- ORM reference: [create()](../../../../apps/treasury/services.py#L92).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury = models.ForeignKey(Treasury, null=True, blank=True, on_delete=models.PROTECT, related_name="payments")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
