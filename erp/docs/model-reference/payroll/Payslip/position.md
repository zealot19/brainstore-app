# payroll.Payslip.position

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this payroll.Payslip record to its associated position (hr.Position). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **position**.
- Django type: `ForeignKey`.
- Model attribute: `position`; stored value attribute: `position_id`.
- Database column: `position_id` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Instantané (regroupements des états)

## Relationship

- Target: [hr.Position](../../hr/Position/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L137).
- ORM reference: [select_related()](../../../../apps/espace/views.py#L353).
- ORM reference: [select_related()](../../../../apps/payroll/views.py#L217).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
position = models.ForeignKey("hr.Position", null=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
