# sync.OnlineBookingJob.passenger_phone

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The booking requester/passenger’s contact telephone number.

**Model context:** A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.

## Definition

- Display label: **passenger phone**.
- Django type: `CharField`.
- Model attribute: `passenger_phone`; stored value attribute: `passenger_phone`.
- Database column: `passenger_phone` in `sync_onlinebookingjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L86).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
passenger_phone = models.CharField(max_length=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
