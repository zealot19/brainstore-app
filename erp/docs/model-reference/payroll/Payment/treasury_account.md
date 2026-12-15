# payroll.Payment.treasury_account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this payroll.Payment record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **Trésorerie**.
- Django type: `ForeignKey`.
- Model attribute: `treasury_account`; stored value attribute: `treasury_account_id`.
- Database column: `treasury_account_id` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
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

- [Declaration](../../../../apps/payroll/models.py#L201).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).
- ORM reference: [create()](../../../../apps/payroll/services.py#L359).
- ORM reference: [create()](../../../../apps/payroll/services.py#L376).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury_account = models.ForeignKey("treasury.Treasury", on_delete=models.PROTECT, related_name="+",
                                         verbose_name="Trésorerie")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
