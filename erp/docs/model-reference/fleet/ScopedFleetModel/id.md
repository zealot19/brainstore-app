# fleet.ScopedFleetModel.id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code.

**Model context:** Shared fleet model validation rejecting related records from a different company or logically deleted records.

## Definition

- Display label: **id**.
- Django type: `UUIDField`.
- Model attribute: `id`; stored value attribute: `id`.
- Database column: `id` in `fleet_scopedfleetmodel`.
- Primary key: **True**; individually unique: **True**; declared field index: **False**.
- Default: `uuid.uuid4` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L43).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
