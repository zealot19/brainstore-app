# core.CompanySettings.cnps_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company social-security identity shown in administrative/document details.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Numéro CNPS**.
- Django type: `CharField`.
- Model attribute: `cnps_number`; stored value attribute: `cnps_number`.
- Database column: `cnps_number` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **50** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=50, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L51).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cnps_number = models.CharField("Numéro CNPS", max_length=50, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
