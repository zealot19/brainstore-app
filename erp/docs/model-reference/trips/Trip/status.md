# trips.Trip.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `trips_trip`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"SCHEDULED"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SCHEDULED | En attente |
| DEPARTED | Démarré |
| ARRIVED | Arrivé |
| SUSPENDED | Suspendu |
| CANCELLED | Annulé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L117).
- Model behavior: [is_delayed()](../../../../apps/trips/models.py#L145).
- Model behavior: [display_status()](../../../../apps/trips/models.py#L149).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L50).
- ORM reference: [filter()](../../../../apps/courier/screens.py#L207).
- ORM reference: [filter()](../../../../apps/courier/views.py#L49).
- ORM reference: [filter()](../../../../apps/fleet/screens.py#L73).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L169).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L303).
- ORM reference: [filter()](../../../../apps/ticketing/services.py#L359).
- ORM reference: [filter()](../../../../apps/trips/screens.py#L236).
- 4 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=SCHEDULED)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
