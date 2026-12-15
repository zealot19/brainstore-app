# treasury.Operation.reversal_of

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **reversal of**.
- Django type: `OneToOneField`.
- Model attribute: `reversal_of`; stored value attribute: `reversal_of_id`.
- Database column: `reversal_of_id` in `treasury_operation`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Operation](README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"reversal"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L175).
- ORM reference: [create()](../../../../apps/treasury/services.py#L301).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reversal_of = models.OneToOneField("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="reversal")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
