# treasury.Operation.group

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A grouping/classification key used to organize this record or its processing category.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Groupe**.
- Django type: `CharField`.
- Model attribute: `group`; stored value attribute: `group`.
- Database column: `group` in `treasury_operation`.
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
| VEHICLE | Véhicule |
| BRANCH | Agence |
| COURIER | Messagerie |
| TRIP | Voyage |
| REFUND | Remboursement |
| TRANSFER | Transfert |
| PAYROLL | Paie et personnel |
| BUSINESS | Gestion commerciale |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L150).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L157).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).
- ORM reference: [filter()](../../../../apps/trips/services.py#L445).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
group = models.CharField("Groupe", max_length=8, choices=GROUPS, default="BRANCH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
