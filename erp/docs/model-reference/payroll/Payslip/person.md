# payroll.Payslip.person

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account.

**Model context:** One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.

## Definition

- Display label: **person**.
- Django type: `ForeignKey`.
- Model attribute: `person`; stored value attribute: `person_id`.
- Database column: `person_id` in `payroll_payslip`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Person](../../hr/Person/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"payslips"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L135).
- Model behavior: [__str__()](../../../../apps/payroll/models.py#L173).
- ORM reference: [filter()](../../../../apps/espace/views.py#L342).
- ORM reference: [select_related()](../../../../apps/espace/views.py#L353).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L611).
- ORM reference: [select_related()](../../../../apps/payroll/views.py#L217).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
person = models.ForeignKey("hr.Person", on_delete=models.PROTECT, related_name="payslips")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
