# business.Settlement.due_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date by which this payable/task/cheque is due; the workflow uses it for ordering, aging or collection.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **Échéance (effet)**.
- Django type: `DateField`.
- Model attribute: `due_date`; stored value attribute: `due_date`.
- Database column: `due_date` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L602).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
due_date = models.DateField("Échéance (effet)", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
