# iam.UserSession.session_key_hash

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A one-way digest identifying the Django session without storing its raw bearer session key here.

**Model context:** An instance-local application session used for inactivity locking, session limits and remote closure.

## Definition

- Display label: **session key hash**.
- Django type: `CharField`.
- Model attribute: `session_key_hash`; stored value attribute: `session_key_hash`.
- Database column: `session_key_hash` in `iam_usersession`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L253).
- ORM reference: [create()](../../../../apps/iam/services/sessions.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
session_key_hash = models.CharField(max_length=64, db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
