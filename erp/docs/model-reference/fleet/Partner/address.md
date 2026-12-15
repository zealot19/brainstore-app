# fleet.Partner.address

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded postal/street address used for contact, documents or operational location.

**Model context:** A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings.

## Definition

- Display label: **Adresse**.
- Django type: `TextField`.
- Model attribute: `address`; stored value attribute: `address`.
- Database column: `address` in `fleet_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L31).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
address = models.TextField("Adresse", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
