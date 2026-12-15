# core.CompanySettings.password_min_length

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s minimum password-length policy; it is enforced through authentication/account forms and services.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Longueur minimale du mot de passe**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `password_min_length`; stored value attribute: `password_min_length`.
- Database column: `password_min_length` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `8`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=8, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L72).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
password_min_length = models.PositiveSmallIntegerField("Longueur minimale du mot de passe", default=8,
                                                           validators=[MinValueValidator(8)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
