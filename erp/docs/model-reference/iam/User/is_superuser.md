# iam.User.is_superuser

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The account’s application-wide superuser flag. Platform-operator authority is still a separate explicit instance-local grant.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Super administrateur**.
- Django type: `BooleanField`.
- Model attribute: `is_superuser`; stored value attribute: `is_superuser`.
- Database column: `is_superuser` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

**Source comment:** Étape 3 — Accès

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L169).
- Model behavior: [is_staff()](../../../../apps/iam/models.py#L217).
- Model behavior: [has_perm()](../../../../apps/iam/models.py#L238).
- Model behavior: [has_module_perms()](../../../../apps/iam/models.py#L241).
- ORM reference: [filter()](../../../../apps/accounting/management/commands/enable_accounting.py#L23).
- ORM reference: [filter()](../../../../apps/business/management/commands/enable_business.py#L22).
- ORM reference: [__init__()](../../../../apps/core/management/commands/init_erp.py#L115).
- ORM reference: [filter()](../../../../apps/core/services/notifications.py#L15).
- ORM reference: [filter()](../../../../apps/hr/management/commands/enable_hr.py#L23).
- ORM reference: [get()](../../../../apps/iam/management/commands/mfa_reset.py#L25).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L22).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L55).
- 2 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_superuser = models.BooleanField("Super administrateur", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
