# plateforme.CommercialPackage.is_active

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this account/reference is enabled. Disabling it is different from deleting historical records.

**Model context:** Commercial offer metadata and limits; it is not the signed licence that authorizes module access.

## Definition

- Display label: **Offre disponible**.
- Django type: `BooleanField`.
- Model attribute: `is_active`; stored value attribute: `is_active`.
- Database column: `is_active` in `plateforme_commercialpackage`.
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

- [Declaration](../../../../apps/plateforme/models.py#L223).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_active = models.BooleanField("Offre disponible", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
