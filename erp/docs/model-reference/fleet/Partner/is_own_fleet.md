# fleet.Partner.is_own_fleet

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Identifies the fleet partner representing the company’s own vehicles rather than an external owner.

**Model context:** A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings.

## Definition

- Display label: **Flotte propre (la compagnie)**.
- Django type: `BooleanField`.
- Model attribute: `is_own_fleet`; stored value attribute: `is_own_fleet`.
- Database column: `is_own_fleet` in `fleet_partner`.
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

- [Declaration](../../../../apps/fleet/models.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_own_fleet = models.BooleanField("Flotte propre (la compagnie)", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
