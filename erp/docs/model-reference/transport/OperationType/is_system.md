# transport.OperationType.is_system

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration.

**Model context:** A classified treasury expense/receipt type with default amount and ledger-account mapping.

## Definition

- Display label: **is system**.
- Django type: `BooleanField`.
- Model attribute: `is_system`; stored value attribute: `is_system`.
- Database column: `is_system` in `transport_operationtype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L235).
- ORM reference: [get_or_create()](../../../../apps/transport/seeds.py#L35).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_system = models.BooleanField(default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
