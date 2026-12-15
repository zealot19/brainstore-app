# fleet.Vehicle.retention_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The vehicle’s legacy/default company revenue-retention percentage, used by the applicable commission fallback logic.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Taux retenu**.
- Django type: `DecimalField`.
- Model attribute: `retention_rate`; stored value attribute: `retention_rate`.
- Database column: `retention_rate` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

**Source help text:** Remplace le taux du partenaire si renseigné.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L53).
- Model behavior: [revenue_share()](../../../../apps/fleet/models.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
retention_rate = models.DecimalField("Taux retenu", max_digits=6, decimal_places=3, null=True, blank=True,
                                         validators=RATE, help_text="Remplace le taux du partenaire si renseigné.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
