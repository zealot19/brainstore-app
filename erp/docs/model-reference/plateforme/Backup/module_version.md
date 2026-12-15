# plateforme.Backup.module_version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The module version represented by this backup archive.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **Version**.
- Django type: `CharField`.
- Model attribute: `module_version`; stored value attribute: `module_version`.
- Database column: `module_version` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L109).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L115).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L159).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
module_version = models.CharField("Version", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
