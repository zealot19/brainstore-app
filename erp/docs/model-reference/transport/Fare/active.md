# transport.Fare.active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off.

**Model context:** A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.

## Definition

- Display label: **Actif**.
- Django type: `BooleanField`.
- Model attribute: `active`; stored value attribute: `active`.
- Database column: `active` in `transport_fare`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L297).
- ORM reference: [filter()](../../../../apps/transport/services.py#L85).
- ORM reference: [filter()](../../../../apps/transport/services.py#L128).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
active = models.BooleanField("Actif", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
