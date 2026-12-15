# dataio.ExportJob.filters

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The requested export selection criteria retained with this export record.

**Model context:** A record of an export request, its filters and row count.

## Definition

- Display label: **filters**.
- Django type: `JSONField`.
- Model attribute: `filters`; stored value attribute: `filters`.
- Database column: `filters` in `dataio_exportjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
filters = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
