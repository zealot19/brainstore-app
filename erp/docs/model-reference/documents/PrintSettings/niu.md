# documents.PrintSettings.niu

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The taxpayer identifier included in the organization’s tax/contact/document details; model validation and administrative verification are separate.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **NIU**.
- Django type: `CharField`.
- Model attribute: `niu`; stored value attribute: `niu`.
- Database column: `niu` in `documents_printsettings`.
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

- [Declaration](../../../../apps/documents/models.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
niu = models.CharField('NIU', max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
