# treasury.CashSession.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `treasury_cashsession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"OPEN"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PLANNED | Planifiée |
| OPEN | Ouverte |
| CLOSED | Fermée |
| SETTLED | Clôturée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L98).
- ORM reference: [filter()](../../../../apps/stats/views.py#L75).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L54).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L127).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L417).
- ORM reference: [create()](../../../../apps/treasury/services.py#L420).
- ORM reference: [filter()](../../../../apps/treasury/views.py#L16).
- ORM reference: [filter()](../../../../apps/treasury/views.py#L84).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=8, choices=STATUS, default=OPEN)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
