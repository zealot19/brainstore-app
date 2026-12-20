# sync.ChangeLog.payload

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The serialized full-row snapshot for an upsert. It carries fields/relationship identifiers allowed by the sync serializer; the delete operation carries identity/deletion context instead.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **payload**.
- Django type: `JSONField`.
- Model attribute: `payload`; stored value attribute: `payload`.
- Database column: `payload` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L24).
- ORM reference: [create()](../../../../apps/sync/capture.py#L110).
- ORM reference: [create()](../../../../apps/sync/capture.py#L150).
- ORM reference: [create()](../../../../apps/sync/views.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payload = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
