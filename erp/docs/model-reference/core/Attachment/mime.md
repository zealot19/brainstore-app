# core.Attachment.mime

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored media/MIME type used to identify and serve the attached file.

**Model context:** An uploaded file attached by object type and UUID to a record in any module.

## Definition

- Display label: **mime**.
- Django type: `CharField`.
- Model attribute: `mime`; stored value attribute: `mime`.
- Database column: `mime` in `core_attachment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=100, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L236).
- ORM reference: [__init__()](../../../../apps/ui/views.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
mime = models.CharField(max_length=100, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
