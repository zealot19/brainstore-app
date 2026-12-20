# sync.SyncConflict.entity

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The registered Django model label associated with a replicated change/conflict.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **entity**.
- Django type: `CharField`.
- Model attribute: `entity`; stored value attribute: `entity`.
- Database column: `entity` in `sync_syncconflict`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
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

- [Declaration](../../../../apps/sync/models.py#L146).
- Model behavior: [entity_label()](../../../../apps/sync/models.py#L155).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L40).
- ORM reference: [create()](../../../../apps/sync/services.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
entity = models.CharField(max_length=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
