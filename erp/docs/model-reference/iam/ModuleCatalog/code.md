# iam.ModuleCatalog.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stable permission/module key (for example ADMIN, BOOKING, BUSINESS, HRPAYROLL or ACCOUNTING). Display brands such as Pilotis or Transvia do not replace this key.

**Model context:** Catalogue of the module codes understood by the application’s access-control system.

## Definition

- Display label: **code**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `iam_modulecatalog`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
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

- [Declaration](../../../../apps/iam/models.py#L38).
- Model behavior: [display_name()](../../../../apps/iam/models.py#L49).
- ORM reference: [values_list()](../../../../apps/iam/screens.py#L37).
- ORM reference: [values_list()](../../../../apps/iam/services/privileges.py#L150).
- ORM reference: [values_list()](../../../../apps/iam/services/role_templates.py#L132).
- ORM reference: [update_or_create()](../../../../apps/plateforme/services/catalogue.py#L16).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField(max_length=20, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
