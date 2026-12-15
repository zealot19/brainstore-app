# payroll.Payslip.bases

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The named salary-calculation bases captured for this payslip (for example configured tax/social bases), allowing reports/rules to read the same simulation result.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **bases**.
- Django type: `JSONField`.
- Model attribute: `bases`; stored value attribute: `bases`.
- Database column: `bases` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L157).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
bases = models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
