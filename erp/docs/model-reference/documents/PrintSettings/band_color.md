# documents.PrintSettings.band_color

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The hexadecimal heading/band color used by supported printed layouts.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Bande**.
- Django type: `CharField`.
- Model attribute: `band_color`; stored value attribute: `band_color`.
- Database column: `band_color` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"#111111"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **7** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=7, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L80).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
band_color = models.CharField('Bande', max_length=7, default='#111111')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
