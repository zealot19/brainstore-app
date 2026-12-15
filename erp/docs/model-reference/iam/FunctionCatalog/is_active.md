# iam.FunctionCatalog.is_active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this account/reference is enabled. Disabling it is different from deleting historical records.

**Model context:** A function within a module, used to group screens/actions in permission assignment.

## Definition

- Display label: **is active**.
- Django type: `BooleanField`.
- Model attribute: `is_active`; stored value attribute: `is_active`.
- Database column: `is_active` in `iam_functioncatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L60).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L101).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L193).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L204).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L101).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L20).
- ORM reference: [filter()](../../../../apps/plateforme/services/catalogue.py#L35).
- ORM reference: [filter()](../../../../apps/plateforme/services/catalogue.py#L44).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_active = models.BooleanField(default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
