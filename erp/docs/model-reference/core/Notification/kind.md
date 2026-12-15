# core.Notification.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A notice addressed to one user, with a link to the record or action requiring attention.

## Definition

- Display label: **kind**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `core_notification`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"INFO"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| LICENCE_EXPIRY | Licence bientôt expirée |
| QUOTA_ALERT | Quota de stockage |
| BACKUP_FAILED | Sauvegarde échouée |
| ACCOUNT_LOCKED | Compte verrouillé |
| REPLICATION_ERROR | Erreur de réplication |
| MAIL_SERVER_DOWN | Serveur de messagerie injoignable |
| TASK_DUE | Tâche à échéance |
| NEW_MESSAGE | Nouveau message |
| INFO | Information |
| MODULE_RESTORED | Module restauré |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L211).
- ORM reference: [__init__()](../../../../apps/core/services/notifications.py#L7).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField(max_length=30, choices=KINDS, default="INFO")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
