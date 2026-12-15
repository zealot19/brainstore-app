# iam.LoginAttempt.username

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The account login name or a snapshot of that name in security/audit evidence, according to the owning model.

**Model context:** An authentication attempt and outcome, used for security tracing.

## Definition

- Display label: **username**.
- Django type: `CharField`.
- Model attribute: `username`; stored value attribute: `username`.
- Database column: `username` in `iam_loginattempt`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L291).
- ORM reference: [create()](../../../../apps/iam/services/auth.py#L20).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
username = models.CharField(max_length=120, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
