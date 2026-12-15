# hr.Contract.bank

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured payout bank account when this HR record uses bank/cheque/transfer treatment.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **Banque**.
- Django type: `ForeignKey`.
- Model attribute: `bank`; stored value attribute: `bank_id`.
- Database column: `bank_id` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../../treasury/Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L32).
- Declared on `hr.PayTarget`; included here because the concrete model inherits/clones the field.
- Model behavior: [treasury()](../../../../apps/hr/models.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
bank = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                             verbose_name="Banque", limit_choices_to={"kind": "BANK"})
```

---

[How the modules communicate](../../99-intermodule-communication.md)
