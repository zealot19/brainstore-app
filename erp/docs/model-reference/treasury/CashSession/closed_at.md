# treasury.CashSession.closed_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this period/session was closed by its workflow.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Fermeture**.
- Django type: `DateTimeField`.
- Model attribute: `closed_at`; stored value attribute: `closed_at`.
- Database column: `closed_at` in `treasury_cashsession`.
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

- [Declaration](../../../../apps/treasury/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
closed_at = models.DateTimeField("Fermeture", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
