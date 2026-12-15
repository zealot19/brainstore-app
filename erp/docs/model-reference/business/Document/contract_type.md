# business.Document.contract_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

For a subscription document, the prepaid/postpaid billing basis; this scalar is distinct from the HR ContractType relationship.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Type de contrat**.
- Django type: `CharField`.
- Model attribute: `contract_type`; stored value attribute: `contract_type`.
- Database column: `contract_type` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PREPAID"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PREPAID | Prépayé |
| POSTPAID | Postpayé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L495).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contract_type = models.CharField("Type de contrat", max_length=8, default="PREPAID", blank=True,
                                     choices=[("PREPAID", "Prépayé"), ("POSTPAID", "Postpayé")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
