# plateforme.Backup.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"RUNNING"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| RUNNING | En cours |
| DONE | Terminée |
| FAILED | Échouée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L112).
- Model behavior: [status_ui()](../../../../apps/plateforme/models.py#L141).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L116).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L163).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L324).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L346).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L376).
- ORM reference: [filter()](../../../../apps/plateforme/services/dashboard.py#L25).
- ORM reference: [filter()](../../../../apps/plateforme/services/modules.py#L245).
- ORM reference: [filter()](../../../../apps/plateforme/services/recovery.py#L22).
- 1 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=RUNNING)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
