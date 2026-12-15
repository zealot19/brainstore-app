# sync.OnlineBookingJob.trip_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The remote trip identifier carried by an online booking job; it is a UUID payload reference, not a local Trip foreign key.

**Model context:** A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

## Definition

- Display label: **trip id**.
- Django type: `UUIDField`.
- Model attribute: `trip_id`; stored value attribute: `trip_id`.
- Database column: `trip_id` in `sync_onlinebookingjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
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

- [Declaration](../../../../apps/sync/models.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
trip_id = models.UUIDField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
