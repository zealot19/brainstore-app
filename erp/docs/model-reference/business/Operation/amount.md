# business.Operation.amount

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **Montant**.
- Django type: `BigIntegerField`.
- Model attribute: `amount`; stored value attribute: `amount`.
- Database column: `amount` in `business_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L671).
- ORM reference: [create()](../../../../apps/business/payments.py#L323).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
amount = models.BigIntegerField("Montant", validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
