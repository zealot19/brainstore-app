# accounting.Entry.correction_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Required explanation retained on the inverse/replacement pair correcting a posted original; it does not authorize editing the original.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **Motif de correction**.
- Django type: `CharField`.
- Model attribute: `correction_reason`; stored value attribute: `correction_reason`.
- Database column: `correction_reason` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **500** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=500, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L265).
- Model behavior: [save()](../../../../apps/accounting/models.py#L295).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).
- ORM reference: [create()](../../../../apps/accounting/services.py#L697).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
correction_reason = models.CharField("Motif de correction", max_length=500, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
