# sms.SmsList.date_from

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning date used to select recipients for a dynamic SMS list.

**Model context:** A dynamic or manually entered recipient list and its population filters.

## Definition

- Display label: **Début**.
- Django type: `DateField`.
- Model attribute: `date_from`; stored value attribute: `date_from`.
- Database column: `date_from` in `sms_smslist`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date_from = models.DateField("Début", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
