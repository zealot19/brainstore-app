# transport.ParcelType.label_en

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The parcel/baggage category’s English display label, separate from its source-language label.

**Model context:** A parcel/baggage category with size limits, price bounds and usage restrictions.

## Definition

- Display label: **Libellé anglais**.
- Django type: `CharField`.
- Model attribute: `label_en`; stored value attribute: `label_en`.
- Database column: `label_en` in `transport_parceltype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L195).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
label_en = models.CharField("Libellé anglais", max_length=120, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
