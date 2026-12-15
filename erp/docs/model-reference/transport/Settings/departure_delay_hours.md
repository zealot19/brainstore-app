# transport.Settings.departure_delay_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured delay in hours used by automatic departure-state handling.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Délai de démarrage automatique (h)**.
- Django type: `DecimalField`.
- Model attribute: `departure_delay_hours`; stored value attribute: `departure_delay_hours`.
- Database column: `departure_delay_hours` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **7** total digits, **3** decimal places.

**Source help text:** Vide : utiliser le retard toléré en minutes.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L70).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
departure_delay_hours = models.DecimalField("Délai de démarrage automatique (h)", max_digits=7, decimal_places=3, null=True, blank=True, validators=[MinValueValidator(0)], help_text="Vide : utiliser le retard toléré en minutes.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
