# treasury.RefundPolicy.category

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this configured refund rule applies to baggage or parcels.

**Model context:** A baggage/parcel refund rule defining percentage/fixed deduction according to its category.

## Definition

- Display label: **Catégorie**.
- Django type: `CharField`.
- Model attribute: `category`; stored value attribute: `category`.
- Database column: `category` in `treasury_refundpolicy`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| TICKET | Billets |
| BAGGAGE | Bagages |
| PARCEL | Colis |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L260).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L393).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
category = models.CharField('Catégorie', max_length=10, choices=[('TICKET', 'Billets'), ('BAGGAGE', 'Bagages'), ('PARCEL', 'Colis')])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
