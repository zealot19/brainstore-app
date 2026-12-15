# core.CompanySettings.address

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded postal/street address used for contact, documents or operational location.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Adresse**.
- Django type: `CharField`.
- Model attribute: `address`; stored value attribute: `address`.
- Database column: `address` in `core_companysettings`.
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

- [Declaration](../../../../apps/core/models.py#L66).
- Model behavior: [full_address()](../../../../apps/core/models.py#L101).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
address = models.CharField("Adresse", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
