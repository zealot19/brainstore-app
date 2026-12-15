# hr.Department.parent

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The parent in this record’s hierarchy, used to organize departments/accounts; model-specific rules determine whether it is user-chosen or rebuilt from account-number prefixes.

**Model context:** A company department/service and its optional parent in the organization tree.

## Definition

- Display label: **Département hiérarchique parent**.
- Django type: `ForeignKey`.
- Model attribute: `parent`; stored value attribute: `parent_id`.
- Database column: `parent_id` in `hr_department`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [hr.Department](README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"children"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L128).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
parent = models.ForeignKey("self", null=True, blank=True, on_delete=models.PROTECT, related_name="children",
                               verbose_name="Département hiérarchique parent")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
