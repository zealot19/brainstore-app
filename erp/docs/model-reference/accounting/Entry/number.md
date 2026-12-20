# accounting.Entry.number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **Numéro**.
- Django type: `CharField`.
- Model attribute: `number`; stored value attribute: `number`.
- Database column: `number` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **24** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=24, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L246).
- Model behavior: [__str__()](../../../../apps/accounting/models.py#L284).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L89).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L555).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).
- ORM reference: [create()](../../../../apps/accounting/services.py#L697).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number = models.CharField("Numéro", max_length=24, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
