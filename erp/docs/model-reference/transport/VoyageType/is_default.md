# transport.VoyageType.is_default

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this reference is proposed as the default choice in its applicable selection flow.

**Model context:** A named trip/service type and its default-selection flag.

## Definition

- Display label: **Par défaut**.
- Django type: `BooleanField`.
- Model attribute: `is_default`; stored value attribute: `is_default`.
- Database column: `is_default` in `transport_voyagetype`.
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

- [Declaration](../../../../apps/transport/models.py#L345).
- Model behavior: [save()](../../../../apps/transport/models.py#L355).
- ORM reference: [filter()](../../../../apps/transport/screens.py#L343).
- ORM reference: [filter()](../../../../apps/transport/seeds.py#L29).
- ORM reference: [get_or_create()](../../../../apps/transport/seeds.py#L31).
- ORM reference: [filter()](../../../../apps/trips/services.py#L192).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_default = models.BooleanField("Par défaut", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
