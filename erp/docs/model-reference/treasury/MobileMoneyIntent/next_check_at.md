# treasury.MobileMoneyIntent.next_check_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Next eligible reconciliation poll time; callbacks can request an earlier poll but do not confirm money.

**Model context:** Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

## Definition

- Display label: **next check at**.
- Django type: `DateTimeField`.
- Model attribute: `next_check_at`; stored value attribute: `next_check_at`.
- Database column: `next_check_at` in `treasury_mobilemoneyintent`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L315).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/reconcile_mobile_money.py#L18).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
next_check_at=models.DateTimeField(default=timezone.now,db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
