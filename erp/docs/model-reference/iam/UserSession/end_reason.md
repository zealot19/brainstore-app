# iam.UserSession.end_reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The reason the tracked application session ended, such as logout, timeout or administrative closure.

**Model context:** An instance-local application session used for inactivity locking, session limits and remote closure.

## Definition

- Display label: **end reason**.
- Django type: `CharField`.
- Model attribute: `end_reason`; stored value attribute: `end_reason`.
- Database column: `end_reason` in `iam_usersession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| LOGOUT | Déconnexion |
| EXPIRED | Expirée |
| KILLED_BY_USER | Fermée par l'utilisateur |
| KILLED_BY_ADMIN | Fermée par un administrateur |
| PASSWORD_CHANGED | Mot de passe changé |
| ACCOUNT_DISABLED | Compte désactivé |
| MAX_SESSIONS | Nombre maximal de sessions |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L262).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
end_reason = models.CharField(max_length=20, choices=END_REASONS, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
