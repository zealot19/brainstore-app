# sync.RejectedStockAttempt.conflict

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this sync.RejectedStockAttempt record to its associated sync conflict (sync.SyncConflict). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Preserved fingerprint of a specific stock attempt explicitly rejected after authorized reconciliation, allowing safe retry of the rest of its batch.

## Definition

- Display label: **conflict**.
- Django type: `ForeignKey`.
- Model attribute: `conflict`; stored value attribute: `conflict_id`.
- Database column: `conflict_id` in `sync_rejectedstockattempt`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [sync.SyncConflict](../SyncConflict/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"rejected_attempts"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L193).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
conflict=models.ForeignKey(SyncConflict,on_delete=models.PROTECT,related_name='rejected_attempts')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
