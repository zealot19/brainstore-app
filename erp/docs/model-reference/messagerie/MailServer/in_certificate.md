# messagerie.MailServer.in_certificate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The incoming connection’s certificate/security option; the supported codes below determine the selected transport setting.

**Model context:** Incoming and outgoing mail server settings shared by company mail accounts.

## Definition

- Display label: **Certificat**.
- Django type: `CharField`.
- Model attribute: `in_certificate`; stored value attribute: `in_certificate`.
- Database column: `in_certificate` in `messagerie_mailserver`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"VALID"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| VALID | Certificat valide |
| UNVERIFIED | Certificat non validé |
| NONE | Aucun certificat |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/messagerie/models.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
in_certificate = models.CharField("Certificat", max_length=12, choices=CERTS, default="VALID")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
