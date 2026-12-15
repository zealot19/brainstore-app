# payroll.Payslip.branch

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **branch**.
- Django type: `ForeignKey`.
- Model attribute: `branch`; stored value attribute: `branch_id`.
- Database column: `branch_id` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Branch](../../core/Branch/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L138).
- ORM reference: [select_related()](../../../../apps/espace/views.py#L353).
- ORM reference: [select_related()](../../../../apps/payroll/views.py#L217).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
branch = models.ForeignKey("core.Branch", null=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
