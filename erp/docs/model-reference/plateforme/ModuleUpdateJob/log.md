# plateforme.ModuleUpdateJob.log

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The progress/diagnostic text retained by the module-update operation.

**Model context:** Progress, pre-update backup and outcome of a module package installation/update job.

## Definition

- Display label: **log**.
- Django type: `JSONField`.
- Model attribute: `log`; stored value attribute: `log`.
- Database column: `log` in `plateforme_moduleupdatejob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L86).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
log = models.JSONField(default=list, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
