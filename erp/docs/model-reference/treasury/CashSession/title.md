# treasury.CashSession.title

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A short title used to identify this task/message/training/shift. Person/account civility fields use the model-specific explanation below.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Titre**.
- Django type: `CharField`.
- Model attribute: `title`; stored value attribute: `title`.
- Database column: `title` in `treasury_cashsession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L72).
- ORM reference: [create()](../../../../apps/treasury/services.py#L140).
- ORM reference: [create()](../../../../apps/treasury/services.py#L421).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
title = models.CharField("Titre", max_length=120, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
