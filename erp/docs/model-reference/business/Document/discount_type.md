# business.Document.discount_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the commercial document’s primary discount is interpreted as a percentage or fixed amount.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Type de remise**.
- Django type: `CharField`.
- Model attribute: `discount_type`; stored value attribute: `discount_type`.
- Database column: `discount_type` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PERCENT"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PERCENT | Pourcentage |
| AMOUNT | Montant fixe |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L454).
- ORM reference: [__init__()](../../../../apps/business/subscriptions.py#L192).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
discount_type = models.CharField("Type de remise", max_length=7, default="PERCENT",
                                     choices=[("PERCENT", "Pourcentage"), ("AMOUNT", "Montant fixe")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
