# hr.PersonDocument.file_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The original/display filename retained for identification and download.

**Model context:** A file stored in an employee dossier, with category and expiry evidence.

## Definition

- Display label: **Fichier**.
- Django type: `CharField`.
- Model attribute: `file_name`; stored value attribute: `file_name`.
- Database column: `file_name` in `hr_persondocument`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L534).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
file_name = models.CharField("Fichier", max_length=200)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
