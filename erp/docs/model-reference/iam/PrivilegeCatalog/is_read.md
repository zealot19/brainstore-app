# iam.PrivilegeCatalog.is_read

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Identifies the privilege representing view/read access, used when assembling access grants.

**Model context:** One action permission belonging to a function, such as read, create or validate.

## Definition

- Display label: **is read**.
- Django type: `BooleanField`.
- Model attribute: `is_read`; stored value attribute: `is_read`.
- Database column: `is_read` in `iam_privilegecatalog`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L74).
- ORM reference: [filter()](../../../../apps/iam/services/privileges.py#L69).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L27).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_read = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
