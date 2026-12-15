# iam.FunctionCatalog.menu_path

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The catalogue navigation/menu path used to organize function permissions; it is not a permission grant by itself.

**Model context:** A function within a module, used to group screens/actions in permission assignment.

## Definition

- Display label: **menu path**.
- Django type: `CharField`.
- Model attribute: `menu_path`; stored value attribute: `menu_path`.
- Database column: `menu_path` in `iam_functioncatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L58).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L20).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
menu_path = models.CharField(max_length=120, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
