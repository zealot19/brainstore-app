# core.CompanySettings.rccm

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The commercial-register identifier recorded for company/partner documents.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **RCCM**.
- Django type: `CharField`.
- Model attribute: `rccm`; stored value attribute: `rccm`.
- Database column: `rccm` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L57).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rccm = models.CharField("RCCM", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
