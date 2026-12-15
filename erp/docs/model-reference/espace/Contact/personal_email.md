# espace.Contact.personal_email

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A private contact email, separate from the work address used for account matching.

**Model context:** A public or private address-book entry owned by a user.

## Definition

- Display label: **E-mail personnel**.
- Django type: `EmailField`.
- Model attribute: `personal_email`; stored value attribute: `personal_email`.
- Database column: `personal_email` in `espace_contact`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.EmailValidator`: code=invalid, message=Saisissez une adresse de courriel valide..
- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L51).
- Model behavior: [best_email()](../../../../apps/espace/models.py#L66).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
personal_email = models.EmailField("E-mail personnel", max_length=120, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
