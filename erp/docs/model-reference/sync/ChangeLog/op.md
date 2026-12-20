# sync.ChangeLog.op

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The replicated row operation code, such as upsert or deletion marker, interpreted by the sync apply service.

**Model context:** The local append-only change outbox used to replicate registered model row changes between instances.

## Definition

- Display label: **op**.
- Django type: `CharField`.
- Model attribute: `op`; stored value attribute: `op`.
- Database column: `op` in `sync_changelog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| upsert | upsert |
| delete | delete |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L23).
- Model behavior: [__str__()](../../../../apps/sync/models.py#L34).
- ORM reference: [create()](../../../../apps/sync/capture.py#L110).
- ORM reference: [create()](../../../../apps/sync/capture.py#L150).
- ORM reference: [create()](../../../../apps/sync/views.py#L65).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
op = models.CharField(max_length=10, choices=OP_CHOICES)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
