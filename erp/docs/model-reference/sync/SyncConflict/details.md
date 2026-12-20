# sync.SyncConflict.details

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Structured diagnostic context saved for the conflict, such as the relevant change and resolution details; this is evidence, not a second authoritative business row.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **details**.
- Django type: `JSONField`.
- Model attribute: `details`; stored value attribute: `details`.
- Database column: `details` in `sync_syncconflict`.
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

- [Declaration](../../../../apps/sync/models.py#L151).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L40).
- ORM reference: [create()](../../../../apps/sync/services.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
details = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
