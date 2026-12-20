# sync.OnlineBookingJob.expires_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current.

**Model context:** A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

## Definition

- Display label: **expires at**.
- Django type: `DateTimeField`.
- Model attribute: `expires_at`; stored value attribute: `expires_at`.
- Database column: `expires_at` in `sync_onlinebookingjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L94).
- Model behavior: [save()](../../../../apps/sync/models.py#L99).
- ORM reference: [filter()](../../../../apps/sync/views.py#L149).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expires_at = models.DateTimeField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
