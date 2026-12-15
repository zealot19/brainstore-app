# courier.Parcel.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"REGISTERED"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| REGISTERED | Enregistré |
| SHIPPED | Expédié |
| RECEIVED | Reçu |
| DELIVERED | Livré |
| CANCELLED | Annulé |
| LOST | Perdu |
| DAMAGED | Endommagé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L88).
- ORM reference: [filter()](../../../../apps/courier/services.py#L126).
- ORM reference: [filter()](../../../../apps/courier/views.py#L90).
- ORM reference: [filter()](../../../../apps/stats/views.py#L63).
- ORM reference: [filter()](../../../../apps/trips/services.py#L349).
- ORM reference: [filter()](../../../../apps/trips/services.py#L474).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=REGISTERED)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
