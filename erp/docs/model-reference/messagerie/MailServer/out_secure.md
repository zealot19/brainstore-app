# messagerie.MailServer.out_secure

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured outgoing-mail transport security mode; it is distinct from storing the mailbox credential encrypted at rest.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Connexion sécurisée**.
- Django type: `BooleanField`.
- Model attribute: `out_secure`; stored value attribute: `out_secure`.
- Database column: `out_secure` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L30).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
out_secure = models.BooleanField("Connexion sécurisée", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
