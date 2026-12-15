# iam.ProfileFunction.function

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The exact function enabled for the profile by this membership row.

**Model context:** A profile’s enabled function membership within the module catalogue.

## Definition

- Display label: **function**.
- Django type: `ForeignKey`.
- Model attribute: `function`; stored value attribute: `function_id`.
- Database column: `function_id` in `iam_profilefunction`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.FunctionCatalog](../FunctionCatalog/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L118).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L50).
- ORM reference: [create()](../../../../apps/iam/services/privileges.py#L174).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
function = models.ForeignKey(FunctionCatalog, on_delete=models.CASCADE, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
