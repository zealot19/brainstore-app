# iam.MfaDevice.generation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Assurance revision used to invalidate earlier verified sessions after authenticator reset or replacement.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **generation**.
- Django type: `UUIDField`.
- Model attribute: `generation`; stored value attribute: `generation`.
- Database column: `generation` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `uuid.uuid4` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L317).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L68).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L105).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
generation = models.UUIDField(default=uuid.uuid4, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
