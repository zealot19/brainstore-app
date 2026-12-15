# iam.User.work_email

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The professional email used for workplace contact and, in relevant account/dossier workflows, employee matching.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **E-mail professionnel**.
- Django type: `EmailField`.
- Model attribute: `work_email`; stored value attribute: `work_email`.
- Database column: `work_email` in `iam_user`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

**Source comment:** Étape 2 — Contacts

## Validation and lifecycle

- `django.core.validators.EmailValidator`: code=invalid, message=Saisissez une adresse de courriel valide..
- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L163).
- ORM reference: [__init__()](../../../../apps/core/management/commands/init_erp.py#L115).
- ORM reference: [filter()](../../../../apps/iam/backends.py#L14).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L64).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L58).
- ORM reference: [filter()](../../../../apps/iam/views.py#L80).
- ORM reference: [filter()](../../../../apps/messagerie/services/sending.py#L63).
- ORM reference: [filter()](../../../../apps/plateforme/institution_forms.py#L96).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
work_email = models.EmailField("E-mail professionnel", max_length=120, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
