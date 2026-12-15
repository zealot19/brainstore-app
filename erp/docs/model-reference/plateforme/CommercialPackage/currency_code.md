# plateforme.CommercialPackage.currency_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The currency code used to present the commercial offer’s prices.

**Model context:** Commercial offer metadata and limits; it is not the signed licence that authorizes module access.

## Definition

- Display label: **Devise**.
- Django type: `CharField`.
- Model attribute: `currency_code`; stored value attribute: `currency_code`.
- Database column: `currency_code` in `plateforme_commercialpackage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"XAF"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L215).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
currency_code = models.CharField("Devise", max_length=3, default="XAF")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
