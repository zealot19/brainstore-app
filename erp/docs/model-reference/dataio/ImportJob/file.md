# dataio.ImportJob.file

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend.

**Model context:** The uploaded source, preview, validation report, pre-import backup and outcome of an import attempt.

## Definition

- Display label: **file**.
- Django type: `FileField`.
- Model attribute: `file`; stored value attribute: `file`.
- Database column: `file` in `dataio_importjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.
- File-storage destination rule: `apps.dataio.models.job_file_path` (callable; evaluated by the application, not by this documentation build).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L62).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
file = models.FileField(upload_to=job_file_path, max_length=255)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
