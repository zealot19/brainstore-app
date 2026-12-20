# payroll.PayItemAssignment.contract

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts.

**Model context:** A manual earning assigned permanently or for a selected month to one contract.

## Definition

- Display label: **Personne**.
- Django type: `ForeignKey`.
- Model attribute: `contract`; stored value attribute: `contract_id`.
- Database column: `contract_id` in `payroll_payitemassignment`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Contract](../../hr/Contract/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"pay_items"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L20).
- ORM reference: [filter()](../../../../apps/payroll/engine.py#L168).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L271).
- ORM reference: [__init__()](../../../../apps/payroll/services.py#L274).
- ORM reference: [filter()](../../../../apps/payroll/views.py#L47).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
contract = models.ForeignKey("hr.Contract", on_delete=models.CASCADE, related_name="pay_items", verbose_name="Personne")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
