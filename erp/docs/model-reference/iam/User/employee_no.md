# iam.User.employee_no

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The HR employee number used to associate the login account with its personnel dossier, separate from username.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Matricule**.
- Django type: `CharField`.
- Model attribute: `employee_no`; stored value attribute: `employee_no`.
- Database column: `employee_no` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L157).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
employee_no = models.CharField("Matricule", max_length=20, blank=True, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
