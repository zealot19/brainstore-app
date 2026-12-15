# treasury.CashSession.cashier

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user responsible for the transport cash shift; open-session constraints prevent simultaneous conflicting cashier sessions.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Caissier**.
- Django type: `ForeignKey`.
- Model attribute: `cashier`; stored value attribute: `cashier_id`.
- Database column: `cashier_id` in `treasury_cashsession`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"cash_sessions"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L78).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L127).
- ORM reference: [create()](../../../../apps/treasury/services.py#L140).
- ORM reference: [create()](../../../../apps/treasury/services.py#L420).
- ORM reference: [filter()](../../../../apps/treasury/views.py#L16).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cashier = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="cash_sessions",
                                verbose_name="Caissier")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
