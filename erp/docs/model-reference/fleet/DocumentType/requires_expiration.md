# fleet.DocumentType.requires_expiration

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether vehicle documents of this type must have an expiry date.

**Model context:** A vehicle document category and its predeparture/expiry requirements.

## Definition

- Display label: **Expiration requise**.
- Django type: `BooleanField`.
- Model attribute: `requires_expiration`; stored value attribute: `requires_expiration`.
- Database column: `requires_expiration` in `fleet_documenttype`.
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

- [Declaration](../../../../apps/fleet/catalog_models.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
requires_expiration = models.BooleanField('Expiration requise', default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
