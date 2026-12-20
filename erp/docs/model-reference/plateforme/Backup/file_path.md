# plateforme.Backup.file_path

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The storage path of the backup archive; it references a file rather than containing the backup bytes in the database.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **file path**.
- Django type: `CharField`.
- Model attribute: `file_path`; stored value attribute: `file_path`.
- Database column: `file_path` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=255, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L113).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L163).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
file_path = models.CharField(max_length=255, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
