# iam.FunctionCatalog.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A function within a module, used to group screens/actions in permission assignment.

## Definition

- Display label: **code**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `iam_functioncatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L56).
- Model behavior: [__str__()](../../../../apps/iam/models.py#L66).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L101).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L135).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L20).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField(max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
