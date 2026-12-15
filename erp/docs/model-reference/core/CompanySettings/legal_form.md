# core.CompanySettings.legal_form

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s registered legal form stored for administrative and printed identity.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Forme juridique**.
- Django type: `CharField`.
- Model attribute: `legal_form`; stored value attribute: `legal_form`.
- Database column: `legal_form` in `core_companysettings`.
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

- [Declaration](../../../../apps/core/models.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
legal_form = models.CharField("Forme juridique", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
