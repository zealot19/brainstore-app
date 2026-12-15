# fleet.ScopedFleetModel.deleted_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data.

**Model context:** Shared fleet model validation rejecting related records from a different company or logically deleted records.

## Definition

- Display label: **deleted at**.
- Django type: `DateTimeField`.
- Model attribute: `deleted_at`; stored value attribute: `deleted_at`.
- Database column: `deleted_at` in `fleet_scopedfleetmodel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L54).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.
- Model behavior: [soft_delete()](../../../../apps/core/models_base.py#L81).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
deleted_at = models.DateTimeField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
