# sync.SyncConflict.batch

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this sync.SyncConflict record to its associated sync batch (sync.SyncBatch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **batch**.
- Django type: `ForeignKey`.
- Model attribute: `batch`; stored value attribute: `batch_id`.
- Database column: `batch_id` in `sync_syncconflict`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [sync.SyncBatch](../SyncBatch/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"conflicts"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L145).
- ORM reference: [create()](../../../../apps/sync/services.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
batch = models.ForeignKey(SyncBatch, null=True, on_delete=models.SET_NULL, related_name="conflicts")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
