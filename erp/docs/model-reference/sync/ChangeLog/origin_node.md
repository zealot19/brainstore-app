# sync.ChangeLog.origin_node

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The synchronization-node identifier that originally produced this row change.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **origin node**.
- Django type: `CharField`.
- Model attribute: `origin_node`; stored value attribute: `origin_node`.
- Database column: `origin_node` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=100, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L26).
- ORM reference: [create()](../../../../apps/sync/capture.py#L103).
- ORM reference: [create()](../../../../apps/sync/capture.py#L135).
- ORM reference: [filter()](../../../../apps/sync/services.py#L60).
- ORM reference: [filter()](../../../../apps/sync/services.py#L147).
- ORM reference: [create()](../../../../apps/sync/views.py#L54).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
origin_node = models.CharField(max_length=100, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
