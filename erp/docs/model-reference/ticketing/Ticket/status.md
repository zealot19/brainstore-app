# ticketing.Ticket.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PAID"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| RESERVED | Réservé |
| PAID | Payé |
| BOARDED | Embarqué |
| NO_SHOW | Non-partant |
| CANCELLED | Annulé |
| REFUNDED | Remboursé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L99).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L55).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L208).
- ORM reference: [filter()](../../../../apps/sms/services.py#L93).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L225).
- ORM reference: [filter()](../../../../apps/trips/services.py#L21).
- ORM reference: [filter()](../../../../apps/trips/services.py#L306).
- 1 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=PAID)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
