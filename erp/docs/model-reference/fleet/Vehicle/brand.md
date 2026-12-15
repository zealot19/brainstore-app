# fleet.Vehicle.brand

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The manufacturer identity or linked brand catalogue, according to the field’s relationship type.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Marque**.
- Django type: `CharField`.
- Model attribute: `brand`; stored value attribute: `brand`.
- Database column: `brand` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L47).
- Model behavior: [save()](../../../../apps/fleet/models.py#L97).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
brand = models.CharField("Marque", max_length=80, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
