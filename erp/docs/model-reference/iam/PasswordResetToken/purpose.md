# iam.PasswordResetToken.purpose

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Distinguishes a password-reset token from an activation token so the consumer applies the appropriate account workflow.

**Model context:** A hashed, expiring, single-use token record for account activation or password reset.

## Definition

- Display label: **purpose**.
- Django type: `CharField`.
- Model attribute: `purpose`; stored value attribute: `purpose`.
- Database column: `purpose` in `iam_passwordresettoken`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"RESET"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L303).
- ORM reference: [create()](../../../../apps/iam/services/passwords.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
purpose = models.CharField(max_length=12, default=RESET)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
