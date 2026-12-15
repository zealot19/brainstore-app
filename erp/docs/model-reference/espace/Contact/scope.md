# espace.Contact.scope

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the address-book contact is public or private, used with owner/company checks to control visibility.

**Model context:** A public or private address-book entry owned by a user.

## Definition

- Display label: **Type d'adresse**.
- Django type: `CharField`.
- Model attribute: `scope`; stored value attribute: `scope`.
- Database column: `scope` in `espace_contact`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PUBLIC"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PUBLIC | Publique |
| PRIVATE | Privée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
scope = models.CharField("Type d'adresse", max_length=8, choices=SCOPES, default=PUBLIC)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
