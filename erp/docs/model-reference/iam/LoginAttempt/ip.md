# iam.LoginAttempt.ip

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The client/network address recorded for security/request traceability. It is evidence of the observed connection, not guaranteed physical location.

**Model context:** An authentication attempt and outcome, used for security tracing.

## Definition

- Display label: **ip**.
- Django type: `GenericIPAddressField`.
- Model attribute: `ip`; stored value attribute: `ip`.
- Database column: `ip` in `iam_loginattempt`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **39** characters.

## Validation and lifecycle

- `builtins.function`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L292).
- ORM reference: [create()](../../../../apps/iam/services/auth.py#L20).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ip = models.GenericIPAddressField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
