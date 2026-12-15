# core.CompanySettings.share_capital

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s declared share capital stored for administrative/document identity.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Capital social**.
- Django type: `DecimalField`.
- Model attribute: `share_capital`; stored value attribute: `share_capital`.
- Database column: `share_capital` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **16** total digits, **0** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
share_capital = models.DecimalField("Capital social", max_digits=16, decimal_places=0, null=True, blank=True,
                                        validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
