# iam.Profile.description

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Additional descriptive information explaining the record beyond its short name or code.

**Model context:** A company role/profile whose module, function and privilege grants are stored in separate membership records.

## Definition

- Display label: **Description**.
- Django type: `TextField`.
- Model attribute: `description`; stored value attribute: `description`.
- Database column: `description` in `iam_profile`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L96).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L113).
- ORM reference: [__init__()](../../../../apps/iam/services/role_templates.py#L177).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
description = models.TextField("Description", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
