# transport.Station.longitude

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The station’s east/west coordinate used to locate it geographically.

**Model context:** A departure/arrival/intermediate station, optionally associated with a company branch.

## Definition

- Display label: **Longitude**.
- Django type: `DecimalField`.
- Model attribute: `longitude`; stored value attribute: `longitude`.
- Database column: `longitude` in `transport_station`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **9** total digits, **6** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-180, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=180, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L104).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
longitude = models.DecimalField("Longitude", max_digits=9, decimal_places=6, null=True, blank=True,
                                    validators=[MinValueValidator(-180), MaxValueValidator(180)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
