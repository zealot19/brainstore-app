# transport.OperationType.default_amount

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The amount proposed when this operation/template is used; an approved transaction can require a different actual amount.

**Model context:** A classified treasury expense/receipt type with default amount and ledger-account mapping.

## Definition

- Display label: **Montant par défaut**.
- Django type: `PositiveIntegerField`.
- Model attribute: `default_amount`; stored value attribute: `default_amount`.
- Database column: `default_amount` in `transport_operationtype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L233).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
default_amount = models.PositiveIntegerField("Montant par défaut", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
