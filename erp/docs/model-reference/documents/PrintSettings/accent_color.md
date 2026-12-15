# documents.PrintSettings.accent_color

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The hexadecimal accent color used by supported printed layouts.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Accent**.
- Django type: `CharField`.
- Model attribute: `accent_color`; stored value attribute: `accent_color`.
- Database column: `accent_color` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"#e6a817"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L79).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
accent_color = models.CharField('Accent', max_length=7, default='#e6a817')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
