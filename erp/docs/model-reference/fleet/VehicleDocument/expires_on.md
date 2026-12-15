# fleet.VehicleDocument.expires_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The last valid date of this document or licence, used for expiry checks and alerts.

**Model context:** A vehicle’s numbered/dated document, used for expiry alerts and departure readiness.

## Definition

- Display label: **Expire le**.
- Django type: `DateField`.
- Model attribute: `expires_on`; stored value attribute: `expires_on`.
- Database column: `expires_on` in `fleet_vehicledocument`.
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

- [Declaration](../../../../apps/fleet/models.py#L132).
- Model behavior: [clean()](../../../../apps/fleet/models.py#L145).
- Model behavior: [state()](../../../../apps/fleet/models.py#L158).
- ORM reference: [filter()](../../../../apps/stats/views.py#L55).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expires_on = models.DateField("Expire le", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
