# sync.ChangeLog.entity

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The registered Django model label associated with a replicated change/conflict.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **entity**.
- Django type: `CharField`.
- Model attribute: `entity`; stored value attribute: `entity`.
- Database column: `entity` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=100, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L21).
- Model behavior: [__str__()](../../../../apps/sync/models.py#L34).
- ORM reference: [create()](../../../../apps/sync/capture.py#L110).
- ORM reference: [create()](../../../../apps/sync/capture.py#L150).
- ORM reference: [filter()](../../../../apps/sync/services.py#L68).
- ORM reference: [create()](../../../../apps/sync/views.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
entity = models.CharField(max_length=100, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
