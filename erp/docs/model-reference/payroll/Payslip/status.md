# payroll.Payslip.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **status**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"SIMULATED"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SIMULATED | Simulé |
| VALIDATED | Validé |
| CLOSED | Clôturé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L158).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L227).
- ORM reference: [filter()](../../../../apps/espace/views.py#L342).
- ORM reference: [filter()](../../../../apps/hr/services.py#L161).
- ORM reference: [filter()](../../../../apps/hr/views.py#L214).
- ORM reference: [filter()](../../../../apps/payroll/reports.py#L181).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L78).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L98).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L111).
- 3 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField(max_length=10, default=SIMULATED,
                              choices=[(SIMULATED, "Simulé"), (VALIDATED, "Validé"), (CLOSED, "Clôturé")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
