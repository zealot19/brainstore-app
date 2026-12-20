# plateforme.Backup.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DATA"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DATA | Données |
| FILES | Fichiers |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L108).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L119).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L163).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L376).
- ORM reference: [filter()](../../../../apps/plateforme/services/backups.py#L389).
- ORM reference: [filter()](../../../../apps/plateforme/services/recovery.py#L22).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type", max_length=6, choices=KINDS, default=DATA)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
