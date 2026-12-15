# treasury.CashSession.scheduled_end

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The expected end timestamp of a planned transport cash session.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Fin prévue**.
- Django type: `DateTimeField`.
- Model attribute: `scheduled_end`; stored value attribute: `scheduled_end`.
- Database column: `scheduled_end` in `treasury_cashsession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L74).
- ORM reference: [create()](../../../../apps/treasury/services.py#L140).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L417).
- ORM reference: [create()](../../../../apps/treasury/services.py#L420).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
scheduled_end = models.DateTimeField("Fin prévue", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
