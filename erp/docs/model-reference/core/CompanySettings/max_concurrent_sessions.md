# core.CompanySettings.max_concurrent_sessions

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company policy limiting simultaneously active application sessions per user.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Sessions simultanées par utilisateur**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `max_concurrent_sessions`; stored value attribute: `max_concurrent_sessions`.
- Database column: `max_concurrent_sessions` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `3`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L77).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
max_concurrent_sessions = models.PositiveSmallIntegerField("Sessions simultanées par utilisateur", default=3,
                                                               validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
