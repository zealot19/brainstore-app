# documents.DocumentTemplate_users.documenttemplate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Identifies the documents.DocumentTemplate endpoint participating in this membership row. The paired endpoint identifies the other side of the association.

**Model context:** Django-generated membership table connecting the two ends of a many-to-many relationship owned by documents.DocumentTemplate. Each row represents one association, not a separate business transaction.

## Definition

- Display label: **documenttemplate**.
- Django type: `ForeignKey`.
- Model attribute: `documenttemplate`; stored value attribute: `documenttemplate_id`.
- Database column: `documenttemplate_id` in `documents_documenttemplate_users`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [documents.DocumentTemplate](../DocumentTemplate/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"DocumentTemplate_users+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L31).
- Generated from `documents.DocumentTemplate.users`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

---

[How the modules communicate](../../99-intermodule-communication.md)
