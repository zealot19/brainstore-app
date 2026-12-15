# business.BankStatement.date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business/accounting date assigned to this operation; it can differ from the technical creation timestamp.

**Model context:** Imported bank evidence for reconciliation; importing does not itself create financial movements.

## Definition

- Display label: **date**.
- Django type: `DateField`.
- Model attribute: `date`; stored value attribute: `date`.
- Database column: `date` in `business_bankstatement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L730).
- ORM reference: [create()](../../../../apps/business/reconciliation.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date = models.DateField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
