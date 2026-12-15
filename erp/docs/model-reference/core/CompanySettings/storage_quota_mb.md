# core.CompanySettings.storage_quota_mb

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company storage allowance in megabytes used by platform storage controls.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Espace disque (quota, Mo)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `storage_quota_mb`; stored value attribute: `storage_quota_mb`.
- Database column: `storage_quota_mb` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1000`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L90).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
storage_quota_mb = models.PositiveIntegerField("Espace disque (quota, Mo)", default=1000)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
