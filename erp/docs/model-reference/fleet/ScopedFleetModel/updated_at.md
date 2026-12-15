# fleet.ScopedFleetModel.updated_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling.

**Model context:** Shared fleet model validation rejecting related records from a different company or logically deleted records.

## Definition

- Display label: **updated at**.
- Django type: `DateTimeField`.
- Model attribute: `updated_at`; stored value attribute: `updated_at`.
- Database column: `updated_at` in `fleet_scopedfleetmodel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.
- `auto_now=True`: a normal model save refreshes this timestamp. Queryset/bulk paths must be reviewed separately.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L49).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
updated_at = models.DateTimeField(auto_now=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
