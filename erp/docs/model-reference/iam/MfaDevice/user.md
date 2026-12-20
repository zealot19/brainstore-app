# iam.MfaDevice.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this iam.MfaDevice record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **user**.
- Django type: `OneToOneField`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../User/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"mfa_device"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L312).
- ORM reference: [filter()](../../../../apps/iam/management/commands/mfa_reset.py#L30).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L55).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L68).
- ORM reference: [filter()](../../../../apps/iam/mfa_views.py#L45).
- ORM reference: [get_or_create()](../../../../apps/iam/mfa_views.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='mfa_device')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
