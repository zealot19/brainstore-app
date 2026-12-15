# business.Settlement.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **Type de règlement**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"INVOICES"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| INVOICES | Règlement de factures |
| ACCOUNT_DEPOSIT | Dépôt sur compte tiers |
| REFUND | Remboursement d'avoir |
| OFFSET | Compensation d'avoir |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L591).
- ORM reference: [filter()](../../../../apps/business/documents.py#L61).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type de règlement", max_length=16, default="INVOICES",
                            choices=[("INVOICES", "Règlement de factures"), ("ACCOUNT_DEPOSIT", "Dépôt sur compte tiers"),
                                     ("REFUND", "Remboursement d'avoir"), ("OFFSET", "Compensation d'avoir")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
