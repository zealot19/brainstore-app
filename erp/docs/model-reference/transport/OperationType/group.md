# transport.OperationType.group

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A grouping/classification key used to organize this record or its processing category.

**Model context:** A classified treasury expense/receipt type with default amount and ledger-account mapping.

## Definition

- Display label: **Groupe**.
- Django type: `CharField`.
- Model attribute: `group`; stored value attribute: `group`.
- Database column: `group` in `transport_operationtype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"BRANCH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| TRIP | Voyage |
| BRANCH | Agence |
| VEHICLE | Véhicule |
| COURIER | Messagerie |
| REFUND | Remboursement |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L229).
- ORM reference: [get_or_create()](../../../../apps/transport/seeds.py#L35).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L321).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
group = models.CharField("Groupe", max_length=8, choices=GROUPS, default="BRANCH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
