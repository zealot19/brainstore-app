# dataio.ImportJob.preview

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The structured source-data preview and row-validation findings produced before commit.

**Model context:** The uploaded source, preview, validation report, pre-import backup and outcome of an import attempt.

## Definition

- Display label: **preview**.
- Django type: `JSONField`.
- Model attribute: `preview`; stored value attribute: `preview`.
- Database column: `preview` in `dataio_importjob`.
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

- [Declaration](../../../../apps/dataio/models.py#L69).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
preview = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
