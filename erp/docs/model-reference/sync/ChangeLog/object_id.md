# sync.ChangeLog.object_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **object id**.
- Django type: `UUIDField`.
- Model attribute: `object_id`; stored value attribute: `object_id`.
- Database column: `object_id` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L22).
- Model behavior: [__str__()](../../../../apps/sync/models.py#L34).
- ORM reference: [create()](../../../../apps/sync/capture.py#L110).
- ORM reference: [create()](../../../../apps/sync/capture.py#L150).
- ORM reference: [create()](../../../../apps/sync/views.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
object_id = models.UUIDField(db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
