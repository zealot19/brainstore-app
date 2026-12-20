# sync.OnlineBookingJob.result

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The structured result returned by the agency booking relay, such as the created ticket/reference or rejection details. DONE does not by itself prove external payment settlement.

**Model context:** A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

## Definition

- Display label: **result**.
- Django type: `JSONField`.
- Model attribute: `result`; stored value attribute: `result`.
- Database column: `result` in `sync_onlinebookingjob`.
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

- [Declaration](../../../../apps/sync/models.py#L91).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
result = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
