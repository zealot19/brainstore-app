# sync.SyncConflict.remote_version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The incoming row’s timestamp used in conflict comparison.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **remote version**.
- Django type: `DateTimeField`.
- Model attribute: `remote_version`; stored value attribute: `remote_version`.
- Database column: `remote_version` in `sync_syncconflict`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L149).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L40).
- ORM reference: [create()](../../../../apps/sync/services.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
remote_version = models.DateTimeField(null=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
