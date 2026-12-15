# sync.ChangeLog.synced_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When the local change-log item was marked synchronized/acknowledged by the replication workflow.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **synced at**.
- Django type: `DateTimeField`.
- Model attribute: `synced_at`; stored value attribute: `synced_at`.
- Database column: `synced_at` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L28).
- ORM reference: [filter()](../../../../apps/sync/services.py#L60).
- ORM reference: [filter()](../../../../apps/sync/services.py#L147).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
synced_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
