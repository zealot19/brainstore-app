# sync.SyncConflict.resolution

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded decision applied to a synchronization conflict.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **resolution**.
- Django type: `CharField`.
- Model attribute: `resolution`; stored value attribute: `resolution`.
- Database column: `resolution` in `sync_syncconflict`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"LOCAL_WINS"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L150).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L40).
- ORM reference: [create()](../../../../apps/sync/services.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
resolution = models.CharField(max_length=12, default=LOCAL_WINS)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
