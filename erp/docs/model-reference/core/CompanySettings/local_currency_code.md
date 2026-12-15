# core.CompanySettings.local_currency_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured company-local currency code, used as the base for dated exchange-rate conversions.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Devise locale**.
- Django type: `CharField`.
- Model attribute: `local_currency_code`; stored value attribute: `local_currency_code`.
- Database column: `local_currency_code` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"XAF"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L59).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L101).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
local_currency_code = models.CharField("Devise locale", max_length=3, default="XAF")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
