# plateforme.BackgroundJob.dedupe_key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stable job identity used to avoid enqueuing duplicate background work for the same requested operation.

**Model context:** A durable at-least-once work item with deduplication, retries and a worker lease.

## Definition

- Display label: **dedupe key**.
- Django type: `CharField`.
- Model attribute: `dedupe_key`; stored value attribute: `dedupe_key`.
- Database column: `dedupe_key` in `plateforme_backgroundjob`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **120** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=120, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L168).
- ORM reference: [filter()](../../../../apps/plateforme/services/jobs.py#L33).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
dedupe_key = models.CharField(max_length=120)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
