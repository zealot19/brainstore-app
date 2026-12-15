# fleet.ScopedFleetModel.version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock.

**Model context:** Shared fleet model validation rejecting related records from a different company or logically deleted records.

## Definition

- Display label: **version**.
- Django type: `PositiveIntegerField`.
- Model attribute: `version`; stored value attribute: `version`.
- Database column: `version` in `fleet_scopedfleetmodel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models_base.py#L52).
- Declared on `core.BaseModel`; included here because the concrete model inherits/clones the field.
- Model behavior: [save()](../../../../apps/core/models_base.py#L62).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
version = models.PositiveIntegerField(default=1, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
