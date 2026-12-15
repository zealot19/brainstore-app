# fleet.CrewType.is_driver

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks a crew type as a driver type; model validation requires licences and saving aligns members’ legacy roles.

**Model context:** A crew category whose driver flag controls driving-licence requirements and legacy role alignment.

## Definition

- Display label: **Chauffeur**.
- Django type: `BooleanField`.
- Model attribute: `is_driver`; stored value attribute: `is_driver`.
- Database column: `is_driver` in `fleet_crewtype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/catalog_models.py#L93).
- Model behavior: [clean()](../../../../apps/fleet/catalog_models.py#L95).
- Model behavior: [save()](../../../../apps/fleet/catalog_models.py#L100).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_driver = models.BooleanField('Chauffeur', default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
