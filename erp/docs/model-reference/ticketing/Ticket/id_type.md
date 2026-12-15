# ticketing.Ticket.id_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The classification of the passenger/customer’s identity document, such as national ID or passport.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **Type de pièce**.
- Django type: `CharField`.
- Model attribute: `id_type`; stored value attribute: `id_type`.
- Database column: `id_type` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CNI"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CNI | CNI |
| PASSPORT | Passeport |
| RESIDENCE | Carte de séjour |
| CNI_RECEIPT | Récépissé CNI |
| STUDENT | Carte d'élève |
| CHILD | Enfant |
| LOSS_CERT | Certificat de perte |
| NONE | Aucune pièce |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L77).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
id_type = models.CharField("Type de pièce", max_length=12, choices=ID_TYPES, default="CNI")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
