# sync.ChangeLog.version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The changed row’s updated_at timestamp used for replication conflict ordering. Despite the name, this is a DateTimeField, not the integer BaseModel.version counter.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **version**.
- Django type: `DateTimeField`.
- Model attribute: `version`; stored value attribute: `version`.
- Database column: `version` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L25).
- ORM reference: [create()](../../../../apps/sync/capture.py#L110).
- ORM reference: [create()](../../../../apps/sync/capture.py#L150).
- ORM reference: [create()](../../../../apps/sync/views.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
version = models.DateTimeField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
