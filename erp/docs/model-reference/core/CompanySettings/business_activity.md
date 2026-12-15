# core.CompanySettings.business_activity

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s described business activity printed/stored with its legal identity.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Activité**.
- Django type: `CharField`.
- Model attribute: `business_activity`; stored value attribute: `business_activity`.
- Database column: `business_activity` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **150** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=150, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L54).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
business_activity = models.CharField("Activité", max_length=150, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
