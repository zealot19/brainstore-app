# treasury.Payment.source

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The transport collection category (ticket, baggage, parcel or delivery), which selects the related source record and session aggregation category.

**Model context:** A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender.

## Definition

- Display label: **source**.
- Django type: `CharField`.
- Model attribute: `source`; stored value attribute: `source`.
- Database column: `source` in `treasury_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| TICKET | Billet |
| BAGGAGE | Bagage |
| PARCEL | Colis |
| DELIVERY | Livraison |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L192).
- ORM reference: [create()](../../../../apps/courier/services.py#L225).
- ORM reference: [create()](../../../../apps/treasury/services.py#L92).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source = models.CharField(max_length=8, choices=SOURCES)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
