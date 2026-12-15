# business.Operation_treasury_operations.to_operation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Identifies the treasury.Operation endpoint participating in this membership row. The paired endpoint identifies the other side of the association.

**Model context:** Django-generated membership table connecting the two ends of a many-to-many relationship owned by business.Operation. Each row represents one association, not a separate business transaction.

## Definition

- Display label: **to operation**.
- Django type: `ForeignKey`.
- Model attribute: `to_operation`; stored value attribute: `to_operation_id`.
- Database column: `to_operation_id` in `business_operation_treasury_operations`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Operation](../../treasury/Operation/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"Operation_treasury_operations+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L678).
- Generated from `business.Operation.treasury_operations`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

---

[How the modules communicate](../../99-intermodule-communication.md)
