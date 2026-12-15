# iam.LoginAttempt.success

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the recorded authentication attempt succeeded.

**Model context:** An authentication attempt and outcome, used for security tracing.

## Definition

- Display label: **success**.
- Django type: `BooleanField`.
- Model attribute: `success`; stored value attribute: `success`.
- Database column: `success` in `iam_loginattempt`.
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

- [Declaration](../../../../apps/iam/models.py#L294).
- ORM reference: [create()](../../../../apps/iam/services/auth.py#L20).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
success = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
