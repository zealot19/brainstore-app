# business.ContractEvent.event

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The subscription contract lifecycle action recorded at this effective date.

**Model context:** A dated lifecycle event (for example suspension/restart/termination) for a recurring commercial contract.

## Definition

- Display label: **event**.
- Django type: `CharField`.
- Model attribute: `event`; stored value attribute: `event`.
- Database column: `event` in `business_contractevent`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CREATED | Créé |
| SUSPENDED | Suspendu |
| RESUMED | Repris |
| TERMINATED | Terminé |
| INVOICES_GENERATED | Factures générées |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L569).
- ORM reference: [create()](../../../../apps/business/documents.py#L423).
- ORM reference: [create()](../../../../apps/business/subscriptions.py#L100).
- ORM reference: [create()](../../../../apps/business/subscriptions.py#L122).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
event = models.CharField(max_length=20, choices=[("CREATED", "Créé"), ("SUSPENDED", "Suspendu"), ("RESUMED", "Repris"),
                                                     ("TERMINATED", "Terminé"), ("INVOICES_GENERATED", "Factures générées")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
