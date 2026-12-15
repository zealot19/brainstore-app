# fleet.Vehicle.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.

## Definition

- Display label: **Code véhicule**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `fleet_vehicle`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L60).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField('Code véhicule', max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
