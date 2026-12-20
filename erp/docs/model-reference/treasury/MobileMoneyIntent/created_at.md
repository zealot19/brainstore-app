# treasury.MobileMoneyIntent.created_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this record was created. Used to order events and trace when work entered the system.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **created at**.
- Django type: `DateTimeField`.
- Model attribute: `created_at`; stored value attribute: `created_at`.
- Database column: `created_at` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L311).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
created_at=models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
