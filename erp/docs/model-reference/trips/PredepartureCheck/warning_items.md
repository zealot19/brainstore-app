# trips.PredepartureCheck.warning_items

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The list of findings presented as warnings rather than ordinary blocking checks.

**Model context:** The recorded departure checklist, blocking/warning results and any authorized override.

## Definition

- Display label: **warning items**.
- Django type: `JSONField`.
- Model attribute: `warning_items`; stored value attribute: `warning_items`.
- Database column: `warning_items` in `trips_predeparturecheck`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L172).
- ORM reference: [create()](../../../../apps/trips/services.py#L583).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
warning_items = models.JSONField(default=list)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
