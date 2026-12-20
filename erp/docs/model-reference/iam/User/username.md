# iam.User.username

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The unique application login identifier used by authentication; work email can be an alternative through the configured backend.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Identifiant de connexion**.
- Django type: `CharField`.
- Model attribute: `username`; stored value attribute: `username`.
- Database column: `username` in `iam_user`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.RegexValidator`: regex=re.compile('^[a-z0-9._-]{3,30}$'), code=invalid, message=3 à 30 caractères : a-z, 0-9, . _ -.
- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L170).
- Model behavior: [__str__()](../../../../apps/iam/models.py#L201).
- Model behavior: [initials()](../../../../apps/iam/models.py#L225).
- ORM reference: [__init__()](../../../../apps/core/management/commands/init_erp.py#L115).
- ORM reference: [filter()](../../../../apps/iam/backends.py#L14).
- ORM reference: [get()](../../../../apps/iam/management/commands/mfa_reset.py#L25).
- ORM reference: [filter()](../../../../apps/iam/services/auth.py#L63).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L56).
- ORM reference: [filter()](../../../../apps/plateforme/institution_forms.py#L90).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/platform_operator.py#L23).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L55).
- 1 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
username = models.CharField("Identifiant de connexion", max_length=30, unique=True,
                                validators=[RegexValidator(USERNAME_RE, "3 à 30 caractères : a-z, 0-9, . _ -")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
