# sync.Site.number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.

**Model context:** A configured central or agency replication endpoint and its observed health.

## Definition

- Display label: **number**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `number`; stored value attribute: `number`.
- Database column: `number` in `sync_site`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L58).
- Model behavior: [__str__()](../../../../apps/sync/models.py#L67).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
number = models.PositiveSmallIntegerField(default=1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
