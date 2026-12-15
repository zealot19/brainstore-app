# accounting.Journal.number_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The journal voucher-number pattern; when absent, the numbering service applies its journal/default fallback.

**Model context:** An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.

## Definition

- Display label: **Format n° de pièce**.
- Django type: `CharField`.
- Model attribute: `number_format`; stored value attribute: `number_format`.
- Database column: `number_format` in `accounting_journal`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L138).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number_format = models.CharField("Format n° de pièce", max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
