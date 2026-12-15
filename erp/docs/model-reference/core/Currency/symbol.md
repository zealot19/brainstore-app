# core.Currency.symbol

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact display symbol for a currency/article, separate from its stable code/reference.

**Model context:** A company currency and its local/display identity; dated exchange rates are kept separately.

## Definition

- Display label: **Symbole d'affichage**.
- Django type: `CharField`.
- Model attribute: `symbol`; stored value attribute: `symbol`.
- Database column: `symbol` in `core_currency`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **5** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=5, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L147).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
symbol = models.CharField("Symbole d'affichage", max_length=5, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
