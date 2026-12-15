# iam.FunctionCatalog.module_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code.

**Model context:** A function within a module, used to group screens/actions in permission assignment.

## Definition

- Display label: **module code**.
- Django type: `CharField`.
- Model attribute: `module_code`; stored value attribute: `module_code`.
- Database column: `module_code` in `iam_functioncatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L55).
- Model behavior: [__str__()](../../../../apps/iam/models.py#L66).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L193).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L204).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L101).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L135).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L20).
- ORM reference: [filter()](../../../../apps/plateforme/services/catalogue.py#L35).
- ORM reference: [filter()](../../../../apps/plateforme/services/catalogue.py#L44).
- ORM reference: [filter()](../../../../apps/plateforme/views.py#L104).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
module_code = models.CharField(max_length=20, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
