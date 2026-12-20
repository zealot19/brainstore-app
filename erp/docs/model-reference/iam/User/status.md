# iam.User.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ACTIVE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ACTIVE | Actif |
| LOCKED | Verrouillé |
| INACTIVE | Inactif |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L178).
- Model behavior: [is_active()](../../../../apps/iam/models.py#L213).
- ORM reference: [filter()](../../../../apps/core/services/notifications.py#L15).
- ORM reference: [get()](../../../../apps/iam/management/commands/mfa_reset.py#L25).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L100).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L22).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L42).
- ORM reference: [filter()](../../../../apps/iam/views.py#L84).
- ORM reference: [filter()](../../../../apps/ui/context_processors.py#L59).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=ACTIVE)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
