# treasury.Treasury.closed

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The cash-account closure marker maintained by its point-of-sale/treasury workflow; it differs from disabling the reference with active.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Caisse fermée**.
- Django type: `BooleanField`.
- Model attribute: `closed`; stored value attribute: `closed`.
- Database column: `closed` in `treasury_treasury`.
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

- [Declaration](../../../../apps/treasury/models.py#L57).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
closed = models.BooleanField("Caisse fermée", default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
