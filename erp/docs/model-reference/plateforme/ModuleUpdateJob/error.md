# plateforme.ModuleUpdateJob.error

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result.

**Model context:** Progress, pre-update backup and outcome of a module package installation/update job.

## Definition

- Display label: **error**.
- Django type: `TextField`.
- Model attribute: `error`; stored value attribute: `error`.
- Database column: `error` in `plateforme_moduleupdatejob`.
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

- [Declaration](../../../../apps/plateforme/models.py#L87).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
error = models.TextField(blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
