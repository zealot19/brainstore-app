# accounting.ImportSource.source_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The producer’s accounting integration code mapped to a ledger account.

**Model context:** A producer-source-code-to-ledger-account mapping used when importing other modules.

## Definition

- Display label: **Code source**.
- Django type: `CharField`.
- Model attribute: `source_code`; stored value attribute: `source_code`.
- Database column: `source_code` in `accounting_importsource`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L363).
- Model behavior: [__str__()](../../../../apps/accounting/models.py#L371).
- ORM reference: [get_or_create()](../../../../apps/accounting/imports.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_code = models.CharField("Code source", max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
