# plateforme.BackgroundJob.payload

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The JSON arguments for the allow-listed task_kind handler. The worker dispatch table controls what runs; the payload is not unrestricted executable code.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **payload**.
- Django type: `JSONField`.
- Model attribute: `payload`; stored value attribute: `payload`.
- Database column: `payload` in `plateforme_backgroundjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L167).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payload = models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
