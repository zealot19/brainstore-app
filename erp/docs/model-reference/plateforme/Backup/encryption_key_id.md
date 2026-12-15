# plateforme.Backup.encryption_key_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The identifier of the encryption key needed for the archive, not the key material itself.

**Model context:** An instance-local module backup/archive with integrity, encryption and restoration metadata.

## Definition

- Display label: **encryption key id**.
- Django type: `CharField`.
- Model attribute: `encryption_key_id`; stored value attribute: `encryption_key_id`.
- Database column: `encryption_key_id` in `plateforme_backup`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L116).
- ORM reference: [create()](../../../../apps/plateforme/services/backups.py#L159).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
encryption_key_id = models.CharField(max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
