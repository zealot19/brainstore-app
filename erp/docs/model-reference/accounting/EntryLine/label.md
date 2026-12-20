# accounting.EntryLine.label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The display wording describing this record or transaction; it is separate from its technical identifier.

**Model context:** One debit or credit posting to a ledger account inside an entry.

## Definition

- Display label: **Libellé**.
- Django type: `CharField`.
- Model attribute: `label`; stored value attribute: `label`.
- Database column: `label` in `accounting_entryline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L328).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L560).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L672).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L700).
- ORM reference: [__init__()](../../../../apps/accounting/services.py#L830).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
label = models.CharField("Libellé", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
