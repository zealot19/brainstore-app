# ticketing.Ticket.id_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identity-document number recorded for the person participating in this sale, crew record or handover.

**Model context:** A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.

## Definition

- Display label: **N° pièce**.
- Django type: `CharField`.
- Model attribute: `id_number`; stored value attribute: `id_number`.
- Database column: `id_number` in `ticketing_ticket`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L78).
- ORM reference: [__init__()](../../../../apps/ticketing/services.py#L162).
- ORM reference: [create()](../../../../apps/ticketing/services.py#L182).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
id_number = models.CharField("N° pièce", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
