# plateforme.Backup.origin

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The source classification of the backup or stock movement; exact codes below identify which workflow created it.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **Origine**.
- Django type: `CharField`.
- Model attribute: `origin`; stored value attribute: `origin`.
- Database column: `origin` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **14** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Manuelle |
| SCHEDULED | Automatique |
| PRE_UPDATE | Avant mise à jour |
| PRE_RESTORE | Avant restauration |
| IMPORTED | Importée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=14, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L111).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L115).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L159).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
origin = models.CharField("Origine", max_length=14, choices=ORIGINS, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
