# messagerie.MailAccount.password_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The encrypted mailbox credential used by incoming/outgoing mail clients. It must be decrypted only by the authorized connection service, never copied as plaintext into documentation.

**Model context:** A user/system mailbox connection, with encrypted credentials and synchronization/test state.

## Definition

- Display label: **password enc**.
- Django type: `BinaryField`.
- Model attribute: `password_enc`; stored value attribute: `password_enc`.
- Database column: `password_enc` in `messagerie_mailaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L50).
- Model behavior: [set_password()](../../../../apps/messagerie/models.py#L71).
- Model behavior: [get_password()](../../../../apps/messagerie/models.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
password_enc = models.BinaryField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
