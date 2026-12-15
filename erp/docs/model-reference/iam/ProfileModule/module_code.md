# iam.ProfileModule.module_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stable module key enabled for this profile. Function and privilege grants are still required for protected actions.

**Model context:** A profile’s enabled module membership; enabling a module alone does not grant every action.

## Definition

- Display label: **module code**.
- Django type: `CharField`.
- Model attribute: `module_code`; stored value attribute: `module_code`.
- Database column: `module_code` in `iam_profilemodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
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

- [Declaration](../../../../apps/iam/models.py#L110).
- ORM reference: [create()](../../../../apps/iam/services/privileges.py#L169).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
module_code = models.CharField(max_length=20)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
