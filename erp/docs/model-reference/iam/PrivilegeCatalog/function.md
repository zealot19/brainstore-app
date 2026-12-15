# iam.PrivilegeCatalog.function

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this iam.PrivilegeCatalog record to its associated function catalog (iam.FunctionCatalog). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One action permission belonging to a function, such as read, create or validate.

## Definition

- Display label: **function**.
- Django type: `ForeignKey`.
- Model attribute: `function`; stored value attribute: `function_id`.
- Database column: `function_id` in `iam_privilegecatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.FunctionCatalog](../FunctionCatalog/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"privileges"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L71).
- Model behavior: [full_code()](../../../../apps/iam/models.py#L83).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L36).
- ORM reference: [select_related()](../../../../apps/iam/services/privileges.py#L153).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L27).
- ORM reference: [filter()](../../../../apps/plateforme/services/catalogue.py#L32).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
function = models.ForeignKey(FunctionCatalog, on_delete=models.CASCADE, related_name="privileges")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
