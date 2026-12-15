# sync.OnlineBookingJob.agency

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this sync.OnlineBookingJob record to its associated Agence (core.Branch). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

## Definition

- Display label: **agency**.
- Django type: `ForeignKey`.
- Model attribute: `agency`; stored value attribute: `agency_id`.
- Database column: `agency_id` in `sync_onlinebookingjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"online_booking_jobs"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L82).
- ORM reference: [filter()](../../../../apps/sync/views.py#L129).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
agency = models.ForeignKey("core.Branch", on_delete=models.CASCADE, related_name="online_booking_jobs")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
