# hr.Contract_extra_deductions.contract

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts.

**Model context:** Django-generated membership table connecting the two ends of a many-to-many relationship owned by hr.Contract. Each row represents one association, not a separate business transaction.

## Definition

- Display label: **contract**.
- Django type: `ForeignKey`.
- Model attribute: `contract`; stored value attribute: `contract_id`.
- Database column: `contract_id` in `hr_contract_extra_deductions`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Contract](../Contract/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"Contract_extra_deductions+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L582).
- Generated from `hr.Contract.extra_deductions`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

---

[How the modules communicate](../../99-intermodule-communication.md)
