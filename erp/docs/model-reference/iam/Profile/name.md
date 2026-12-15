# iam.Profile.name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable name used to identify the record in lists and selections.

**Model context:** A company role/profile whose module, function and privilege grants are stored in separate membership records.

## Definition

- Display label: **Nom du profil**.
- Django type: `CharField`.
- Model attribute: `name`; stored value attribute: `name`.
- Database column: `name` in `iam_profile`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L95).
- Model behavior: [__str__()](../../../../apps/iam/models.py#L104).
- ORM reference: [filter()](../../../../apps/accounting/management/commands/enable_accounting.py#L32).
- ORM reference: [filter()](../../../../apps/business/management/commands/enable_business.py#L31).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L113).
- ORM reference: [filter()](../../../../apps/hr/management/commands/enable_hr.py#L32).
- ORM reference: [filter()](../../../../apps/iam/services/profiles.py#L13).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L172).
- ORM reference: [__init__()](../../../../apps/iam/services/role_templates.py#L177).
- ORM reference: [filter()](../../../../apps/iam/services/role_templates.py#L190).
- 2 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
name = models.CharField("Nom du profil", max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
