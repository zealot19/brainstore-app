# plateforme.CommercialPackage.price_yearly

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The commercial package’s displayed yearly subscription price, in currency_code.

**Model context:** Commercial offer metadata and limits; it is not the signed licence that authorizes module access.

## Definition

- Display label: **Prix annuel**.
- Django type: `DecimalField`.
- Model attribute: `price_yearly`; stored value attribute: `price_yearly`.
- Database column: `price_yearly` in `plateforme_commercialpackage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **14** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L218).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
price_yearly = models.DecimalField("Prix annuel", max_digits=14, decimal_places=2, default=0,
                                       validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
